---
title: "§6.1 总体、样本与统计量（Random Samples and Statistics）"
status: draft
tags: [math-physics, probability, statistics, sampling]
created: 2026-12-15
updated: 2026-12-15
sources:
  - "test2 第 4 讲截图 105–133、第 5 讲课堂记录 03:00–43:48 与截图 001–048"
  - "第九次作业，习题六 A1"
---

# §6.1 总体、样本与统计量（Random Samples and Statistics）

一批灯泡的平均寿命未知，抽三只测得 2、4、6 小时。**总体均值** $\mu$ 是想知道的量。**样本均值** $\bar X$ 是用来估计它的公式。这次算出的 $\bar x=4$ 是具体结果。再抽一次，$\mu$ 不变，$\bar x$ 可能变。

## 总体、样本、观测值

- **总体（population）** 是研究对象的全体，可以有限或无限。每个对象是一个个体（individual）。用随机变量 $X$ 描述所关心的特征，用分布 $F$ 描述总体规律。
- **简单随机样本（simple random sample）** $X_1,\ldots,X_n$ 在本课程中指独立且都与 $X$ 同分布。$n$ 为样本量（sample size）。有限总体无放回抽样通常不满足独立性。
- 观测前用大写 $X_i$，观测后用小写 $x_i$。未知参数（parameter）如 $\mu,\sigma^2$ 是固定的。

独立使联合分布可以相乘，同分布使每项都用同一个函数。离散型联合概率为 $\prod_i p(x_i)$，连续型联合密度为 $\prod_i f(x_i)$。写完乘积，还要写**每一个样本值的范围**。

### 作业｜习题六 A1：写出样本联合分布 { #a1 }

**题目。**从下列四个总体各取容量为 $n$ 的简单随机样本，写联合分布律或联合密度。

**解。**各式中的和、积都从 1 到 $n$，所列范围之外取零。

| 总体 | 联合概率或密度 | 对每个 $x_i$ 的要求 |
| --- | --- | --- |
| $B(10,0.2)$ | $\prod_i[\binom{10}{x_i}0.2^{x_i}0.8^{10-x_i}]$ | $0,1,\ldots,10$ |
| $\operatorname{Pois}(1)$ | $e^{-n}/\prod_i x_i!$ | 非负整数 |
| $N(0,1)$ | $(2\pi)^{-n/2}\exp(-\sum_i x_i^2/2)$ | 实数 |
| $\operatorname{Exp}(1)$ | $\exp(-\sum_i x_i)$ | $x_i>0$ |

例如最后一行，$e^{-x_1}\cdots e^{-x_n}=e^{-\sum x_i}$。若把速率 1 换成未知的 $\lambda$，得到 $\lambda^n e^{-\lambda\sum x_i}$。固定数据后拿它比较不同 $\lambda$，就是[似然函数](../ch07/01-point-estimation.md)。

## 什么叫统计量（Statistic）

给了数据就能算出来，公式里没有未知参数，这样的样本函数叫统计量。$\bar X$、最大值 $X_{(n)}$、最小值 $X_{(1)}$ 都是。若 $\mu$ 未知，$\bar X-\mu$ 就算不出来。统计量的**分布**仍可以含未知参数。

| 统计量 | 公式 | 数据 $2,4,6$ |
| --- | --- | --- |
| 样本均值（sample mean） | $\bar X=\frac1n\sum X_i$ | $4$ |
| 样本方差（sample variance） | $S^2=\frac1{n-1}\sum(X_i-\bar X)^2$ | $4$ |
| 样本 $k$ 阶原点矩 | $A_k=\frac1n\sum X_i^k$ | $A_2=56/3$ |
| 样本 $k$ 阶中心矩 | $B_k=\frac1n\sum(X_i-\bar X)^k$ | $B_2=8/3$ |

样本标准差 $S=\sqrt{S^2}$。数值计算时可用 $B_2=A_2-\bar X^2$ 和 $S^2=nB_2/(n-1)$。

## 样本方差为什么除以 n−1

设总体均值为 $\mu$，方差为 $\sigma^2<\infty$，$n\ge2$。独立同分布给出 $E(\bar X)=\mu,D(\bar X)=\sigma^2/n$。把每个偏差写成 $X_i-\mu=(X_i-\bar X)+(\bar X-\mu)$。由于 $\sum(X_i-\bar X)=0$，平方求和时交叉项消失。

$$
\sum(X_i-\bar X)^2=\sum(X_i-\mu)^2-n(\bar X-\mu)^2.
$$

两边取期望，右边为 $n\sigma^2-n(\sigma^2/n)=(n-1)\sigma^2$。因此

$$
E(S^2)=\sigma^2,\qquad E(B_2)=\frac{n-1}{n}\sigma^2.
$$

用样本自己算出的中心，平均会少算一些波动。分母改成 $n-1$ 正好补回来。以上结论不要求正态，也不能由此推得 $E(S)=\sigma$。

## 抽样分布（Sampling Distribution）

反复抽取同样大小的样本，每次都算一次统计量，这些结果遵循的分布就是抽样分布。例如从伯努利总体抽两个，$\bar X$ 可取 $0,1/2,1$，相应概率为 $(1-p)^2,2p(1-p),p^2$。总体只取 0 或 1，样本均值却有三种可能。
