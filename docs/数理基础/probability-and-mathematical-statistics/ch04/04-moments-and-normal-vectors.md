---
title: "§4.4–4.5 矩、分位数与多元正态（Moments, Quantiles and Normal Vectors）"
status: draft
tags: [math-physics, probability, moments, multivariate-normal]
created: 2026-12-15
updated: 2026-12-15
sources:
  - "test2 第 3 讲，课堂记录 53:19–117:34 与截图 048–095"
  - "第八次作业，习题四 B33、B35"
---

# §4.4–4.5 矩、分位数与多元正态（Moments, Quantiles and Normal Vectors）

## 矩、分位数和众数

**矩**（moment）是幂的平均。先看有没有减去均值，再看几次方。

| 名称 | 定义 | 最常用的情形 |
| --- | --- | --- |
| $k$ 阶原点矩（raw moment） | $E(X^k)$ | 一阶是均值，二阶是 $D(X)+[E(X)]^2$ |
| $k$ 阶中心矩（central moment） | $E[(X-EX)^k]$ | 一阶为 0，二阶是方差 |
| $k+l$ 阶混合矩（mixed moment） | $E(X^kY^l)$ | $k=l=1$ 得 $E(XY)$ |
| 混合中心矩 | $E[(X-EX)^k(Y-EY)^l]$ | $k=l=1$ 得协方差 |

**上 $\alpha$ 分位数**（upper quantile）按右侧面积命名。对连续分布，$P(X>x_\alpha)=\alpha$，即 $F(x_\alpha)=1-\alpha$。例如标准正态 $z_{0.025}\approx1.96$，左侧面积是 0.975。中位数（median）把概率分成两半，众数（mode）是概率质量或密度达到最大的位置，可以不唯一。

## 把一组均值和协方差排成表

随机向量 $\boldsymbol X=(X_1,\ldots,X_n)^\mathsf T$ 的均值向量 $\boldsymbol\mu$ 逐项写 $E(X_i)$。协方差矩阵（covariance matrix）$\Sigma$ 的第 $i,j$ 格写 $\operatorname{Cov}(X_i,X_j)$。它关于对角线对称，对角线上是**方差**。若 $\boldsymbol Y=A\boldsymbol X+\boldsymbol b$，则

$$
E(\boldsymbol Y)=A\boldsymbol\mu+\boldsymbol b,\qquad
\operatorname{Cov}(\boldsymbol Y)=A\Sigma A^\mathsf T.
$$

每一行是一个新变量的系数。不会矩阵乘法时，逐个算新变量的期望、方差、两两协方差，再填表即可。上式不要求正态。

## 多元正态（Multivariate Normal）

$\boldsymbol X\sim N(\boldsymbol\mu,\Sigma)$ 表示任意线性组合都服从一维正态（允许方差为零的常量）。解题常用四条性质。

1. 任选几个分量仍联合正态。反过来，独立的一维正态变量放在一起构成正态向量。
2. 单个线性组合 $\boldsymbol a^\mathsf T\boldsymbol X$ 服从 $N(\boldsymbol a^\mathsf T\boldsymbol\mu,\boldsymbol a^\mathsf T\Sigma\boldsymbol a)$。
3. 多个线性组合放在一起仍联合正态，直接用上面的矩阵公式写出分布。
4. 在联合正态前提下，分量相互独立、两两不相关、协方差矩阵为对角矩阵三者等价。

例如求 $P(3Y>4+2X)$，令 $W=3Y-2X$。由联合正态知 $W$ 正态，均值为 $3\mu_Y-2\mu_X$，方差为 $9D(Y)+4D(X)-12\operatorname{Cov}(X,Y)$，再算 $1-\Phi((4-EW)/\sqrt{D(W)})$（方差为正时）。

### 作业｜习题四 B33：从三维正态得到二维正态 { #b33 }

**题目。**已知 $\boldsymbol X$ 联合正态，求边际分布、两两相关与独立性以及 $(X_1-X_2,X_3-X_1)^\mathsf T$ 的分布。给定

$$
\boldsymbol\mu=(0,0,1)^\mathsf T,\qquad
\Sigma=\begin{pmatrix}1&2&-1\\2&16&0\\-1&0&4\end{pmatrix}.
$$

**解。**边际依次为 $N(0,1),N(0,16),N(1,4)$。非对角元除以相应标准差之积，得 $\rho_{12}=1/2,\rho_{13}=-1/2,\rho_{23}=0$。只有 $X_2,X_3$ 这对独立。

记 $U=X_1-X_2,V=X_3-X_1$，均值为 $0,1$。逐项展开

$$
\begin{aligned}
D(U)&=1+16-2(2)=13,\\
D(V)&=4+1-2(-1)=7,\\
\operatorname{Cov}(U,V)&=-1-1-0+2=0.
\end{aligned}
$$

因此 $(U,V)^\mathsf T\sim N\left(\begin{pmatrix}0\\1\end{pmatrix},\begin{pmatrix}13&0\\0&7\end{pmatrix}\right)$，且 $U,V$ 独立。

### 作业｜习题四 B35：平均身高超过阈值 { #b35 }

**题目。**身高（厘米）服从 $N(170,144)$。独立抽 4 人，平均身高超过 176 的概率是多少？

**解。**四人的平均值是正态变量的线性组合，方差为 $4(1/4)^2\cdot144=36$。故 $\bar X\sim N(170,36)$，$P(\bar X>176)=1-\Phi((176-170)/6)\approx0.1587$。这里样本只有 4 人，结论仍是精确的，因为总体本身正态。
