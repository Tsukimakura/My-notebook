---
title: "§5.1 依概率收敛与大数定律（Law of Large Numbers）"
status: draft
tags: [math-physics, probability, convergence, inequalities]
created: 2026-12-15
updated: 2026-12-15
sources:
  - "test2 第 3 讲截图 101–120，第 4 讲课堂记录 04:31–69:52 及截图 001–054"
  - "第八、九次作业，习题五 B2、B4、B5、B6"
---

# §5.1 依概率收敛与大数定律（Law of Large Numbers）

抛公平硬币，正面频率会在 $1/2$ 附近波动。次数越多，偏差超过 0.01 的概率越小。这里固定的是**容许误差**，趋向零的是**超出误差的概率**。

## 依概率收敛（Convergence in Probability）

对每个固定的 $\varepsilon>0$，若 $P(|T_n-c|\ge\varepsilon)\to0$，记为 $T_n\xrightarrow{P}c$。它不要求每次增加一个样本，结果都比上一次更接近 $c$。

若 $X_n\xrightarrow{P}a,Y_n\xrightarrow{P}b$，且 $g$ 在 $(a,b)$ 连续，则 $g(X_n,Y_n)\xrightarrow{P}g(a,b)$。加、减、乘可以直接代入极限，做除法要先检查分母极限不为 0。这里不要求两列独立。

### 作业｜习题五 B4：最大值为什么逼近上界 { #b4 }

**题目。**$X_i$ 相互独立且均服从 $U(0,a)$，证明 $M_n=\max_{i\le n}X_i\xrightarrow{P}a$。

**解。**最大值不会超过 $a$。它离 $a$ 还差至少 $\varepsilon$，说明每个点都落在左边。对 $0<\varepsilon<a$，

$$
P(|M_n-a|\ge\varepsilon)=P(M_n\le a-\varepsilon)
=(1-\varepsilon/a)^n\longrightarrow0.
$$

$\varepsilon\ge a$ 时概率为零。这种题能写出分布，直接按定义证明最短。

## 只有均值和方差，怎样保证概率

对非负变量 $W$ 和 $c>0$，**马尔可夫不等式**（Markov inequality）给出 $P(W\ge c)\le E(W)/c$。因为在这个事件上，$W$ 至少贡献 $c$。把 $W$ 换成 $|X|^k$，就有 $P(|X|\ge r)\le E|X|^k/r^k$（$k,r>0$，矩存在）。

令 $W=(X-\mu)^2,c=\varepsilon^2$，得到**切比雪夫不等式**（Chebyshev inequality）

$$
P(|X-\mu|\ge\varepsilon)\le\frac{D(X)}{\varepsilon^2},\qquad
P(|X-\mu|<\varepsilon)\ge1-\frac{D(X)}{\varepsilon^2}.
$$

例如偏离均值不到两个标准差的概率至少为 $3/4$（$\sigma>0$）。下界为负时只能保证 0。若偏差中心不是均值，用 $E[(X-c)^2]=D(X)+(EX-c)^2$ 作分子。

### 作业｜习题五 B2：比例误差的下界 { #b2 }

**题目。**每户隔代发病概率为 0.1，独立调查 500 户。求样本比例 $\hat p$ 与 0.1 相差不到 0.05 的概率下界。

**解。**将每户记为 0 或 1。总数服从 $B(500,0.1)$，比例是总数除以 500，故 $E\hat p=0.1$，$D(\hat p)=0.1(0.9)/500$。于是

$$
P(|\hat p-0.1|<0.05)\ge1-\frac{0.1(0.9)}{500(0.05)^2}=0.928.
$$

反过来，若要下界达到 $1-\alpha$，令 $p(1-p)/(n\varepsilon^2)\le\alpha$，求得 $n\ge p(1-p)/(\alpha\varepsilon^2)$，向上取整。这是充分条件，可能偏保守。

### 作业｜习题五 B5：权重不等时怎样证收敛 { #b5 }

**题目。**$X_i$ 独立同分布，均值 $\mu$，方差 $\sigma^2$。证明 $T_n=\frac{2}{n(n+1)}\sum_{i=1}^n iX_i$ 依概率收敛到 $\mu$。

**解。**权重和为 1，所以 $E(T_n)=\mu$。独立使方差按权重平方相加。

$$
D(T_n)=\frac{4\sigma^2\sum_{i=1}^n i^2}{n^2(n+1)^2}
=\frac{2\sigma^2(2n+1)}{3n(n+1)}\to0.
$$

对任意 $\varepsilon>0$，$P(|T_n-\mu|\ge\varepsilon)\le D(T_n)/\varepsilon^2\to0$，即得结论。

## 大数定律（Weak Law of Large Numbers）

记 $\bar X_n=\sum_{i=1}^n X_i/n$。大数定律说明在一定条件下 $\bar X_n-E(\bar X_n)\xrightarrow{P}0$。先检查题目给了哪些条件。

| 形式 | 条件 | 结论 |
| --- | --- | --- |
| 伯努利（Bernoulli） | 独立重复试验，成功率恒为 $p$ | 成功频率依概率收敛到 $p$ |
| 辛钦（Khinchin） | 独立同分布，有限期望 $\mu$ | $\bar X_n\xrightarrow{P}\mu$，无需有限方差 |
| 切比雪夫（Chebyshev）推论 | 独立，同均值 $\mu$、同有限方差，可不同分布 | $\bar X_n\xrightarrow{P}\mu$ |

第三行的原因是 $D(\bar X_n)=\sigma^2/n\to0$。更一般地，若独立且方差有共同上界 $C$，则 $D(\bar X_n)\le C/n$。即使不独立，只要 $D(\sum_i X_i)/n^2\to0$，也能用切比雪夫不等式证明平均值与其期望之差趋于零。

### 作业｜习题五 B6：平方和、比值与根号 { #b6 }

**题目。**$X_i$ 相互独立且均服从 $N(\mu,\sigma^2)$，$\sigma>0$。求下列四式的概率极限。

**解。**把 $g(X_i)$ 当成新的独立同分布变量。只要 $E|g(X_i)|$ 有限，平均值就趋向 $E[g(X_i)]$。令 $A_n=\frac1n\sum X_i^2$，$C_n=\frac1n\sum(X_i-\mu)^2$，各和均从 1 到 $n$。

$$
\begin{aligned}
A_n&\xrightarrow{P}\mu^2+\sigma^2, & C_n&\xrightarrow{P}\sigma^2,\\
\frac{\sum X_i}{\sum X_i^2}
&=\frac{\bar X_n}{A_n}\xrightarrow{P}\frac{\mu}{\mu^2+\sigma^2},\\
\frac{\sum X_i}{\sqrt{n\sum(X_i-\mu)^2}}
&=\frac{\bar X_n}{\sqrt{C_n}}\xrightarrow{P}\frac{\mu}{\sigma}.
\end{aligned}
$$

最后两题先把分子、分母同除以 $n$。根号里要除以 $n^2$，两个分母极限都为正。
