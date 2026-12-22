#!/usr/bin/env python3
"""cutout_bg.py — 把棚拍浅底的角色图/产品图抠成透明底（含去掉脚下投影）。

为什么不能只用一个背景色：
  实测这批图的背景是**二维渐变**（顶 #908A87 → 底 #DCD7D4），单一背景色不成立，
  逐行估计也不够。改用 Coons 插值从四边条带推出整幅背景。

为什么能同时去掉投影：
  投影 = 背景的"暗化版"——色度几乎不变、只有亮度降低。
  所以用「色度差 + 亮度差」双判据：两者都小 → 判为背景（含投影）。
  人物即使颜色很浅（白鞋），判据也过不了，因为它的色度与背景不同。

为什么要从边缘泛洪：
  纯阈值会误伤图片内部与背景同色的区域（白鞋、浅色衣料）。
  加上「与画面边缘连通」这个约束后，内部同色区不会被抠掉。

参数分组（重要）：
  线稿类（白底细线，如黑白线稿/极简线条）——细线会被大半径平滑抹掉，
  必须用较小的 Tl 与 open_k，否则人物会被整片抠掉。
  实色类（写实/插画/水彩等有大色块）——可承受更强的清理以去除碎屑。

用法：
  python3 cutout_bg.py IN.png [IN2.png ...] --out-dir 透明底
  python3 cutout_bg.py *.png --out-dir 透明底 --line-art   # 线稿类用
"""

import argparse
import os
import sys

import numpy as np
from PIL import Image, ImageFilter


def _erode(m, k):
    for _ in range(k):
        r = m.copy()
        r[1:, :] &= m[:-1, :]; r[:-1, :] &= m[1:, :]
        r[:, 1:] &= m[:, :-1]; r[:, :-1] &= m[:, 1:]
        m = r
    return m


def _dilate(m, k):
    for _ in range(k):
        r = m.copy()
        r[1:, :] |= m[:-1, :]; r[:-1, :] |= m[1:, :]
        r[:, 1:] |= m[:, :-1]; r[:, :-1] |= m[:, 1:]
        m = r
    return m


def background_model(a, band=10):
    """Coons 插值：由四边条带推出整幅背景（可处理二维渐变）。"""
    H, W = a.shape[:2]
    top = np.median(a[:band], 0);     bottom = np.median(a[-band:], 0)
    left = np.median(a[:, :band], 1); right = np.median(a[:, -band:], 1)
    P00 = np.median(a[:band, :band].reshape(-1, 3), 0)
    P10 = np.median(a[:band, -band:].reshape(-1, 3), 0)
    P01 = np.median(a[-band:, :band].reshape(-1, 3), 0)
    P11 = np.median(a[-band:, -band:].reshape(-1, 3), 0)
    u = np.linspace(0, 1, W, dtype=np.float32)[None, :, None]
    v = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    return ((1 - v) * top[None] + v * bottom[None]
            + (1 - u) * left[:, None] + u * right[:, None]
            - ((1 - u) * (1 - v) * P00 + u * (1 - v) * P10
               + (1 - u) * v * P01 + u * v * P11))


def _shift(x, dy, dx):
    """切片位移（⛔ 不用 np.roll —— 它会在画面边界环绕，掩膜绕到对侧）。"""
    out = np.zeros_like(x)
    ys = slice(max(dy, 0), x.shape[0] + min(dy, 0))
    yd = slice(max(-dy, 0), x.shape[0] + min(-dy, 0))
    xs = slice(max(dx, 0), x.shape[1] + min(dx, 0))
    xd = slice(max(-dx, 0), x.shape[1] + min(-dx, 0))
    out[yd, xd] = x[ys, xs]
    return out


def _decontaminate(a, alpha, k=4):
    """**边缘颜色去污**：把边缘半透明像素的 RGB 换成相邻**不透明前景**色（迭代膨胀传播）。

    为什么必须有这一步：二值掩膜 + 羽化之后，边缘那圈半透明像素的 RGB 仍是**原背景色**（浅底尤甚），
    贴到深色底上就成了**白边 / 毛刺**。只调 alpha 治不了它 —— 颜色本身是错的。
    """
    rgb = a.copy()
    known = alpha >= 0.99
    target = (alpha > 0.02) & ~known                    # 只在边缘带上动手
    for _ in range(k):
        if not target.any():
            break
        acc = np.zeros_like(rgb)
        cnt = np.zeros(a.shape[:2], dtype=np.float32)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            acc += _shift(np.where(known[:, :, None], rgb, 0.0), dy, dx)
            cnt += _shift(known.astype(np.float32), dy, dx)
        fill = target & (cnt > 0)
        if not fill.any():
            break
        rgb[fill] = acc[fill] / cnt[fill][:, None]
        known = known | fill
        target = target & ~fill
    return rgb


