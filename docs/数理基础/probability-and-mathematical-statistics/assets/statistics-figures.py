"""Original plots for chapters 3–7. See README.md and source-manifest.json."""
from io import BytesIO
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
import numpy as np
from PIL import Image
from scipy.stats import norm, t, chi2, f, gamma

ROOT = Path(__file__).resolve().parent
BLUE, GREEN, ORANGE, INK = "#245a97", "#007967", "#bf540d", "#253c52"
plt.rcParams.update({
    "font.family": FontProperties(fname="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc").get_name(), "font.size": 12,
    "axes.unicode_minus": False, "axes.spines.top": False,
    "axes.spines.right": False, "axes.titlepad": 12,
    "axes.labelcolor": INK, "text.color": INK, "axes.edgecolor": "#708090",
    "svg.hashsalt": "probability-course", "svg.fonttype": "path",
})


def save(fig, name):
    fig.tight_layout(pad=1.15)
    svg = ROOT / (name + ".svg")
    fig.savefig(svg, metadata={"Date": None})
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")
    data = BytesIO()
    fig.savefig(data, format="png", dpi=155)
    Image.open(data).convert("RGB").save(ROOT / (name + ".webp"), quality=93)
    plt.close(fig)


def slices():
    fig, axes = plt.subplots(1, 3, figsize=(9, 3.4))
    for ax, z, label in zip(axes, (.6, 1.5, 2.6), ("z", "1", "3-z")):
        lo, hi = max(0, z-2), min(1, z)
        ax.fill([0, 1, 1, 0], [0, 0, 2, 2], color="#e0eef7", ec=BLUE)
        ax.plot([lo, hi], [z-lo, z-hi], color=ORANGE, lw=3)
        ax.vlines([lo, hi], -.14, [z-lo, z-hi], color=GREEN, ls=":")
        ax.plot([lo, hi], [-.14, -.14], color=GREEN, lw=4)
        ax.set(xticks=[0, 1], yticks=[0, 1, 2], xlim=(-.08, 1.08), ylim=(-.22, 2.1),
               xlabel=rf"投影宽度 $={label}$", title=rf"$x+y={z}$")
    save(fig, "sum-slices")


def correlation():
    fig, axes = plt.subplots(1, 3, figsize=(9, 3))
    x = np.linspace(-1, 1, 13)
    for ax, y, label in zip(axes, (x, -x, x*x), ("1", "-1", "0")):
        ax.axvline(0, color="#aabbcc", lw=1)
        ax.axhline(0, color="#aabbcc", lw=1)
        ax.scatter(x, y, c=BLUE if label != "0" else ORANGE, s=32, zorder=2)
        ax.set(xticks=[-1, 0, 1], yticks=[-1, 0, 1], title=rf"$\rho={label}$",
               ylim=(-1.12, 1.12), xlabel="x", ylabel="y")
    save(fig, "correlation-shapes")


def averages():
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.5, 3.65))
    x, z = np.linspace(0, 3, 600), np.linspace(-3.5, 4, 700)
    for n, color in zip((1, 4, 25), (ORANGE, GREEN, BLUE)):
        a.plot(x, gamma.pdf(x, n, scale=1/n), color=color, lw=2, label=f"n = {n}")
        b.plot(z, gamma.pdf(n+z*np.sqrt(n), n)*np.sqrt(n), color=color, lw=2)
    b.plot(z, norm.pdf(z), ls="--", color=INK, lw=1.7, label="标准正态")
    a.set(title="样本均值的密度", xlabel=r"$\bar X$", xlim=(0, 3))
    b.set(title="标准化后的密度", xlabel=r"$\sqrt{n}(\bar X-1)$", xlim=(-3.5, 4))
    for ax in (a, b):
        ax.set_ylim(bottom=0)
        ax.legend(frameon=False)
    save(fig, "mean-and-clt")


def quantiles():
    fig, axes = plt.subplots(2, 2, figsize=(8.5, 5.2))
    for ax, rv, left, right, title in zip(
        axes.flat, (norm(), t(5), chi2(6), f(5, 10)), (-3.5, -4, 0, 0),
        (3.5, 4, 20, 6), ("N(0,1)", "t(5)", r"\chi^2(6)", "F(5,10)")
    ):
        q = rv.isf(.05)
        x = np.linspace(left, right, 500)
        tail = np.linspace(q, right, 200)
        ax.plot(x, rv.pdf(x), color=BLUE, lw=2)
        ax.fill_between(tail, rv.pdf(tail), color=ORANGE)
        ax.vlines(q, 0, rv.pdf(q), color=ORANGE, lw=1.5)
        ax.set(xticks=[0, q], xticklabels=["0", f"{q:.3f}"], yticks=[],
               xlim=(left, right), title=rf"${title}$")
        ax.set_ylim(bottom=0)
        ax.annotate("5%", (q+.025*(right-left), .25*rv.pdf(q)),
                    (q+.045*(right-left), .55*max(rv.pdf(x))), color=ORANGE,
                    arrowprops={"arrowstyle": "->", "color": ORANGE})
    save(fig, "upper-quantiles")


def likelihood():
    fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.6))
    x = np.linspace(0, 1, 400)
    a.plot(x, x**7*(1-x)**3 / (.7**7*.3**3), color=BLUE, lw=2.5)
    a.vlines(.7, 0, 1, color=ORANGE, ls=":")
    a.scatter([.7], [1], color=ORANGE, zorder=3)
    a.set(title="10 次中成功 7 次", xlabel="成功概率 p", xticks=[0, .7, 1],
          ylabel="似然 / 最大似然", xlim=(0, 1))
    x = np.linspace(6, 12, 200)
    b.plot(x, (6/x)**3, color=BLUE, lw=2.5)
    b.plot([0, 6], [0, 0], color=BLUE, lw=2.5)
    b.vlines(6, 0, 1, color=ORANGE, ls=":")
    b.scatter([6], [1], color=ORANGE, zorder=3)
    b.scatter([6], [0], facecolor="white", edgecolor=BLUE, zorder=3)
    b.set(title="均匀样本 1、2、6", xlabel=r"上界 $\theta$", xticks=[0, 6, 12], xlim=(0, 12))
    for ax in (a, b):
        ax.set(ylim=(-.05, 1.09), yticks=[0, .5, 1])
    save(fig, "likelihood-peaks")


if __name__ == "__main__":
    for draw in (slices, correlation, averages, quantiles, likelihood):
        draw()
