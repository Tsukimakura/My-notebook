---
title: "第二次小测复习：方法选择与作业索引"
status: draft
tags: [math-physics, probability, statistics, review, quiz]
created: 2026-12-15
updated: 2026-12-17
sources:
  - "test2 第 6 讲课堂记录 148:38–149:27，考试范围及形式"
  - "test2 六次课的课堂记录及截图，第六至十一次作业（42 题）"
---

# 第二次小测复习：方法选择与作业索引

[**第二次小测开卷资料 · PDF**](assets/open-book/probability-quiz-2.pdf)　A4 双栏，14 页，双面打印 7 张。按题型查第 1 页，按分布查第 2 页，常用分位数见第 14 页。

| 页码 | 内容 |
| --- | --- |
| 1–3 | 题型索引、数学工具、常用分布与第一次小测基础 |
| 4–6 | 和与极值、期望与方差、协方差与联合正态 |
| 7–8 | 概率界、大数定律、中心极限定理与样本量 |
| 9–11 | 样本矩、抽样分布、单样本与双样本题 |
| 12–13 | 矩估计、极大似然估计与估计量评价 |
| 14 | 标准正态、t、卡方与 F 数值表 |

**小测范围到 §7.2，重点是第四至六章和 §7.1–7.2。** 开卷，可用纸质资料，不能用电子设备，无需计算器。解答写出关键依据和计算过程。

