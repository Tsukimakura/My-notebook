---
title: "§4.2 方差与标准差（Variance and Standard Deviation）"
status: draft
tags: [math-physics, probability, variance]
created: 2026-12-15
updated: 2026-12-15
sources:
  - "test2 第 2 讲，课堂记录 105:52–148:43 与截图 064–118"
  - "第七次作业，习题四 B18、B22"
---

# §4.2 方差与标准差（Variance and Standard Deviation）

一台机器每次装 100 克，另一台以相同概率装 90 或 110 克。两者均值都是 100 克。第二台每次偏离均值 10 克，偏差直接平均会正负抵消，所以先平方再平均。

## 先算平方的平均，再减平均的平方

记 $\mu=E(X)$，方差（variance）和标准差（standard deviation）分别为

$$
D(X)=\operatorname{Var}(X)=E[(X-\mu)^2]=E(X^2)-\mu^2,\qquad
\sigma=\sqrt{D(X)}.
$$

第二台的方差为 $100$ 平方克，标准差为 $10$ 克。标准差与原变量单位相同。$D(X)=0$ 当且仅当 $P(X=\mu)=1$。正均值时也可用变异系数（coefficient of variation）$\sigma/\mu$ 比较相对波动。

- 加常数只平移，乘 $a$ 把偏差也乘 $a$，故 $D(aX+b)=a^2D(X)$。
- $\sigma>0$ 时，$Z=(X-\mu)/\sigma$ 的均值为 0、方差为 1。**标准化不会改变分布的基本形状**，只有原来正态才得到标准正态。
- 独立时 $D(aX+bY)=a^2D(X)+b^2D(Y)$。即使是差，方差也相加。一般情形要补[协方差项](03-covariance.md)。

例如 100 袋独立同分布的货物，单袋方差为 $v$，总重方差为 $100v$。只称一袋再乘 100，所得方差为 $100^2v$。后者把同一次误差放大了 100 倍。

## 常用分布的期望与方差 { #moments }

记 $q=1-p$。等待次数包含最后一次成功，指数分布按速率记。

| 分布 | $E(X)$ | $D(X)$ |
| --- | --- | --- |
| 伯努利 $\operatorname{Bern}(p)$ | $p$ | $pq$ |
| 二项 $B(n,p)$ | $np$ | $npq$ |
| 泊松 $\operatorname{Pois}(\lambda)$ | $\lambda$ | $\lambda$ |
| 几何 $\operatorname{Geom}(p)$ | $1/p$ | $q/p^2$ |
| 负二项，等第 $r$ 次成功 | $r/p$ | $rq/p^2$ |
| 超几何，$N>1$ 个中成功比例 $p$，无放回抽 $n$ 个 | $np$ | $npq(N-n)/(N-1)$ |
| 均匀 $U(a,b)$ | $(a+b)/2$ | $(b-a)^2/12$ |
| 指数 $\operatorname{Exp}(\lambda)$ | $1/\lambda$ | $1/\lambda^2$ |
| 正态 $N(\mu,\sigma^2)$ | $\mu$ | $\sigma^2$ |

伯努利变量有 $X^2=X$，因此 $D(X)=p-p^2$。二项是 $n$ 个独立伯努利变量之和。指数密度若写成 $\theta^{-1}e^{-x/\theta}$，则 $\theta$ 是均值，方差为 $\theta^2$。

**泊松的平方项。**将 $k(k-1)$ 与 $k!$ 约分，$E[X(X-1)]=\sum_{k\ge2}e^{-\lambda}\lambda^k/(k-2)!=\lambda^2$。所以 $E(X^2)=\lambda^2+\lambda$。一般地，连续下降的 $r$ 个因子之积的期望为 $\lambda^r$。

### 作业｜习题四 B18：无放回抽球 { #b18 }

**题目。**15 个球中有 $a$ 个白球，不放回抽两个，白球数 $\xi$ 的期望为 $4/3$。求 $a$ 和方差。

**解。**每次抽到白球的边际概率都是 $a/15$，故 $2a/15=4/3$，得 $a=10$。两次不独立。用超几何公式得

$$
D(\xi)=2\cdot\frac23\cdot\frac13\cdot\frac{13}{14}=\frac{26}{63}.
$$

也可用 $P(\xi=2)=\binom{10}2/\binom{15}2=3/7$。因 $\xi$ 只取 $0,1,2$，$E(\xi^2)=E(\xi)+2P(\xi=2)$，再减 $[E(\xi)]^2$ 即可。

### 作业｜习题四 B22：随机改变符号 { #b22 }

**题目。**$X,Y$ 独立，均以相同概率取 0 或 1。求 $P(X+Y\ge1)$ 及 $Z=X(-1)^Y$ 的均值与方差。

**解。**和为零的概率是 $1/4$，故所求概率为 $3/4$。独立使 $E(Z)=E(X)E[(-1)^Y]=0$。平方后符号消失，$Z^2=X^2=X$，故 $D(Z)=1/2$。
