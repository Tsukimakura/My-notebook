---
title: "第二次小测：重点题目与标准解答"
status: draft
tags: [math-physics, probability, statistics, review, quiz, exercises]
created: 2026-12-15
updated: 2026-12-17
sources:
  - "test2 第 1–6 讲课堂例题、第六至十一次作业"
  - "下列题目按所注习题或课堂模型改编，变式另列"
---

# 第二次小测：重点题目与标准解答

[**第二次小测开卷资料 · PDF**](assets/open-book/probability-quiz-2.pdf)　A4 双栏，14 页，双面打印 7 张。

[复习提纲与作业索引](quiz-2-review.md) · [数学工具速查](mathematical-toolkit.md) · [常用分布的均值与方差](../ch04/02-variance.md#moments) · [分位数表的读法](../ch06/02-sampling-distributions.md#quantile)

时间紧时先做 **1、3、5、7、9、11**。每题先写第一行算式，再展开核对。

| 题号 | 题目中的线索 | 第一步 |
| --- | --- | --- |
| [1](#q1)、[2](#q2) | 求函数平均值、次数的相关系数 | 写出积分区域或单次指示变量 |
| [3](#q3) | 联合正态、比较大小 | 移项得到一个正态变量 |
| [4](#q4)、[5](#q5) | 下界、概率极限 | 判断要控制偏差还是求极限 |
| [6](#q6) | 总人数、反求容量 | 先求一个人的均值、方差 |
| [7](#q7)、[8](#q8) | 平方和、均值差 | 标准化，核对独立性和自由度 |
| [9](#q9)、[10](#q10) | 未知参数在指数或范围内 | 先写矩方程与似然的非零范围 |
| [11](#q11)、[12](#q12) | 比较估计量、证明相合 | 算偏差与方差，或认出样本平均 |

## 1．从联合密度求三个期望 { #q1 }

**题目（[四 B6](../ch04/01-expectation.md#b6) 变式）。**$f(x,y)=2$，$0<y<x<1$，其余为零。求 $E(X),E(Y),E(XY)$ 与 $\operatorname{Cov}(X,Y)$。

??? success "标准解答"

    固定 $x$，$y$ 从 0 到 $x$。对同一个三角形，换被平均的函数即可。

    $$
    \begin{aligned}
    E(X)&=\int_0^1\int_0^x2x\,dy\,dx=\frac23,\\
    E(Y)&=\int_0^1\int_0^x2y\,dy\,dx=\frac13,\\
    E(XY)&=\int_0^1\int_0^x2xy\,dy\,dx=\frac14.
    \end{aligned}
    $$

    于是 $\operatorname{Cov}(X,Y)=1/4-(2/3)(1/3)=1/36$，两者不独立。也能从 $Y<X$ 看出 $X$ 大时 $Y$ 可取的范围更宽。

    **变式。**求 $E(X-Y)$ 直接相减得 $1/3$，无需先求差的密度。

    [怎样换积分顺序](mathematical-toolkit.md#region)

## 2．两类计数的相关系数 { #q2 }

**题目（[四 B26](../ch04/03-covariance.md#b26)）。**掷公平骰子 $n$ 次，各次独立。设出现 1 点与 6 点的次数分别为 $X,Y$。求相关系数。

??? success "标准解答"

    用 $I_i,J_i$ 表示第 $i$ 次出现 1、6 点的指示变量。不同次独立，同一次互斥，所以

    $$
    \operatorname{Cov}(X,Y)
    =\sum_{i=1}^n[E(I_iJ_i)-E(I_i)E(J_i)]
    =n(0-1/36).
    $$

    两个计数都服从 $B(n,1/6)$，方差均为 $5n/36$。于是 $\rho=-1/5$。

    **变式。**若改成 1 点和奇数，1 点本来就是奇数，单次交集概率变成 $1/6$，单次协方差变为 $1/6-(1/6)(1/2)=1/12$。

## 3．联合正态的线性组合 { #q3 }

**题目（第四章课堂例 46 改编）。**$(X,Y)$ 联合正态，边际是 $N(1,1),N(2,4)$，$\rho=1/3$。求 $E(XY),D(2X-Y),P(3Y>4+2X)$。

??? success "标准解答"

    先把相关系数还原成协方差 $c=(1/3)\cdot1\cdot2=2/3$。所以

    $$
    E(XY)=c+1\cdot2=\frac83,\qquad
    D(2X-Y)=4+4-4c=\frac{16}3.
    $$

    令 $W=3Y-2X$。联合正态保证 $W$ 正态，$E(W)=6-2=4$，$D(W)=36+4-12c=32$。阈值正好是均值，由对称性 $P(W>4)=1/2$。

    **变式。**若阈值改为 6，则概率为 $1-\Phi(2/\sqrt{32})$。若只知两个边际正态，前两问仍能算，不能直接断言 $W$ 正态。

## 4．同一个频率，求下界与求近似值 { #q4 }

**题目（第五章课堂例题）。**独立试验 7500 次，成功概率 0.75。设成功频率为 $\hat p$。分别用切比雪夫不等式与 CLT 计算 $P(|\hat p-0.75|<0.01)$ 的下界和近似值。

??? success "标准解答"

    $E(\hat p)=0.75$，$D(\hat p)=0.75(0.25)/7500=0.000025$，标准差为 0.005。

    切比雪夫给出 $P(|\hat p-0.75|<0.01)\ge1-0.000025/0.01^2=0.75$。

    按课件直接正态近似，误差 0.01 相当于两个标准差，故所求概率约为 $2\Phi(2)-1=0.9545$。

    **变式。**要求下界至少 0.90，解 $1-0.1875/[n(0.01)^2]\ge0.90$ 得 $n\ge18750$。近似概率不能写成保证下界。

## 5．看到比值，先化成几个平均 { #q5 }

**题目（[五 B6](../ch05/01-law-of-large-numbers.md#b6) 变式）。**$X_i$ 相互独立且均服从 $U(-1,1)$。求 $\sum_{i=1}^n |X_i|/\sum_{i=1}^n X_i^2$ 的概率极限，并给出 $n$ 较大时 $\frac1n\sum X_i^2$ 的近似分布。

??? success "标准解答"

    均匀密度为 $1/2$，利用对称性，$E|X|=\int_0^1x\,dx=1/2$，$E(X^2)=1/3$，$E(X^4)=1/5$。

    分子分母同除以 $n$。由大数定律，两个平均分别依概率收敛到 $1/2,1/3$。分母极限非零，故比值依概率收敛到 $3/2$。

    第二问把 $X_i^2$ 当成一次观测，方差为 $1/5-1/9=4/45$。由 CLT，平方平均近似服从 $N(1/3,4/(45n))$。

    **变式。**若把分子换成 $\sum X_i$，极限变成 0，因为 $E(X)=0$。

    [绝对值与对称积分](mathematical-toolkit.md#integral)

## 6．从出席人数反推座位数 { #q6 }

**题目（[五 B10](../ch05/02-central-limit-theorem.md#b10) 变式）。**800 封请柬，每封独立带来 0、1、2 人，概率为 0.2、0.3、0.5。希望到场人数不超过座位数的概率约为 95% 或更高。按不校正的正态近似，安排多少座位？给定 $z_{0.05}=1.645$。

??? success "标准解答"

    令 $X_i$ 为一封带来的人数。$E(X_i)=1.3,D(X_i)=2.3-1.3^2=0.61$。总人数近似服从 $N(1040,488)$。

    $$
    \Phi\left(\frac{a-1040}{\sqrt{488}}\right)\ge0.95
    \ \Longrightarrow\ a\ge1040+1.645\sqrt{488}\approx1076.34.
    $$

    按此近似向上取整得 **1077 个座位**。这里只控制右尾，不能把 5% 再平分。

## 7．同一份样本里的卡方、t 和 F { #q7 }

**题目（[六 B2](../ch06/03-normal-samples.md#b2) 节选）。**从 $N(\mu,\sigma^2)$ 独立抽 9 个。分别求下列各量的分布。

$$
A=\frac{\sum(X_i-\mu)^2}{\sigma^2},\quad
B=\frac{\sum(X_i-\bar X)^2}{\sigma^2},\quad
C=\frac{3(\bar X-\mu)}S,\quad C^2.
$$

??? success "标准解答"

    $A$ 是 9 个独立标准正态的平方和，所以 $A\sim\chi^2(9)$。$B=8S^2/\sigma^2\sim\chi^2(8)$，减了样本均值，少一个自由度。

    正态样本的 $\bar X$ 和 $S^2$ 独立，故 $Z=3(\bar X-\mu)/\sigma\sim N(0,1)$ 与 $B$ 独立。

    $$
    C=\frac Z{\sqrt{B/8}}\sim t(8),\qquad
    C^2=\frac{Z^2/1}{B/8}\sim F(1,8).
    $$

    **变式。**将 $C$ 分母的 $S$ 换为 $\sigma$ 后，$C^2$ 服从 $\chi^2(1)$。

    [两种平方和怎样换算](mathematical-toolkit.md#sum)

## 8．两组样本，标准误怎么算 { #q8 }

**题目（[六 B10](../ch06/03-normal-samples.md#b10) 变式）。**从同一正态总体独立抽两组，每组 6 个。求正数 $c$ 使 $c(\bar X-\bar Y)/\sqrt{S_1^2+S_2^2}$ 服从 $t$ 分布，并写自由度。

??? success "标准解答"

    均值差服从 $N(0,\sigma^2/3)$，故 $Z=\sqrt3(\bar X-\bar Y)/\sigma$ 为标准正态。

    两组各贡献 5 个自由度，故 $U=5(S_1^2+S_2^2)/\sigma^2\sim\chi^2(10)$。样本间独立，各组均值与方差独立，故 $Z,U$ 独立。于是

    $$
    \frac Z{\sqrt{U/10}}
    =\frac{\sqrt6(\bar X-\bar Y)}{\sqrt{S_1^2+S_2^2}}\sim t(10).
    $$

    所以 $c=\sqrt6$。若改问方差比，则 $S_1^2/S_2^2\sim F(5,5)$。

## 9．求矩估计和极大似然估计 { #q9 }

**题目（[七 A3](../ch07/01-point-estimation.md#a3) 变式）。**$f(x;\theta)=\theta x^{\theta-1}$，$0<x<1,\theta>0$。求两种估计量，并据此求 $P(X<1/2)$ 的 MLE。

??? success "标准解答"

    矩估计从 $E(X)=\int_0^1\theta x^\theta\,dx=\theta/(\theta+1)$ 出发，令它等于 $\bar X$，解得 $\hat\theta_M=\bar X/(1-\bar X)$。

    样本全在 $(0,1)$ 内时，$L(\theta)=\theta^n\prod x_i^{\theta-1}$。因此

    $$
    \ell'(\theta)=\frac n\theta+\sum\ln x_i,\qquad
    \ell''(\theta)=-\frac n{\theta^2}<0.
    $$

    得 $\hat\theta_L=-n/\sum\ln X_i$，因 $\ln X_i<0$，结果为正。又 $F(x)=x^\theta$，故由不变性，所求估计量为 $(1/2)^{\hat\theta_L}$。

    [取对数后怎样逐项求导](mathematical-toolkit.md#opt)

## 10．参数在下界，似然没有驻点 { #q10 }

**题目（[七 A3 第三问](../ch07/01-point-estimation.md#a3)）。**总体均匀分布在 $[\theta,2)$，样本均值为 1.093，最小值 0.35。求 $\theta$ 的矩估计值和极大似然估计值。

??? success "标准解答"

    $E(X)=(\theta+2)/2$，故 $\hat\theta_M=2\bar X-2$，代入得 0.186。

    所有观测都应满足 $\theta\le x_i<2$，故 $\theta\le x_{(1)}$。可行区间内 $L(\theta)=(2-\theta)^{-n}$ 递增，之外为零。故 $\hat\theta_L=X_{(1)}$，代入得 0.35。

    **变式。**若换成 $[0,\theta]$，条件变为 $\theta\ge x_{(n)}$，似然递减，取最大观测值。

## 11．无偏与均方误差最小是不是同一件事 { #q11 }

**题目（[七 B6](../ch07/02-evaluating-estimators.md#b6) 改编）。**独立样本来自均值为 $\theta$ 的指数总体，$T=c\sum X_i$。分别求使 $T$ 无偏、使 MSE 最小的 $c$。最小 MSE 对应的估计量相合吗？

??? success "标准解答"

    $ET=nc\theta$，$D(T)=nc^2\theta^2$。无偏要求 $nc=1$，所以 $c=1/n$。

    $$
    \operatorname{MSE}(T)=\theta^2[nc^2+(nc-1)^2].
    $$

    对 $c$ 求导得 $2n\theta^2[(n+1)c-1]$。二次项系数为正，故 $c=1/(n+1)$ 时最小。代入得 $\theta^2/(n+1)$。

    对任意 $\varepsilon>0$，$P(|T-\theta|\ge\varepsilon)\le\theta^2/[(n+1)\varepsilon^2]\to0$。所以这个估计量虽有偏，仍相合。

    [二次函数如何取最小值](mathematical-toolkit.md#opt)

## 12．怎样证明极大似然估计量相合 { #q12 }

**题目（[七 B7](../ch07/02-evaluating-estimators.md#b7) 变式）。**沿用第 9 题的分布，证明 $\hat\theta_L=-n/\sum\ln X_i$ 是 $\theta$ 的相合估计量。

??? success "标准解答"

    令 $Y_i=-\ln X_i$，则 $\hat\theta_L=1/\bar Y$。对 $y\ge0$，

    $$
    P(Y_i>y)=P(X_i<e^{-y})=e^{-\theta y}.
    $$

    所以 $Y_i$ 相互独立且均服从速率为 $\theta$ 的指数分布，$E(Y_i)=1/\theta$。大数定律给出 $\bar Y\xrightarrow{P}1/\theta$。极限为正，倒数函数在此连续，故 $\hat\theta_L\xrightarrow{P}\theta$。

    **变式。**若上界从 1 改为已知常量 $a>0$，密度相应改为 $\theta x^{\theta-1}/a^\theta$，取 $Y_i=\ln(a/X_i)$ 即可。

    [负对数不等式与极限](mathematical-toolkit.md#limit)
