---
title: "第一次小测真题与解析"
status: draft
tags: [math-physics, probability, quiz, exam, exercises]
created: 2026-12-16
updated: 2026-12-16
sources:
  - "第一次小测试卷照片，题目按图转录"
  - "test2 第 3 讲 course_87789_sub_1997993/course_content.md，117:34–132:19，小测讲评与分值"
---

# 第一次小测真题与解析

[第一题 · 条件概率](#q1)（5 分） · [第二题 · 联合密度与独立性](#q2)（25 分） · [第一次小测复习](quiz-1-review.md)

## 一、条件概率、互斥与独立（5 分） { #q1 }

设 $A,B,C$ 为同一样本空间中的三个随机事件，且 $A$ 与 $C$ 独立，$B$ 与 $C$ 独立，$A$ 与 $\overline B$ 互斥。若已知 $P(A)=0.5$，$P(B)=0.6$，$P(C)=0.4$，求 $P(A\cup B\mid A\cup C)$。

??? success "解析"

    由互斥（mutually exclusive）得 $A\cap\overline B=\varnothing$。也就是说，$A$ 发生时 $B$ 必发生，故 **$A\subseteq B$**。把 $A\cup B$ 化简为 $B$，再用条件概率定义，

    $$
    P(A\cup B\mid A\cup C)
    =\frac{P(B\cap(A\cup C))}{P(A\cup C)}.
    $$

    由 $A,C$ 独立及 $B,C$ 独立，分别有

    $$
    P(A\cap C)=0.5\times0.4=0.20,\qquad
    P(B\cap C)=0.6\times0.4=0.24.
    $$

    **分子**中，$B\cap(A\cup C)=A\cup(B\cap C)$。由于 $A\subseteq B$，这两部分重叠的区域正是 $A\cap C$，要减去一次。

    $$
    \begin{aligned}
    P(B\cap(A\cup C))
    &=P(A)+P(B\cap C)-P(A\cap C)\\
    &=0.5+0.24-0.20=0.54.
    \end{aligned}
    $$

    **分母**用加法公式，$P(A\cup C)=0.5+0.4-0.20=0.70$。故

    $$
    P(A\cup B\mid A\cup C)=\frac{0.54}{0.70}=\boxed{\frac{27}{35}}.
    $$

## 二、联合密度与随机变量的独立性（25 分） { #q2 }

设二维随机变量 $(X,Y)$ 的联合概率密度函数为

$$
f(x,y)=
\begin{cases}
\dfrac{1}{\sqrt{2\pi}}e^{-x^2/2}\bigl[1+(2y-1)\sin x\bigr],
& x\in\mathbb R,\ 0<y<1,\\
0,&\text{其他}.
\end{cases}
$$

下文记标准正态密度为 $\varphi(x)=e^{-x^2/2}/\sqrt{2\pi}$。

### （1）边际密度（6 分） { #marginal }

求 $X,Y$ 的边际概率密度函数 $f_X(x),f_Y(y)$。

??? success "解析"

    求边际密度（marginal density）时，积分消去另一个变量。固定 $x\in\mathbb R$，有

    $$
    f_X(x)=\varphi(x)\left[1+\sin x\int_0^1(2y-1)\,dy\right]
    =\varphi(x),
    $$

    因为 $[y^2-y]_0^1=0$。固定 $0<y<1$，有

    $$
    f_Y(y)=\int_{-\infty}^{\infty}\varphi(x)\,dx
    +(2y-1)\int_{-\infty}^{\infty}\varphi(x)\sin x\,dx=1.
    $$

    第二个积分为零，因为 $\varphi(x)$ 是偶函数，$\sin x$ 是奇函数，乘积在全实轴上绝对可积且为奇函数。故

    $$
    f_X(x)=\varphi(x)\quad(x\in\mathbb R),\qquad
    f_Y(y)=\begin{cases}1,&0<y<1,\\0,&\text{其他}.\end{cases}
    $$

    即 $X\sim N(0,1)$，$Y\sim U(0,1)$。但联合密度中仍有 $(2y-1)\sin x$ 这一项，$f(x,y)$ 在一片区域内与 $f_X(x)f_Y(y)$ 不同，所以 $X,Y$ 不独立。

### （2）条件概率（8 分） { #conditional }

求 $P(-1/4<Y<1/4\mid X=\pi/2)$。

??? success "解析"

    $X$ 连续，$P(X=\pi/2)=0$。用条件密度（conditional density）计算。因 $\sin(\pi/2)=1$，

    $$
    f_{Y\mid X}(y\mid\pi/2)
    =\frac{f(\pi/2,y)}{f_X(\pi/2)}
    =\begin{cases}2y,&0<y<1,\\0,&\text{其他}.\end{cases}
    $$

    所求区间与 $(0,1)$ 的交集只有 $(0,1/4)$，故

    $$
    P\left(-\frac14<Y<\frac14\,\middle|\,X=\frac\pi2\right)
    =\int_0^{1/4}2y\,dy=\boxed{\frac1{16}}.
    $$

### （3）指示变量的分布函数（4 分） { #cdf }

令 $\xi=\begin{cases}1,&X>0,\\0,&X\le0.\end{cases}$ 求 $\xi$ 的分布函数。

??? success "解析"

    标准正态分布关于 0 对称，故 $P(\xi=0)=P(X\le0)=1/2$，$P(\xi=1)=1/2$。题目要求分布函数（CDF），要写出每个实数 $s$ 对应的累计概率。

    $$
    F_\xi(s)=P(\xi\le s)=
    \begin{cases}
    0,&s<0,\\
    1/2,&0\le s<1,\\
    1,&s\ge1.
    \end{cases}
    $$

    在 $s=0$ 处已经计入 $\xi=0$，在 $s=1$ 处两个取值都已计入。

### （4）变换后的独立性（7 分） { #independence }

令 $T=|2Y-1|$，判断 $T$ 与 $\xi$ 的独立性，并给出详细理由。

??? success "解析"

    **$T$ 与 $\xi$ 独立。** $T$ 连续，$\xi$ 离散，用联合分布函数（joint CDF）检验独立性。关键在于 $T\le t$ 对应一个关于 $y=1/2$ 对称的区间。

    **先求 $F_T$。** 当 $0\le t\le1$ 时，

    $$
    T\le t\iff \frac{1-t}{2}\le Y\le\frac{1+t}{2}.
    $$

    记这个区间为 $I_t$。由 $Y\sim U(0,1)$，概率就是区间长度 $t$，所以

    $$
    F_T(t)=\begin{cases}0,&t<0,\\t,&0\le t\le1,\\1,&t>1.\end{cases}
    $$

    **再算联合概率。** 当 $0\le s<1$ 时，$\xi\le s$ 等价于 $X\le0$。区间 $I_t$ 上，$2y-1$ 在中点两侧的积分恰好抵消。因此对 $0\le t\le1$，

    $$
    \begin{aligned}
    P(T\le t,\xi=0)
    &=\int_{-\infty}^0\varphi(x)
      \left[t+\sin x\int_{I_t}(2y-1)\,dy\right]dx\\
    &=t\int_{-\infty}^0\varphi(x)\,dx
    =\frac t2.
    \end{aligned}
    $$

    当 $t<0$ 时该概率为 0，当 $t>1$ 时为 $P(\xi=0)=1/2$。合起来就是 $P(T\le t,\xi=0)=F_T(t)/2$。

    **最后覆盖 $\xi$ 的全部情形。** 对任意 $t,s\in\mathbb R$，

    $$
    F_{T,\xi}(t,s)=
    \begin{cases}
    0,&s<0,\\
    F_T(t)/2,&0\le s<1,\\
    F_T(t),&s\ge1
    \end{cases}
    =F_T(t)F_\xi(s).
    $$

    这就证明了独立性。原来的 $X,Y$ 不独立，但取绝对值后，$Y$ 在中点两侧等距离的取值合并，联合密度中依赖 $x$ 的那部分在积分时抵消了。
