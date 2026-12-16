---
title: "§1.2 频率与概率（Frequency and Probability）"
status: draft
tags: [math-physics, probability, axioms]
created: 2026-10-06
updated: 2026-12-16
sources:
  - "PS ch1-2026.pdf，PDF 第 34–51 页"
  - "第一节课 lecture-record-19/course_content.md，约 104:43–146:36"
  - "原始课件：第1章  概率论的基本概念.pdf，PDF 第 26–44 页"
  - "教材习题一；用户提供的原题照片与作业源码"
---

# §1.2 频率与概率（Frequency and Probability）

## 频率与概率

$n$ 次试验里 $A$ 出现 $n_A$ 次，频率（relative frequency）为 $f_n(A)=n_A/n$。同批记录中，互斥事件的频率可以相加。概率（probability）$P(A)$ 是模型给出的数值。

独立重复试验时，频率会在概率附近逐渐稳定，未必单调靠近。有限次试验没见过 $A$，不能断定 $P(A)=0$。见[大数定律](../ch05/01-law-of-large-numbers.md)。

![自绘模拟：三组公平硬币试验的累计正面频率，随着试验次数增加在0.5附近波动](../assets/frequency-stability.webp)

自绘。三组固定种子的模拟数据；横轴为对数刻度，不是课堂观测记录。[来源与许可](../assets/README.md)。

## 概率公理与常用公式

概率非负（non-negativity），$P(S)=1$（normalization）。第三条是可列可加性（countable additivity）。若 $A_i$ 两两互斥，则

$$
P\left(\bigcup_{i=1}^{\infty}A_i\right)=\sum_{i=1}^{\infty}P(A_i).
$$

取第一项为 $S$、其余为空集，得 $P(\varnothing)=0$。在有限个互斥事件后补空集，即得有限可加性。

| 情形 | 公式 |
| --- | --- |
| 补事件 | $P(A^c)=1-P(A)$ |
| $A\subseteq B$ | $P(B-A)=P(B)-P(A)\ge0$，故 $0\le P(A)\le P(B)\le1$ |
| 任意 $A,B$ | $P(B-A)=P(B)-P(AB)$ |
| 至少一个发生 | $P(A\cup B)=P(A)+P(B)-P(AB)$ |

**容斥（inclusion–exclusion）**减去重复计算的交集。三个事件时，三重交先加了三次又被减了三次，要补回一次。

$$
P(A\cup B\cup C)=P(A)+P(B)+P(C)-P(AB)-P(AC)-P(BC)+P(ABC).
$$

??? note "一般形式与零概率事件"

    有限个事件按交集的重数交替加减，应用见[错排问题](03-classical-probability.md)。

    $$
    P\left(\bigcup_{i=1}^{n}A_i\right)
    =\sum_{k=1}^{n}(-1)^{k-1}\sum_{1\le i_1<\cdots<i_k\le n}
    P(A_{i_1}\cap\cdots\cap A_{i_k}).
    $$

    在 $[0,1]$ 上均匀取点，每个单点概率都是 0。若同为 $c>0$，取 $m>1/c$ 个点，总概率就会超过 1。不可列个点不能用可列可加性求和。

    因此非空事件也可能概率为 0。它的补事件概率为 1，称为几乎必然（almost surely），仍允许例外。

## 事件分解与容斥

### 作业｜习题一 B1：包含关系与互斥

**题目。**$P(A)=P(B)=0.3,P(C)=0.4$；$A$ 发生则 $C$ 必然发生，$B,C$ 互斥。求：（1）$C$ 发生而 $A$ 不发生；（2）$A,B$ 至少一个发生；（3）三个都不发生的概率。

**解析。**$A\subseteq C$，$BC=\varnothing$，所以 $AB=\varnothing$，且 $A\cup B\cup C=B\cup C$。

1. $P(CA^c)=P(C)-P(A)=0.1$。
2. $P(A\cup B)=P(A)+P(B)=0.6$。
3. $P(A^cB^cC^c)=1-P(B\cup C)=1-0.3-0.4=0.3$。

### 例题：至少两人参加

设 $A,B,C$ 分别表示三人参加，且

$$
P(A)=P(B)=P(C)=0.4,
\quad P(AB\cup AC\cup BC)=0.3,
\quad P(ABC)=0.05.
$$

“至少两人”含三人全参加。记两两交集概率和为 $T$；$AB,AC,BC$ 的各重交集均为 $ABC$，容斥得

$$
0.3=T-3P(ABC)+P(ABC)=T-2\times0.05,
\qquad T=0.4.
$$

故至少一人参加的概率为

$$
P(A\cup B\cup C)=1.2-0.4+0.05=0.85.
$$

??? example "两事件分解与反推"

    - 若 $P(A)=0.7,P(B)=0.6,P(AB)=0.4$，则仅 $A$、仅 $B$、都不发生的概率分别为 $0.3,0.2,0.1$。
    - 若 $P(A\cup B)=0.6,P(A)=0.3$，则 $P(A^cB)=P(A\cup B)-P(A)=0.3$。
    - 若 $P(AB)=P(A^cB^c)=c$，则 $c=1-P(A)-P(B)+c$，故 $P(B)=1-P(A)$。两事件未必互斥。
    - 若至少一个发生时 $C$ 必发生，则 $A\cup B\subseteq C$，只能推出 $P(A\cup B)\le P(C)$。

## 参考资料

主课件第 34–51 页；原始第一章课件第 26–44 页。
