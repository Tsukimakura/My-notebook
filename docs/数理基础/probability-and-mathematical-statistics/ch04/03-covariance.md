---
title: "§4.3 协方差与相关系数（Covariance and Correlation）"
status: draft
tags: [math-physics, probability, covariance, correlation]
created: 2026-12-15
updated: 2026-12-15
sources:
  - "test2 第 3 讲，课堂记录 05:25–48:20 与截图 001–047"
  - "第八次作业，习题四 B25、B26、B29"
---

# §4.3 协方差与相关系数（Covariance and Correlation）

把 $X,Y$ 各自减去均值。两个偏差经常同号，乘积的平均就偏正。经常一正一负，平均就偏负。这个平均叫**协方差**（covariance）。

$$
\operatorname{Cov}(X,Y)=E[(X-EX)(Y-EY)]=E(XY)-E(X)E(Y).
$$

协方差随单位改变。除以两个标准差，得到无量纲的**相关系数**（correlation coefficient）。以下假设方差有限，算相关系数时还要都大于零。

$$
\rho_{XY}=\frac{\operatorname{Cov}(X,Y)}{\sigma_X\sigma_Y},\qquad -1\le\rho_{XY}\le1.
$$

$|\rho|=1$ 当且仅当 $Y=a+bX$ 以概率 1 成立，$b\ne0$，正负看斜率。$\rho=0$ 称**不相关**（uncorrelated），只排除了线性相关。

![正斜率、负斜率和抛物线上的点，最后一组左右对称且相关系数为零](../assets/correlation-shapes.webp)

图中每个点等可能。右图 $Y=X^2$，左右对称使 $E(X)=E(X^3)=0$，所以协方差为 0，尽管给定 $X$ 就知道 $Y$。

## 展开线性组合

协方差关于两个位置各自线性，对称，常数项可去掉，$\operatorname{Cov}(X,X)=D(X)$。记 $c=\operatorname{Cov}(X,Y)=\rho\sigma_X\sigma_Y$，则

$$
\begin{aligned}
D(aX+bY)&=a^2D(X)+b^2D(Y)+2ab\,c,\\
\operatorname{Cov}(aX+bY,uX+vY)
&=auD(X)+bvD(Y)+(av+bu)c.
\end{aligned}
$$

**例。**$D(X)=1,D(Y)=4,\rho=1/3$。先换成 $c=2/3$，再算 $D(2X-Y)=4+4-4(2/3)=16/3$。差的交叉项带负号。

用直线 $a+bX$ 预测 $Y$ 时，平均平方误差最小的斜率为 $b=c/D(X)$，截距 $a=E(Y)-bE(X)$。代回得到最小误差 $D(Y)(1-\rho^2)$。它非负，恰好也说明 $|\rho|\le1$。

### 作业｜习题四 B26：同一次互斥，不同次独立 { #b26 }

**题目。**独立掷公平骰子 $n$ 次，$X,Y$ 分别为 1 点和 6 点出现次数。求相关系数。

**解。**第 $i$ 掷的两个指示变量记为 $I_i,J_i$。两次不同的投掷协方差为 0。同一次不能同时出现两种点数，故 $E(I_iJ_i)=0$，协方差为 $-1/36$。

$$
\operatorname{Cov}(X,Y)=\sum_{i,j}\operatorname{Cov}(I_i,J_j)=-n/36.
$$

两个边际都是 $B(n,1/6)$，方差均为 $5n/36$，所以 $\rho=-1/5$。

## 怎样判断独立

独立推出 $E(XY)=E(X)E(Y)$，进而不相关。反过来一般不成立。只有已知**联合正态**等额外条件时，才能从零相关推出独立。

例如 $X,Y$ 独立同分布，$U=X-Y,V=X+Y$，则 $\operatorname{Cov}(U,V)=D(X)-D(Y)=0$。若原变量正态，$U,V$ 联合正态，因而独立。若原变量都是公平的 0–1 变量，$U=1$ 时必有 $V=1$，而平时 $P(V=1)=1/2$，故不独立。

### 作业｜习题四 B29：各自正态仍可能依赖 { #b29 }

**题目。**$X\sim N(0,1)$，独立的符号 $Y$ 以概率 $p$ 取 1，否则取 $-1$。求 $\xi=XY$ 的分布、与 $X$ 的相关系数及独立性。

**解。**$X,-X$ 同分布，故 $P(\xi\le t)=p\Phi(t)+(1-p)\Phi(t)=\Phi(t)$。两者均值为 0，方差为 1，所以

$$
\rho_{X,\xi}=E(X^2Y)=E(X^2)E(Y)=2p-1.
$$

即使 $p=1/2$，仍有 $|\xi|=|X|$。令 $q=P(|X|\le1)$，两者绝对值同时不超过 1 的概率是 $q$，而 $0<q<1$，故 $q\ne q^2$。任何 $p$ 下两者都不独立。

### 作业｜习题四 B25：平方后反而独立 { #b25 }

**题目。**在 $|x|,|y|<1$ 上联合密度为 $(1+xy)/4$，其余为零。分别判断 $(X,Y)$ 和 $(X^2,Y^2)$ 的相关性、独立性。

**解。**对 $y$ 积分，奇函数项消失，$f_X=1/2$。同理两边际均为 $U(-1,1)$，均值 0，方差 $1/3$。因此

$$
E(XY)=\frac14\int_{-1}^1\int_{-1}^1(xy+x^2y^2)\,dy\,dx
=\frac14\left(\frac23\right)^2=\frac19.
$$

所以 $\rho_{XY}=1/3$，正相关且不独立。平方后取 $0<u,v<1$，积分区域关于两轴对称，密度里的 $xy$ 积掉了。

$$
P(X^2\le u,Y^2\le v)=\sqrt u\sqrt v
=P(X^2\le u)P(Y^2\le v).
$$

其余阈值至少有一个事件必然或不可能，分解仍成立。因此两平方独立，相关系数为 0。