[重点题目与标准解答](quiz-2-key-problems.md) · [数学工具速查](mathematical-toolkit.md) · [42 道作业索引](#homework) · [第一次小测速查](quiz-1-review.md)

## 前三章忘了，先做这四问 { #start }

先在纸上列式。忘了怎么算，查[定积分](mathematical-toolkit.md#integral)和[二重积分](mathematical-toolkit.md#region)。会做就直接练下面的六道题。排列组合、抽签、错排可以等碰到相应题型再查。

1. $f_X(x)=2x$，$0<x<1$，其余为零。$P(X\le 1/2)$ 和 $E(X)$ 的积分分别怎么写？
2. $f(x,y)=2$，$0<y<x<1$，其余为零。固定 $x$ 时，$y$ 从哪积到哪？$X,Y$ 独立吗？
3. $X\sim N(10,4)$。求 $P(X>12)$。独立抽 4 个，改求 $P(\bar X>12)$，分母怎么变？
4. $X_1,\ldots,X_n$ 独立同分布于 $U(0,\theta)$。当 $0<t<\theta$ 时，$P(\max_i X_i\le t)$ 是多少？

??? success "核对列式，哪一问卡住就看对应的例题"

    1. **概率和期望**。求概率只积指定区间，$\int_0^{1/2}2x\,dx=1/4$。求期望要把每个取值乘上密度，$\int_0^1 x\cdot 2x\,dx=2/3$。见[密度与 CDF](quiz-1-key-problems.md#q6)、[函数期望](../ch04/01-expectation.md)。
    2. **积分限**。$0<y<x$，所以 $f_X(x)=\int_0^x2\,dy=2x$，正好是上一问的密度。$Y$ 的可取范围随 $x$ 改变，两者不独立。换个方向，固定 $y$ 时 $y<x<1$。见[三角形区域](quiz-1-key-problems.md#q11)。
    3. **标准化**。先减均值，再除以标准差。单个值用 $2$，得 $1-\Phi((12-10)/2)=1-\Phi(1)$。样本均值用 $2/\sqrt{4}=1$，得 $1-\Phi(2)$。样本均值更集中，超过 12 的概率更小。见[正态标准化](quiz-1-key-problems.md#q8)、[正态样本](../ch06/03-normal-samples.md)。
    4. **独立性**。最大值不超过 $t$，等价于每个值都不超过 $t$。每个值落在 $(0,t]$ 的概率是长度比 $t/\theta$，由独立性得 $(t/\theta)^n$。写似然时也用独立性把密度相乘，记得保留参数范围。见[§3.5 和与极值](../ch03/05-sums-and-extremes.md)、[最大值的概率极限](../ch05/01-law-of-large-numbers.md#b4)。

## 第二次小测先练哪六题

| 顺序 | 先做 | 不看答案能写出什么 |
| --- | --- | --- |
| 第四章 | [题 1](quiz-2-key-problems.md#q1)、[题 3](quiz-2-key-problems.md#q3) | 在自测第二问的三角形上积分求 $E(XY)$。算差的方差时保留协方差项 |
| 第五章 | [题 5](quiz-2-key-problems.md#q5) | 求极限时把比值改写成两个平均。求近似分布时，先算一次观测的均值和方差 |
| 第六章 | [题 7](quiz-2-key-problems.md#q7) | 看平方和减的是 $\mu$ 还是 $\bar X$，说明自由度为什么是 $n$ 或 $n-1$ |
| 第七章 | [题 9](quiz-2-key-problems.md#q9)、[题 11](quiz-2-key-problems.md#q11) | 同一模型分别写矩方程、似然函数。评价估计量时，分别算偏差和方差 |

做错的题合上解析重写一遍。再用[题 4](quiz-2-key-problems.md#q4)区分概率下界与正态近似，用[题 10](quiz-2-key-problems.md#q10)练参数出现在取值范围里的情形。

## 用一道题串起四章

一枚硬币正面概率为 $p$。独立掷 $n$ 次，记正面为 $X_i=1$，反面为 0，正面次数为 $K$。

| 问法 | 写法 | 用到的知识 |
| --- | --- | --- |
| 一次的平均和波动多大？ | $EX_i=p,D(X_i)=p(1-p)$ | 第四章，$X_i^2=X_i$ |
| 正面比例会靠近哪里？ | $\bar X=K/n\xrightarrow{P}p$ | 第五章，大数定律 |
| 正面比例大约偏多少？ | 标准差 $\sqrt{p(1-p)/n}$，样本大时可用正态近似 | 第五章，中心极限定理 |
| 这个比例有什么分布？ | $P(\bar X=k/n)=\binom nkp^k(1-p)^{n-k}$ | 第六章，抽样分布 |
| 没给 $p$，观测到 $k$ 次正面呢？ | 矩估计与 MLE 都给出 $\hat p=k/n$ | 第七章，点估计 |
| 这个估计可靠吗？ | 均值为 $p$，方差趋于 0，所以无偏且相合 | 第七章，评价估计量 |

样本量变为 4 倍，样本均值的标准差减半。单次投掷本身的波动没有变小。

## 题目要你算什么

### 平均值、方差、相关性

- 求 $E[g(X)]$，把 $g(x)$ 乘概率求和或乘密度积分。遇到次数，把每一次是否发生记成 0 或 1。见[题 1](quiz-2-key-problems.md#q1)、[题 2](quiz-2-key-problems.md#q2)。
- 求 $D(X)$ 先算 $E(X^2)-[E(X)]^2$。求协方差先算 $E(XY)-E(X)E(Y)$。给了 $\rho$ 则直接换成 $c=\rho\sigma_X\sigma_Y$。
- 求 $D(aX+bY)=a^2D(X)+b^2D(Y)+2ab\,c$。期望可直接拆，方差要查交叉项。联合正态还可由此写出整个分布，见[题 3](quiz-2-key-problems.md#q3)。

[常用分布的均值与方差](../ch04/02-variance.md#moments) · [相关系数为零却不独立的反例](../ch04/03-covariance.md#b29)

### 保证、极限、近似

| 英文线索 | 方法 | 第一句怎么写 |
| --- | --- | --- |
| lower bound / at least，明确求界 | 切比雪夫 | $P(\lvert X-\mu\rvert<d)\ge1-\sigma^2/d^2$ |
| converge in probability | 定义、切比雪夫或大数定律 | 极值写偏差事件，平均值先算一次的期望 |
| approximate probability | CLT | 总和用 $\sigma\sqrt n$，均值用 $\sigma/\sqrt n$ |
| minimum sample size | 把概率要求写成不等式 | 单侧留 $\alpha$，对称双侧各留 $\alpha/2$ |

“至少 80 次”只是在描述事件 $K\ge80$。只有明确求概率界，才需要优先考虑不等式。[题 4](quiz-2-key-problems.md#q4)比较下界与近似，[题 5](quiz-2-key-problems.md#q5)处理比值，[题 6](quiz-2-key-problems.md#q6)反推容量。

### 正态样本的精确分布

先找标准正态 $Z$ 和独立的卡方 $U$。若 $U\sim\chi^2(\nu)$，则 $Z/\sqrt{U/\nu}\sim t(\nu)$，平方得到 $F(1,\nu)$。

| 看哪里 | 两种写法的差别 |
| --- | --- |
| 单样本 $\bar X-\mu$ 的分母 | $\sigma/\sqrt n$ 给标准正态，$S/\sqrt n$ 给 $t(n-1)$ |
| 偏差平方和的中心 | 减 $\mu$ 有 $n$ 个自由度，减 $\bar X$ 有 $n-1$ 个，都要除 $\sigma^2$ |
| 两组样本 | 比方差用 $F$，共同未知方差下比均值用合并 $t$，自由度 $n_1+n_2-2$ |
| 上分位数 | $P(W>q_\alpha)=\alpha$。$F$ 取倒数要交换两个自由度 |

[题 7](quiz-2-key-problems.md#q7) · [题 8](quiz-2-key-problems.md#q8) · [四种右尾图](../ch06/02-sampling-distributions.md#quantile)

### 估参数、评估计量

1. **矩估计（MOM）** 用 $\bar X,A_2$ 对应 $E(X),E(X^2)$。若一阶矩不含参数，换二阶。匹配方差用 $B_2$，分母是 $n$。
2. **极大似然（MLE）** 写 $L=\prod f(x_i;\theta)$ 及非零范围。范围随参数变，先看端点。内部求导后说明确为最大值。求 $g(\theta)$ 的 MLE 可直接代入。见[题 9](quiz-2-key-problems.md#q9)、[题 10](quiz-2-key-problems.md#q10)。
3. **评价** 先求 $ET,D(T)$。无偏看 $ET=\theta$，都无偏才直接比方差。有偏时比 $D(T)+(ET-\theta)^2$。证相合可让这个式子趋零，或把估计量改写为样本平均的连续函数。见[题 11](quiz-2-key-problems.md#q11)、[题 12](quiz-2-key-problems.md#q12)。

## 英文题干与答题依据

| 题干 | 解答中可写 |
| --- | --- |
| Find the distribution of … | Since the samples are independent, the two sums of squares are independent. |
| Show that … converges in probability | By the law of large numbers, the sample mean converges in probability to $\mu$. |
| Find the maximum likelihood estimator | The likelihood is increasing on the feasible interval, so it attains its maximum at the right endpoint. |
| Is the estimator unbiased / consistent? | Since $E(T_n)=\theta$, the estimator is unbiased. / Since its MSE tends to zero, it is consistent. |

## 作业题型与共性 { #homework }

题号前的汉字表示教材章号。各题链接直达题目和推导。

| 题型 | 作业 | 共同做法 |
| --- | --- | --- |
| 和与极值 | 三 [A32](../ch03/05-sums-and-extremes.md#a32)、[A35](../ch03/05-sums-and-extremes.md#a35)、[A38](../ch03/05-sums-and-extremes.md#a38)、[B12](../ch03/05-sums-and-extremes.md#b12) | 求和时固定总量，求极值时写出“全部满足”的事件 |
| 卷积与可加性 | 三 [A36](../ch03/05-sums-and-extremes.md#a36)、[B8](../ch03/05-sums-and-extremes.md#b8)、[B10](../ch03/05-sums-and-extremes.md#b10) | 先把约束换成新变量的范围，再决定能否用独立性 |
| 函数期望 | 四 [A3](../ch04/01-expectation.md#a3)、[B6](../ch04/01-expectation.md#b6)、[B7](../ch04/01-expectation.md#b7)、[B11](../ch04/01-expectation.md#b11) | 被平均的函数和概率权重分开写，分段点由事件决定 |
| 次数与距离 | 四 [B5](../ch04/01-expectation.md#b5)、[B9](../ch04/01-expectation.md#b9)、[B15](../ch04/01-expectation.md#b15) | 等待看几何分布，计数拆指示变量，间距拆成最大减最小 |
| 二阶矩与计数 | 四 [B18](../ch04/02-variance.md#b18)、[B22](../ch04/02-variance.md#b22)、[B26](../ch04/03-covariance.md#b26) | 先化简平方或乘积，区分同一次和不同次 |
| 相关与独立 | 四 [B25](../ch04/03-covariance.md#b25)、[B29](../ch04/03-covariance.md#b29) | 相关系数非零就不独立，零相关还要看联合分布 |
| 联合正态 | 四 [B33](../ch04/04-moments-and-normal-vectors.md#b33)、[B35](../ch04/04-moments-and-normal-vectors.md#b35) | 写出系数，求均值和方差后再标准化 |
| 控制误差 | 五 [B2](../ch05/01-law-of-large-numbers.md#b2)、[B4](../ch05/01-law-of-large-numbers.md#b4)、[B5](../ch05/01-law-of-large-numbers.md#b5) | 能写精确概率用定义，权重不同可算方差再取界 |
| 平均的极限 | 五 [B6](../ch05/01-law-of-large-numbers.md#b6) | 将和式化成平均，检查分母极限 |
| 大样本概率 | 五 [B9](../ch05/02-central-limit-theorem.md#b9)、[B10](../ch05/02-central-limit-theorem.md#b10)、[B11](../ch05/02-central-limit-theorem.md#b11) | 先写一次观测的分布，区分人数与分数 |
| 样本与统计量 | 六 [A1](../ch06/01-sample-and-statistic.md#a1)、[A11](../ch06/02-sampling-distributions.md#a11)、[B3](../ch06/02-sampling-distributions.md#b3) | 联合密度逐项相乘，构造卡方前逐项标准化 |
| 单个正态总体 | 六 [A13](../ch06/03-normal-samples.md#a13)、[B2](../ch06/03-normal-samples.md#b2)、[B9](../ch06/03-normal-samples.md#b9) | 先看均值用哪些样本算，确认独立性与自由度 |
| 两个正态总体 | 六 [B10](../ch06/03-normal-samples.md#b10)、[B11](../ch06/03-normal-samples.md#b11) | 均值差用合并方差，大小无序的方差比要算两尾 |
| 点估计 | 七 [A3](../ch07/01-point-estimation.md#a3)、[A7](../ch07/01-point-estimation.md#a7)、[B2](../ch07/01-point-estimation.md#b2)、[B3](../ch07/01-point-estimation.md#b3) | 看支撑、参数范围与离散性，再选求导、边界或相邻比值 |
| 评价估计量 | 七 [B6](../ch07/02-evaluating-estimators.md#b6)、[B7](../ch07/02-evaluating-estimators.md#b7) | 分清无偏、最小 MSE 与相合三个问题 |