def cutout(path, Tc=12, Tl=52, band=10, smooth=3, open_k=5,
           span=0.5, edge_k=4, blur=0.0, hard_edge=False):
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(np.float32)
    H, W = a.shape[:2]
    bg = background_model(a, band)

    # 色度差：去掉亮度后的色相比例差（投影≈0，人物很大）
    sp = a.sum(2, keepdims=True) + 1e-6
    sb = bg.sum(2, keepdims=True) + 1e-6
    dc = np.abs(a / sp - bg / sb).sum(2) * 255
    # 亮度差
    dl = np.abs(a.mean(2) - bg.mean(2))

    blurf = lambda x: np.asarray(  # noqa: E731
        Image.fromarray(np.clip(x, 0, 255).astype(np.uint8))
        .filter(ImageFilter.BoxBlur(smooth))).astype(np.float32)
    dc, dl = blurf(dc), blurf(dl)

    # 判据分两套：
    #   dc/dl（已模糊）—— 用来判「是不是背景」并做泛洪，抗碎屑；
    #   ds（未模糊）—— 用来做**软 alpha 的窄过渡**。
    #   ⛔ 别拿模糊过的量去做 alpha 过渡：过渡带会被摊到十几像素宽，等于给角色糊一层光晕（实测白边指数反而高）。
    spir = a.sum(2, keepdims=True) + 1e-6
    sbir = bg.sum(2, keepdims=True) + 1e-6
    dc_r = np.abs(a / spir - bg / sbir).sum(2) * 255
    dl_r = np.abs(a.mean(2) - bg.mean(2))
    ds = np.maximum(dc_r / float(Tc), dl_r / float(Tl))       # 未模糊的「离背景有多远」

    cons = (dc < Tc) & (dl < Tl)          # 背景 + 投影候选
    m = np.zeros_like(cons)
    m[0, :] = cons[0, :]; m[-1, :] = cons[-1, :]
    m[:, 0] = cons[:, 0]; m[:, -1] = cons[:, -1]
    m &= cons
    for _ in range(4000):                 # 从边缘泛洪（连通性约束）
        r = m.copy()
        r[1:, :] |= m[:-1, :]; r[:-1, :] |= m[1:, :]
        r[:, 1:] |= m[:, :-1]; r[:, :-1] |= m[:, 1:]
        r &= cons
        if r.sum() == m.sum():
            break
        m = r

    fg = _dilate(_erode(~m, open_k), open_k)   # 开运算去碎屑

    if hard_edge:
        # 旧行为（二值 + 羽化）—— 仅作 A/B 对照，正式交付别用：会留白边
        alpha = np.asarray(Image.fromarray(fg.astype(np.uint8) * 255)
                           .filter(ImageFilter.BoxBlur(1)))
        return Image.fromarray(np.dstack([np.asarray(im), alpha]), "RGBA")

    # ① **软 alpha**（窄过渡，约 ±1px）：以未模糊的 ds 在 1.0 附近做线性 ramp，
    #    再用「确定在角色内部的蚀模」锁 1（保护白鞋/浅色衣料这类与背景同色的**内部**区域），
    #    最后用 dilate(fg, 2) 把远场噪声压掉 —— 过渡带保持在 2~3px，不糊边。
    base = np.clip(0.5 + (ds - 1.0) / max(float(span), 1e-6), 0.0, 1.0)
    core = _erode(fg, max(1, open_k // 2)).astype(np.float32)
    alpha = np.maximum(base, core)
    alpha *= _dilate(fg, 2).astype(np.float32)
    if blur:                       # 可选：对 alpha 做极轻平滑（只影响覆盖率，不影响颜色）
        alpha = np.asarray(Image.fromarray((alpha * 255).astype(np.uint8))
                           .filter(ImageFilter.BoxBlur(blur))).astype(np.float32) / 255.0

    # ② **边缘颜色去污**（与 ① 缺一不可）
    rgb = _decontaminate(a, alpha, k=edge_k)
    return Image.fromarray(np.dstack([rgb, alpha * 255]).astype(np.uint8), "RGBA")


def preview(fg: Image.Image) -> Image.Image:
    """自检用合成预览：左半=棋盘格底、右半=深色底。深底最容易暴露白边与残留碎屑。"""
    a = np.asarray(fg).astype(np.float32)
    H, W = a.shape[:2]
    y, x = np.mgrid[0:H, 0:W]
    ch = ((((x // 24) + (y // 24)) % 2) * 70 + 150).astype(np.uint8)[:, :, None].repeat(3, 2).astype(np.float32)
    al = a[:, :, 3:4] / 255.0
    L = (a[:, :, :3] * al + ch * (1 - al))
    R = (a[:, :, :3] * al + np.full((H, W, 3), 40, np.float32) * (1 - al))
    half = W // 2
    out = np.concatenate([L[:, :half], R[:, half:]], axis=1)
    return Image.fromarray(out.astype(np.uint8))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--out-dir", default="透明底")
    ap.add_argument("--line-art", action="store_true",
                    help="线稿类（白底细线）：用更保守的参数，避免人物被抠掉")
    ap.add_argument("--suffix", default="")
    ap.add_argument("--hard-edge", action="store_true",
                    help="旧行为（二值 + 羽化，AG 对照用）：⛔ 正式交付别用，会留白边")
    ap.add_argument("--preview", action="store_true",
                    help="另存自检预览（左半棋盘格 | 右半深底），目视查白边与碎屑")
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    kw = dict(Tl=46, open_k=2) if args.line_art else dict(Tl=52, open_k=5)
    kw["hard_edge"] = args.hard_edge

    for p in args.inputs:
        out = cutout(p, **kw)
        stem = os.path.splitext(os.path.basename(p))[0]
        dst = os.path.join(args.out_dir, f"{stem}{args.suffix}.png")
        out.save(dst)
        pct = (np.asarray(out)[:, :, 3] > 128).mean() * 100
        warn = "  ⚠ 占比异常，检查参数" if not (15 <= pct <= 35) else ""
        print(f"  {stem:26} 不透明 {pct:5.1f}%{warn} -> {dst}")
        if args.preview:
            pv = os.path.join(args.out_dir, f"{stem}{args.suffix}_预览.png")
            preview(out).save(pv)
            print(f"      自检预览 -> {pv}")


if __name__ == "__main__":
    sys.exit(main())
