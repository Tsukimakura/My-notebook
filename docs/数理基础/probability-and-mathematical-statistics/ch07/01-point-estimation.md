---
title: "§7.1 矩估计与极大似然估计（Point Estimation）"
status: draft
tags: [math-physics, probability, statistics, estimation, mle]
created: 2026-12-15
updated: 2026-12-15
sources:
  - "test2 第 6 讲，课堂记录 17:17–123:35 与截图 009–117"
  - "第十一次作业，习题七 A3、A7、B2、B3"
---

# §7.1 矩估计与极大似然估计（Point Estimation）

已知硬币正面概率 $p$，能算 10 次中恰有 7 次正面的概率。现在反过来，观察到 7 次正面，要据此推测 $p$。给出一个数来估计未知参数，叫**点估计**（point estimation）。

$\hat p=\sum X_i/n$ 是估计量（estimator），写的是用样本计算的公式。代入这次数据得到 $\hat p=0.7$，这是估计值（estimate）。题目问前者，最后用大写 $X_i$，问后者还要代入数值。

## 用同一份数据比较两种方法

从 $U[0,\theta]$ 独立抽到 $1,2,6$，上界 $\theta>0$ 未知。记 $X_{(1)}=\min X_i$，$X_{(n)}=\max X_i$。

**矩估计（method of moments，MOM）**让样本的平均值、平方平均等于对应的理论值。这里 $E(X)=\theta/2$，令 $\bar X=\theta/2$，得到 $\hat\theta_M=2\bar X$，代入得 6。

**极大似然估计（maximum likelihood estimation，MLE）**固定已观察的数据，找使这组数据的联合概率或联合密度最大的参数。若 $\theta<6$，根本不可能抽到 6。若 $\theta\ge6$，三项密度相乘是 $\theta^{-3}$，上界越大值越小。因此 $\hat\theta_L=X_{(n)}$，代入也是 6。

两种方法这次碰巧相同。若改为 $1,2,9$，矩估计给 8，甚至小于观测最大值，MLE 给 9。

![伯努利似然在内部达到峰值，均匀分布的似然在可行区间左端达到峰值](../assets/likelihood-peaks.webp)

## 矩估计怎样选方程

1. 有几个未知量，就找几个能区分它们的总体矩。常从 $E(X),E(X^2)$ 开始，若均值恒为零就换二阶矩。
2. 用 $A_k=\sum X_i^k/n$ 替代 $E(X^k)$，用 $B_2=\sum(X_i-\bar X)^2/n$ 替代方差。
3. 解出参数，检查范围。若有多个根，按参数条件筛选。

例如总体 $N(\mu,\sigma^2)$ 两个参数都未知，$E(X)=\mu,E(X^2)=\mu^2+\sigma^2$，故 $\hat\mu=\bar X,\hat\sigma^2=A_2-\bar X^2=B_2$。这里分母为 $n$。若均值已知，可用 $\sum(X_i-\mu)^2/n$ 估计方差。

## 似然函数怎样取最大值

简单随机样本的似然函数（likelihood）$L(\theta)=\prod_i f(x_i;\theta)$，离散型将 $f$ 换成概率质量函数。连续型用密度比较，单点概率本身为零。

- **先写范围。** 哪些参数能让全部观测出现？只有与参数无关的正因子可以略去。
- **再找最大值。** 在 $L>0$ 处可取对数 $\ell=\ln L=\sum_i\ln f(x_i;\theta)$。内部解要验导数变号或凹性。若单调，查可行端点。整数参数比较相邻似然。
- **最后写估计量。** 若所求为 $g(\theta)$，由 MLE 的不变性（invariance），直接代入 $g(\hat\theta_L)$。

**例。**观察到 10 次投掷中 7 次正面，$L(p)\propto p^7(1-p)^3$。对 $0<p<1$，$\ell'(p)=7/p-3/(1-p)$，在 $p=0.7$ 处由正转负，两端似然都是 0，所以取 0.7。若题目限定 $p$ 只能取几个给定值，则逐个代回似然，选最大的。

### 同一个指数分布，两种参数 { #rate }

若密度为 $\lambda e^{-\lambda x}$，$x>0$，则 $\ell=n\ln\lambda-\lambda\sum x_i$，$\ell'=n/\lambda-\sum x_i$，$\ell''=-n/\lambda^2<0$。所以速率估计为 $1/\bar X$。若题目写成 $\theta^{-1}e^{-x/\theta}$，均值 $\theta=1/\lambda$ 的估计就是 $\bar X$。

### 两个未知参数的常见模型

| 总体 | 矩估计 | 极大似然估计 |
| --- | --- | --- |
| $N(\mu,\sigma^2)$ | $\bar X,B_2$ | $\bar X,B_2$ |
| $U[a,b]$ | $\bar X\mp\sqrt{3B_2}$ 分别估计 $a,b$ | $X_{(1)},X_{(n)}$ |
| $X=\mu+W$，$W$ 为均值 $\theta$ 的指数变量 | $\hat\mu=\bar X-\sqrt{B_2},\ \hat\theta=\sqrt{B_2}$ | $\hat\mu=X_{(1)},\ \hat\theta=\bar X-X_{(1)}$ |

