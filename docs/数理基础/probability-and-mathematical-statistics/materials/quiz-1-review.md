---
title: "第一次小测复习：知识主线与题型归纳"
status: draft
tags: [math-physics, probability, review, quiz]
created: 2026-11-03
updated: 2026-12-16
sources:
  - "本课程 ch01–ch03 笔记：第一章、第二章、第三章至 §3.4"
  - "教材习题一至三的 40 道已有作业题及解析，见 assets/exercise-sources.json"
  - "黄炜：PS ch1-2026.pdf、PS ch2-2026(1).pdf、PS ch3-2026.pdf"
---

# 第一次小测复习：知识主线与题型归纳

[小测真题与解析](quiz-1-exam.md) · [重点题与解答](quiz-1-key-problems.md) · [40 道作业按考点查](#homework) · [第二次小测前的自测](quiz-2-review.md#start)

## 事件与概率

**至少一个**常用 $1-P(\text{全不发生})$。**恰好一个**要排除同时发生。有限等可能时按个数比计算，分子分母都计顺序或都不计。区域内均匀取点才可直接用面积比。

| 问法 | 列式 |
| --- | --- |
| 至少一个发生 | $P(A\cup B)=P(A)+P(B)-P(AB)$ |
| 已知 $B$，求 $A$（given） | $P(A\mid B)=P(AB)/P(B)$，分母须为正 |
| 先分来源，再求结果（total probability） | 来源 $H_i$ 两两互斥且穷尽，略去零概率项。令 $w_i=P(H_i)P(A\mid H_i)$，则 $P(A)=\sum_i w_i$ |
| 已知结果，反推来源（Bayes） | $P(H_i\mid A)=w_i/\sum_j w_j$，分母须为正 |

**互斥**指 $AB=\varnothing$，**独立**指 $P(AB)=P(A)P(B)$。多个事件相互独立要求每个子组都满足乘法式。若只在给定天气后独立，先在每种天气下相乘，再按天气加权，见[题 3](quiz-1-key-problems.md#q3)。

??? note "计数、容斥与特殊模型"

    - 概率非负，$P(S)=1$，可列个两两互斥事件的概率可相加。三事件容斥为单项和减两两交之和，再加三重交。
    - 从 $n$ 个不同对象取 $k$ 个，无放回有序用 $n!/(n-k)!$，无序用 $\binom nk$。独立均匀放回有 $n^k$ 个等可能序列。
    - 独立元件正常概率为 $p_i$，串联可靠性为 $\prod_i p_i$，并联为 $1-\prod_i(1-p_i)$。
    - [生日与错排](../ch01/03-classical-probability.md)分别算“全不同”的补事件、用容斥排除所有配对。[短针投针](../ch01/04-geometric-probability.md)中针长 $b$ 小于线距 $a$，相交概率为 $2b/(\pi a)$。

## 从分布求概率 { #density }

先写取值范围（support）。**分布函数** $F(x)=P(X\le x)$（CDF）从 0 增至 1，单调不减、右连续。区间概率 $P(a<X\le b)=F(b)-F(a)$。

| 已知 | 怎么算 |
| --- | --- |
| 离散分布律（PMF） | 各点概率非负、和为 1。区间内逐点相加，$P(X=a)=F(a)-F(a-)$，其中 $F(a-)=P(X<a)$ |
| 连续密度（PDF） | $f\ge0$，总积分为 1。$F(x)=\int_{-\infty}^x f(t)\,dt$，在密度连续处 $F'=f$。单点概率为 0 |
| 混合分布 | 区间内的跳跃量与密度积分都要算，见[题 13](quiz-1-key-problems.md#q13) |

例如 $f(x)=2x$（$0<x<1$，其余为零），$F(t)=t^2$（$0<t<1$），当 $t\le0$ 时为 0，$t\ge1$ 时为 1。于是 $P(X>1/2)=1-1/4=3/4$。独立重复 5 次，超过 $1/2$ 的**次数**服从 $B(5,3/4)$。

## 常用分布 { #models }

| 观察什么 | 分布与公式 |
| --- | --- |
| 独立试验 $n$ 次，每次成功率 $p$，数成功次数 | 二项（binomial）$P(X=k)=\binom nk p^k(1-p)^{n-k}$，$n=1$ 即伯努利 |
| $a$ 红 $b$ 白，无放回取 $n$ 个，数红球 | 超几何（hypergeometric）$P(X=k)=\binom ak\binom b{n-k}/\binom{a+b}n$ |
| 独立同成功率，等到首次成功的试验次数 | 几何（geometric）$P(X=k)=(1-p)^{k-1}p$，$k\ge1$。等第 $r$ 次用[负二项](../ch02/01-random-variables-and-discrete-distributions.md) |
| 泊松过程在时间 $t$ 内的次数 | 泊松（Poisson）$P(N=k)=e^{-\lambda}\lambda^k/k!$，速率 $\nu$，平均次数 $\lambda=\nu t$ |
| 同一过程等到首次到达的时间 | 指数（exponential）$P(T>t)=P(N=0)=e^{-\nu t}$，$t\ge0$。与几何分布一样有无记忆性 |
| 在 $(a,b)$ 内均匀取值 | 均匀（uniform）密度为 $1/(b-a)$，区间外为 0 |

**正态标准化（standardization）**　$X\sim N(\mu,\sigma^2)$ 的第二个参数是方差。减均值，除以**标准差**，得到 $Z=(X-\mu)/\sigma\sim N(0,1)$。例如 $X\sim N(10,4)$，则 $P(X>12)=1-\Phi((12-10)/2)=1-\Phi(1)$。左尾用 $\Phi$，负数用 $\Phi(-z)=1-\Phi(z)$。

[离散分布与停止规则](../ch02/01-random-variables-and-discrete-distributions.md) · [连续分布与标准化](../ch02/03-continuous-distributions.md) · [各分布的期望与方差](../ch04/02-variance.md#moments)

## 变量变换

求 $Y=g(X)$ 的分布，先求值域，再写 $F_Y(y)=P(g(X)\le y)$。离散型合并同一输出的概率。连续型可先求 CDF 再求导。

例如 $Y=X^2$，$y>0$ 时要算 $P(-\sqrt y\le X\le\sqrt y)$。若 $-1<X<2$，到 $y=1$ 时左端碰到边界，之后积分下限固定为 $-1$。见[绝对值分段题](quiz-1-key-problems.md#q9)。

若 $g$ 严格单调且反函数 $h$ 可微，密度变换用 $f_Y(y)=f_X(h(y))|h'(y)|$。有多个分支时，只加原取值范围内的反解。

## 联合、边际与条件分布 { #joint }

联合分布给出两个变量同时取值的概率规律。求区域概率时，先把题设区域与密度非零区域取交集。

| 所求 | 离散型 | 连续型 |
| --- | --- | --- |
| 边际（marginal） | $p_{i\cdot}=\sum_j p_{ij}$ | $f_X(x)=\int f(x,y)\,dy$ |
| 条件（conditional） | $P(X=x_i\mid Y=y_j)=p_{ij}/p_{\cdot j}$ | $f_{X\mid Y}(x\mid y)=f(x,y)/f_Y(y)$ |
| 独立（independent） | 每格 $p_{ij}=p_{i\cdot}p_{\cdot j}$ | $f=f_Xf_Y$ 几乎处处成立，范围也要核对 |

条件分布的分母须为正。给定 $Y=y$ 时沿水平线取密度比，给定 $Y>y$ 时对区域求概率比。

**例**　$f(x,y)=2$，$0<y<x<1$，其余为零。固定 $x$，$y$ 从 0 到 $x$，故 $f_X(x)=\int_0^x2\,dy=2x$。给定 $X=x$ 后，$f_{Y\mid X}(y\mid x)=2/(2x)=1/x$，即 $Y$ 在 $(0,x)$ 上均匀分布。范围随 $x$ 变，两者不独立。

??? note "联合 CDF、二维正态与其他变换"

    $F(x,y)=P(X\le x,Y\le y)$。令 $y\to+\infty$ 得 $F_X(x)$。矩形 $(a,b]\times(c,d]$ 的概率为 $F(b,d)-F(a,d)-F(b,c)+F(a,c)$。

    联合正态时，独立等价于 $\rho=0$。仅边际正态不够。若 $|\rho|<1$，则

    $$
    Y\mid X=x\sim N\left(\mu_Y+\rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X),\ \sigma_Y^2(1-\rho^2)\right).
    $$

    $X\sim N(\mu,\sigma^2)$ 时，$aX+b\sim N(a\mu+b,a^2\sigma^2)$（$a\ne0$）。对任意连续 CDF，$F_X(X)\sim U(0,1)$，见[概率积分变换](../ch02/04-functions-of-random-variables.md)。

## 作业索引 { #homework }

??? example "按考点查 40 道作业及解析"

    | 考点 | 题号 |
    | --- | --- |
    | 事件关系、有限计数 | [一 A4](../ch01/01-sample-space-and-events.md#a4)、[一 B1](../ch01/02-frequency-and-probability.md#b1)、[一 B2](../ch01/03-classical-probability.md#b2)、[一 A10](../ch01/03-classical-probability.md#a10)、[一 A12](../ch01/03-classical-probability.md#a12)、[一 A14](../ch01/03-classical-probability.md#a14)、[一 A15](../ch01/03-classical-probability.md#a15) |
    | 来源混合、观察后更新 | [一 A20](../ch01/05-conditional-probability.md#a20)、[一 A22](../ch01/05-conditional-probability.md#a22)、[一 B6](../ch01/05-conditional-probability.md#b6)、[一 B10](../ch01/05-conditional-probability.md#b10) |
    | 可靠性、共同环境 | [一 B7](../ch01/06-independence.md#b7)、[一 B8](../ch01/06-independence.md#b8)、[二 B24](../ch02/03-continuous-distributions.md#b24) |
    | 列分布律、停止规则 | [二 A1](../ch02/01-random-variables-and-discrete-distributions.md#a1)、[二 A2](../ch02/01-random-variables-and-discrete-distributions.md#a2)、[二 B2](../ch02/01-random-variables-and-discrete-distributions.md#b2)、[二 B7](../ch02/01-random-variables-and-discrete-distributions.md#b7) |
    | 计数模型与分层模型 | [二 B12](../ch02/01-random-variables-and-discrete-distributions.md#b12)、[三 A10](../ch03/01-discrete-joint-distributions.md#a10)、[三 B2](../ch03/01-discrete-joint-distributions.md#b2poisson-thinning) |
    | CDF、参数与表格补全 | [二 A8](../ch02/02-distribution-functions.md#a8)、[二 B16](../ch02/02-distribution-functions.md#b16)、[二 B17](../ch02/03-continuous-distributions.md#b17)、[二 B18](../ch02/03-continuous-distributions.md#b18)、[三 A6](../ch03/01-discrete-joint-distributions.md#a6)、[三 A12](../ch03/02-joint-distribution-functions.md#a12-cdf-cdf) |
    | 均匀、正态、指数混合 | [二 A12](../ch02/03-continuous-distributions.md#a12)、[二 B27](../ch02/03-continuous-distributions.md#b27)、[二 B29](../ch02/03-continuous-distributions.md#b29) |
    | 函数映射与多分支 | [二 B32](../ch02/04-functions-of-random-variables.md#b32)、[二 B33](../ch02/04-functions-of-random-variables.md#b33)、[二 B36](../ch02/04-functions-of-random-variables.md#b36)、[二 B39](../ch02/04-functions-of-random-variables.md#b39) |
    | 同一试验导出的两个变量 | [三 A9](../ch03/01-discrete-joint-distributions.md#a9) |
    | 二维支撑、边际与条件密度 | [三 A18](../ch03/03-continuous-joint-distributions.md#a18)、[三 A20](../ch03/03-continuous-joint-distributions.md#a20)、[三 B4](../ch03/03-continuous-joint-distributions.md#b4)、[三 B5](../ch03/03-continuous-joint-distributions.md#b5) |
    | 点质量与连续质量并存 | [三 B3](../ch03/02-joint-distribution-functions.md#b3) |
