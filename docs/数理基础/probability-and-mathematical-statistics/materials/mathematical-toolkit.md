---
title: "概统做题用的数学工具"
status: draft
tags: [math-physics, probability, statistics, calculus, review]
created: 2026-12-16
updated: 2026-12-16
sources:
  - "本课程 §3.5 至 §7.2 的作业与第二次小测重点题"
  - "本站数学分析考前梳理中的导数表、不定积分表及数学分析 II 重积分笔记"
---

# 概统做题用的数学工具

| 题目 | 要用的计算 |
| --- | --- |
| 求概率、期望、方差 | [定积分与对称性](#integral) · [指数积分](#exp) |
| 求边际、协方差、和的密度 | [二重积分与分段](#region) |
| 求样本方差、加权平均 | [求和与平方展开](#sum) |
| 证明收敛、反求样本量 | [极限与不等式](#limit) |
| 求 MLE、最小均方误差 | [对数、求导与最值](#opt) |

## 定积分与对称性 { #integral }

**先看对谁积分。** 对 $x$ 积分时，$\theta$ 是常数。若 $G'=g$，则 $\int_a^b g(x)\,dx=[G(x)]_a^b=G(b)-G(a)$。

| 被积函数 | 原函数 | 常用结果 |
| --- | --- | --- |
| $x^r$，$r\ne-1$ | $x^{r+1}/(r+1)$ | $\int_0^1x^r\,dx=1/(r+1)$，须 $r>-1$ |
| $1/x$，$x>0$ | $\ln x$ | $\int_1^b dx/x=\ln b$，$b>0$ |
| $e^{-\lambda x}$，$\lambda>0$ | $-e^{-\lambda x}/\lambda$ | $\int_t^\infty\lambda e^{-\lambda x}\,dx=e^{-\lambda t}$ |

[题 9](quiz-2-key-problems.md#q9) 的密度为 $\theta x^{\theta-1}$，$0<x<1$，$\theta>0$。求均值时多乘一个 $x$，幂次就多 1。

$$
E(X)=\int_0^1 x\cdot\theta x^{\theta-1}\,dx
=\theta\left[\frac{x^{\theta+1}}{\theta+1}\right]_0^1
=\frac{\theta}{\theta+1}.
$$

**对称区间**上，看整个被积函数。奇函数积分为 0，偶函数只积右半边再乘 2。[题 5](quiz-2-key-problems.md#q5) 中 $X\sim U(-1,1)$，密度 $1/2$ 正好抵消这个 2。

$$
E(X)=0,\qquad E|X|=2\int_0^1\frac x2\,dx=\frac12,\qquad
E(X^2)=2\int_0^1\frac{x^2}2\,dx=\frac13.
$$

??? tip "换元和变上限求导（substitution / chain rule）"

    换元时一起换微分和上下限。令 $u=x^2/(2\theta)$，$\theta>0$，则 $du=(x/\theta)\,dx$。[七 A7](../ch07/01-point-estimation.md#a7) 的尾概率在 $t\ge0$ 时为

    $$
    \int_t^\infty \frac{x}{\theta}e^{-x^2/(2\theta)}\,dx
    =\int_{t^2/(2\theta)}^\infty e^{-u}\,du=e^{-t^2/(2\theta)}.
    $$

    反过来，若 $f$ 连续，$\frac{d}{dt}\int_a^{g(t)}f(x)\,dx=f(g(t))g'(t)$。下限也在变时，减去下限对应的那一项。例如 $t>0$ 时，$\frac{d}{dt}\int_{-t}^{t}f(x)\,dx=f(t)+f(-t)$。

## 幂乘指数怎么积 { #exp }

看到 $x^m e^{-\lambda x}$，让幂函数求导降次，指数函数积分。$\lambda>0$，$m$ 为非负整数时，

$$
I_m=\int_0^\infty x^m e^{-\lambda x}\,dx=\frac{m!}{\lambda^{m+1}}.
$$

[四 B6](../ch04/01-expectation.md#b6) 中 $\int_0^\infty x^2 e^{-2x}\,dx=2!/2^3=1/4$。若密度是 $\lambda e^{-\lambda x}$，还要乘前面的 $\lambda$，所以 $E(X^2)=2/\lambda^2$。

??? note "用分部积分（integration by parts）推一次"

    $\int u\,dv=uv-\int v\,du$。取 $u=x^m$，$dv=e^{-\lambda x}dx$，则 $v=-e^{-\lambda x}/\lambda$。当 $m\ge1$ 时，

    $$
    I_m=\left[-\frac{x^m e^{-\lambda x}}{\lambda}\right]_0^\infty
    +\frac m\lambda I_{m-1}=\frac m\lambda I_{m-1}.
    $$

    上限取极限，指数衰减比幂增长快，故边界项为 0。一直降到 $I_0=1/\lambda$ 即可。

## 二重积分与分段 { #region }

**内层看截线，外层看投影。** [题 1](quiz-2-key-problems.md#q1) 的联合密度在 $0<y<x<1$ 上为 2。求 $E(XY)$ 就积 $xy\cdot2$。

- 先积 $y$，固定 $x$，竖着从 $y=0$ 积到 $y=x$。整个区域在横轴上占 $0<x<1$。
- 先积 $x$，固定 $y$，横着从 $x=y$ 积到 $x=1$。外层是 $0<y<1$。

$$
\begin{aligned}
E(XY)&=\int_0^1\int_0^x 2xy\,dy\,dx
=\int_0^1[xy^2]_0^x\,dx=\int_0^1x^3\,dx=\frac14,\\
E(XY)&=\int_0^1\int_y^1 2xy\,dx\,dy
=\int_0^1(y-y^3)\,dy=\frac14.
\end{aligned}
$$

??? example "求和的密度时，在哪里分段？"

    [三 B10](../ch03/05-sums-and-extremes.md#b10) 给出 $0<x<1,\ 0<y<2$。固定 $z=x+y$，代入 $y=z-x$，得到 $z-2<x<z$。两个区间取交集，下限取大，上限取小。

    $$
    \max(0,z-2)<x<\min(1,z).
    $$

    $z=1$ 时上限从 $z$ 换成 1，$z=2$ 时下限从 0 换成 $z-2$。因此 $0<z<3$ 分三段，区间外密度为 0。

    ![直线 x+y=z 与矩形相交，交段的横向投影依次变长、保持不变、变短](../assets/sum-slices.webp)

    自绘。横轴下方的绿线标出 $x$ 的积分区间。[来源与许可](../assets/README.md)。

## 求和与平方展开 { #sum }

下式从 $i=1$ 加到 $n$。常数加 $n$ 次变成 $n$ 倍，$\sum x_i=n\bar x$。

$$
\sum i=\frac{n(n+1)}2,\qquad
\sum i^2=\frac{n(n+1)(2n+1)}6.
$$

[五 B5](../ch05/01-law-of-large-numbers.md#b5) 中权重 $w_i=2i/[n(n+1)]$。算期望用 $\sum w_i=1$，独立时算方差用 $\sum w_i^2=2(2n+1)/[3n(n+1)]$。

**样本方差**常用 $\sum(x_i-\bar x)=0$ 消掉交叉项。把 $x_i-a$ 拆成 $(x_i-\bar x)+(\bar x-a)$，平方后求和得

$$
\sum(x_i-a)^2=\sum(x_i-\bar x)^2+n(\bar x-a)^2.
$$

取 $a=0$ 得 $\sum(x_i-\bar x)^2=\sum x_i^2-n\bar x^2$。取 $a=\mu$ 就能比较[题 7](quiz-2-key-problems.md#q7) 的两种平方和。

??? note "几何级数与泊松求和"

    $|q|<1$ 时，$\sum_{k=0}^\infty q^k=1/(1-q)$。对 $q$ 求导得 $\sum_{k=1}^\infty kq^{k-1}=1/(1-q)^2$，可用来求几何分布的均值。

    泊松求和先约阶乘，再换下标。若 $X\sim\operatorname{Pois}(\lambda)$，利用 $\sum_{j=0}^\infty\lambda^j/j!=e^\lambda$，

    $$
    E(X)=e^{-\lambda}\sum_{k=1}^\infty\frac{k\lambda^k}{k!}
    =\lambda e^{-\lambda}\sum_{j=0}^\infty\frac{\lambda^j}{j!}=\lambda.
    $$

## 极限与不等式 { #limit }

| 看到的式子 | 怎么化简 |
| --- | --- |
| $q^n$，固定 $\lvert q\rvert<1$ | 趋于 0。例如 [五 B4](../ch05/01-law-of-large-numbers.md#b4) 的 $(1-\varepsilon/a)^n$，其中 $0<\varepsilon<a$ |
| 关于 $n$ 的分式 | 同除以分母最高次幂。例如 $(2n+1)/(n^2+n)=(2/n+1/n^2)/(1+1/n)\to0$ |
| 两个随机和的比值 | 上下同除以 $n$，分别用大数定律。分母极限非零才可直接相除，见[题 5](quiz-2-key-problems.md#q5) |
| 绝对值与对数 | $\lvert x-a\rvert<d$ 等价于 $a-d<x<a+d$。$-\ln x>y$ 等价于 $0<x<e^{-y}$，见[题 12](quiz-2-key-problems.md#q12) |

**反求样本量**　若 $c,d>0$，则 $c/\sqrt n\le d$ 等价于 $n\ge(c/d)^2$，最小整数向上取整。若要求严格大于整数 $m$，最小取 $m+1$。

??? example "式子里同时有 n 和根号 n"

    [五 B9](../ch05/02-central-limit-theorem.md#b9) 中令 $u=\sqrt n>0$，两边乘正分母。

    $$
    \frac{0.75n-79.5}{\sqrt{0.1875n}}\ge1.645
    \iff 0.75u^2-1.645\sqrt{0.1875}\,u-79.5\ge0.
    $$

    抛物线开口向上，一根负、一根正。取 $u$ 大于等于正根，再平方得 $n\ge116.24$（约）。正态近似给出候选值 117，精确最小值还要用原分布核对。

## 对数、求导与最值 { #opt }

**对谁求导，谁才是变量。** 求极大似然估计（MLE）时，观测值 $x_i$ 和样本量 $n$ 都是常数。先写参数范围，再在 $L>0$ 处取对数。$\ln$ 递增，最大值的位置不变。

| 原式 | 常用变形或导数 |
| --- | --- |
| 乘积、幂 | $\ln\prod_i a_i=\sum_i\ln a_i$，$\ln(a^b)=b\ln a$，底数为正 |
| 复合函数 | $(\ln u)'=u'/u$，$(e^u)'=u'e^u$，$(u^r)'=r u^{r-1}u'$ |
| 含参数的分母 | $(1/\theta)'=-1/\theta^2$，$(-A/\theta)'=A/\theta^2$，$A$ 为常数 |

[题 9](quiz-2-key-problems.md#q9) 中，$0<x_i<1$，对 $\theta>0$ 求导。

$$
\begin{aligned}
L(\theta)&=\prod_i\theta x_i^{\theta-1}
=\theta^n\prod_i x_i^{\theta-1},\\
\ell(\theta)&=n\ln\theta+(\theta-1)\sum_i\ln x_i,\\
\ell'(\theta)&=\frac n\theta+\sum_i\ln x_i.
\end{aligned}
$$

令 $\ell'=0$ 得 $\hat\theta=-n/\sum_i\ln x_i$。每个 $\ln x_i<0$，所以解为正。又因整个区间上 $\ell''=-n/\theta^2<0$，此处取最大值。

- **单调函数看端点**。[题 10](quiz-2-key-problems.md#q10) 中 $\theta\le\min_i x_i$，似然递增，最大值就在允许的最右端。
- **二次函数看顶点**。$Ac^2+Bc+C$ 在 $A>0$ 时于 $c=-B/(2A)$ 取最小值。[题 11](quiz-2-key-problems.md#q11) 中 $nc^2+(nc-1)^2=n(n+1)c^2-2nc+1$，故 $c=1/(n+1)$。

[常用导数表](../../Mathematical%20Analysis/考前梳理/导数表与求导方法.md) · [不定积分表](../../Mathematical%20Analysis/考前梳理/不定积分表.md) · [重积分](../../Mathematical%20Analysis%20II/quick%20review/08_重积分.md)