表中假设样本不全相同，端点按题设可取。正态对数似然里有 $\sum(x_i-\mu)^2=\sum(x_i-\bar x)^2+n(\bar x-\mu)^2$，先选 $\mu=\bar x$ 使它最小，再对方差求导。平移指数的似然在 $\mu\le x_{(1)}$ 上随 $\mu$ 递增，先取下界参数 $\mu=x_{(1)}$，再对剩余等待时间取平均。

### 作业｜习题七 A3：三种密度，两种估计 { #a3 }

**题目。**每组样本量 10，分别求 $\theta$ 的矩估计量、极大似然估计量及估计值。下面给出各组计算所需的样本汇总量。

**（1）幂密度。** $f(x)=\theta x^{\theta-1}/2^\theta$，$0<x<2,\theta>0$。$\bar x=0.503$，$\sum\ln(2/x_i)\approx17.3237$。

积分得 $E(X)=2\theta/(1+\theta)$。对数似然为 $n\ln\theta-n\theta\ln2+(\theta-1)\sum\ln x_i$，一阶导数为 $n/\theta-\sum\ln(2/x_i)$，二阶导数为负。因此

$$
\hat\theta_M=\frac{\bar X}{2-\bar X}\approx0.3360,\qquad
\hat\theta_L=\frac n{\sum\ln(2/X_i)}\approx0.5772.
$$

**（2）对称密度。** $f(x)=e^{-|x|/\theta}/(2\theta)$，$x\in\mathbb R,\theta>0$。$\sum x_i^2=4.6956,\sum|x_i|=4.68$。

均值恒为 0，改用 $E(X^2)=\int_0^\infty x^2e^{-x/\theta}\,dx/\theta=2\theta^2$。对数似然 $-n\ln(2\theta)-\sum|x_i|/\theta$ 的导数在 $\sum|x_i|/n$ 处由正转负。故

$$
\hat\theta_M=\sqrt{\frac{\sum X_i^2}{2n}}\approx0.4845,\qquad
\hat\theta_L=\frac{\sum|X_i|}n=0.4680.
$$

**（3）未知下界。** $f(x)=1/(2-\theta)$，$\theta\le x<2,\theta<2$。$\bar x=1.093,x_{(1)}=0.35$。

$E(X)=(\theta+2)/2$，故 $\hat\theta_M=2\bar X-2$，代入为 0.186。似然 $(2-\theta)^{-n}$ 在 $\theta\le x_{(1)}$ 内递增，故 $\hat\theta_L=X_{(1)}$，代入为 0.35。

### 作业｜习题七 A7：参数、二阶矩和尾概率 { #a7 }

**题目。**$f(x;\theta)=xe^{-x^2/(2\theta)}/\theta$，$x>0,\theta>0$。求 $\theta,E(X^2),P(X>1)$ 的极大似然估计量。

**解。**$\ell=\sum\ln x_i-n\ln\theta-\sum x_i^2/(2\theta)$。导数为 $(\sum x_i^2-2n\theta)/(2\theta^2)$，在根处由正变负，故 $\hat\theta=\sum X_i^2/(2n)$。又 $P(X^2>t)=e^{-t/(2\theta)}$（$t\ge0$），故 $E(X^2)=2\theta$，$P(X>1)=e^{-1/(2\theta)}$。代入得

$$
\widehat{E(X^2)}=\frac1n\sum X_i^2,\qquad
\widehat{P(X>1)}=\exp\left(-\frac n{\sum X_i^2}\right).
$$

### 作业｜习题七 B3：离散取值的频数 { #b3 }

**题目。**$a_1,a_2,a_3$ 互异，概率依次为 $\theta,(1-\theta)/2,(1-\theta)/2$，$0\le\theta\le1$，样本频数为 $n_1,n_2,n_3$。求两种估计量。

**解。**令 $a_1\theta+(a_2+a_3)(1-\theta)/2=\bar X$，其中 $\bar X=\sum_j n_j a_j/n$，得

$$
\hat\theta_M=\frac{2\bar X-a_2-a_3}{2a_1-a_2-a_3}.
$$

若分母为零，用 $E[(X-a_1)^2]=(1-\theta)(a_2-a_1)^2$ 匹配样本平均平方偏差，得 $n_1/n$。似然与 $\theta^{n_1}(1-\theta)^{n-n_1}$ 成正比，对数导数为 $(n_1-n\theta)/[\theta(1-\theta)]$。内部解由增转减，全有或全无时取端点，均得 $\hat\theta_L=n_1/n$。

### 作业｜习题七 B2：标记重捕，参数是整数 { #b2 }

**题目。**湖中有 $N$ 条鱼，标记 $r$ 条放回，混匀后再捕 $S$ 条，其中 $t$ 条带标记。求 $N$ 的 MLE。

**解。**两次共见过 $m=r+S-t$ 条不同的鱼，所以整数 $N\ge m$。第二次是无放回抽样，利用超几何分布得

$$
L(N)=\frac{\binom rt\binom{N-r}{S-t}}{\binom NS},\qquad
\frac{L(N+1)}{L(N)}-1=\frac{rS-t(N+1)}{(N+1-m)(N+1)}.
$$

$t>0$ 时，$N+1\le rS/t$ 则似然不降，之后递减。可取 $\hat N=\lfloor rS/t\rfloor$。若 $rS/t$ 是大于 $m$ 的整数，前一个整数也并列最大。$t=0$ 且 $r,S>0$ 时似然一直增加，无有限最大值。
