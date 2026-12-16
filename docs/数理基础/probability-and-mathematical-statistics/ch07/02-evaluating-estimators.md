---
title: "§7.2 估计量的评价（Evaluating Estimators）"
status: draft
tags: [math-physics, probability, statistics, estimation, mse]
created: 2026-12-15
updated: 2026-12-15
sources:
  - "test2 第 6 讲，课堂记录 123:35–148:38 与截图 118–153"
  - "第十一次作业，习题七 B6、B7"
---

# §7.2 估计量的评价（Evaluating Estimators）

设目标是 $\theta$，估计量记为 $T$。每抽一批数据会得到一个新估计。想知道平均有没有偏、波动有多大、样本增多后会不会接近真值，要分别检查。

## 四种判断

| 题目问法 | 判断方法 |
| --- | --- |
| 无偏性（unbiasedness） | 对每个 $\theta$，$E(T)=\theta$。偏差为 $E(T)-\theta$ |
| 有效性（efficiency） | 比较同一目标的无偏估计量，方差更小的更有效 |
| 均方误差（mean squared error，MSE） | $E[(T-\theta)^2]=D(T)+[E(T)-\theta]^2$，有偏也能比较 |
| 相合性（consistency） | 对任意 $\varepsilon>0$，$P(\lvert T_n-\theta\rvert\ge\varepsilon)\to0$ |

比较优劣要看整个参数范围。若两条误差曲线交叉，就分情况。MSE 公式把 $T-\theta$ 拆成 $(T-ET)+(ET-\theta)$ 后平方取期望，交叉项为零。

**怎样证明相合？** 若 MSE 趋于 0，用 $P(|T_n-\theta|\ge\varepsilon)\le\operatorname{MSE}(T_n)/\varepsilon^2$。若是样本平均的连续函数，直接用大数定律。例如 $A_2\to E(X^2)$、$\bar X\to\mu$（依概率），所以 $B_2=A_2-\bar X^2$ 与 $S^2=nB_2/(n-1)$ 都相合地估计 $\sigma^2$。

**无偏和相合可以分开。** 只用第一个观测 $X_1$ 估计总体均值，虽无偏，样本增多也不变，非退化时不相合。$B_2$ 有偏却相合。偏差趋于 0 叫渐近无偏（asymptotically unbiased），仅有这一条还不能控制波动。

## 课堂例题：均匀分布上界怎样估得更准

设 $X_i$ 相互独立且均服从 $U[0,\theta]$，$n\ge2$。比较矩估计 $2\bar X$ 与极大似然估计 $M=X_{(n)}$。

**先看偏差。** $E(2\bar X)=\theta$。由 $F_M(x)=(x/\theta)^n$（$0<x<\theta$），求导、积分得

$$
E(M^k)=\int_0^\theta x^k\frac{nx^{n-1}}{\theta^n}\,dx
=\frac n{n+k}\theta^k,\qquad k=1,2.
$$

所以 $M$ 平均偏小，把它乘 $(n+1)/n$ 就无偏。一般地，若 $E(T)=a\theta+b$ 且 $a\ne0$、$a,b$ 已知，$(T-b)/a$ 无偏。

**比较两个无偏量。** 用二阶矩减均值平方算 $D(M)$，得

$$
D(2\bar X)=\frac{\theta^2}{3n},\qquad
D\left(\frac{n+1}nM\right)=\frac{\theta^2}{n(n+2)}.
$$

校正后的最大值更有效。若比较**未经校正**的 $M$ 和 $2\bar X$，要计入偏差，$\operatorname{MSE}(M)=2\theta^2/[(n+1)(n+2)]$。$n=2$ 时二者相等，$n\ge3$ 时 $M$ 的 MSE 更小。

### 正态方差的两个分母

正态样本中 $U=(n-1)S^2/\sigma^2\sim\chi^2(n-1)$。用 $D(U)=2(n-1)$ 和 $B_2=(n-1)S^2/n$ 得

$$
\operatorname{MSE}(S^2)=\frac{2\sigma^4}{n-1},\qquad
\operatorname{MSE}(B_2)=\frac{(2n-1)\sigma^4}{n^2}.
$$

$S^2$ 无偏，$B_2$ 的 MSE 更小。若两组独立正态样本有共同方差，合并方差 $S_w^2$ 无偏，方差为 $2\sigma^4/(n_1+n_2-2)$，比单独用任一组更小。

### 作业｜习题七 B6：怎样选常数使误差最小 { #b6 }

**题目。**样本来自 $f(x)=e^{-x/\theta}/\theta$，$x>0,\theta>0$。证明 $\bar X$ 是矩估计量和 MLE。在 $T=c\sum X_i$ 中找 MSE 最小者，并判断相合性。

**解。**$E(X)=\theta$，矩估计为 $\bar X$。对数似然 $\ell=-n\ln\theta-\sum x_i/\theta$，导数为 $n(\bar x-\theta)/\theta^2$，在 $\bar x$ 处由正转负，故 MLE 也是 $\bar X$。

$E(T)=cn\theta,D(T)=nc^2\theta^2$。配方得

$$
\begin{aligned}
\operatorname{MSE}(T)&=\theta^2[nc^2+(nc-1)^2]\\
&=\theta^2\left[n(n+1)\left(c-\frac1{n+1}\right)^2+\frac1{n+1}\right].
\end{aligned}
$$

故 $c=1/(n+1)$，$T^*=\sum X_i/(n+1)$。最小 MSE 为 $\theta^2/(n+1)\to0$，于是 $T^*\xrightarrow{P}\theta$。若题目改问无偏，才取 $c=1/n$。

### 作业｜习题七 B7：把估计量改写为样本平均的函数 { #b7 }

**题目。**$f(x)=\lambda x^{\lambda-1}/\theta^\lambda$，$0<x<\theta$，两参数为正。固定 $\lambda=3$，求 $\theta$ 的矩估计量并判断无偏性。固定 $\theta=3$，求 $\lambda$ 的 MLE 并判断相合性。

**解。**第一问 $E(X)=\int_0^\theta 3x^3/\theta^3\,dx=3\theta/4$。故 $\hat\theta=4\bar X/3$，期望恰好为 $\theta$，无偏。

第二问 $\ell=n\ln\lambda+(\lambda-1)\sum\ln x_i-n\lambda\ln3$。令 $\ell'=n/\lambda-\sum\ln(3/x_i)=0$，且 $\ell''<0$，得

$$
\hat\lambda=\frac{n}{\sum\ln(3/X_i)}=\frac1{\bar Y},\qquad Y_i=\ln(3/X_i).
$$

对 $y\ge0$，$P(Y_i>y)=P(X_i<3e^{-y})=e^{-\lambda y}$，故 $E(Y_i)=1/\lambda$。由大数定律 $\bar Y\xrightarrow{P}1/\lambda>0$，取倒数得 $\hat\lambda\xrightarrow{P}\lambda$。
