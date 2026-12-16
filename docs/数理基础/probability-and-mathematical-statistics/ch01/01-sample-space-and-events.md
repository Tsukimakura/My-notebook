---
title: "§1.1 样本空间与随机事件（Sample Space and Events）"
status: draft
tags: [math-physics, probability, sample-space, events]
created: 2026-10-06
updated: 2026-12-16
sources:
  - "PS ch1-2026.pdf，PDF 第 6–33 页"
  - "第一节课 lecture-record-19/course_content.md，约 43:44–104:25"
  - "原始课件：第1章  概率论的基本概念.pdf，PDF 第 3–25 页"
  - "教材习题一；用户提供的原题照片与作业源码"
---

# §1.1 样本空间与随机事件（Sample Space and Events）

## 样本空间与事件

**随机试验（random experiment）**能在相同条件下重复，事先知道结果范围，却不能确定这一次的结果。所有可能结果构成样本空间（sample space）$S$ 或 $\Omega$。本次结果 $\omega$ 是样本点（outcome），$\omega\in A$ 就说事件（event）$A$ 发生。

| 观察目标 | 样本空间 | 类型 |
| --- | --- | --- |
| 骰子点数 | $\{1,\ldots,6\}$ | 有限（finite） |
| 一天的来电次数 | $\{0,1,\ldots\}$ | 可列无限（countably infinite） |
| 产品寿命 | $[0,\infty)$ | 不可列（uncountable） |
| 最高温 $x$ 和最低温 $y$ | $\{(x,y):T_0\le y\le x\le T_1\}$，假设温度在 $[T_0,T_1]$ 内 | 不可列，二维 |

有限和可列无限统称至多可数。样本点要不重不漏，且足以回答问题。掷骰子只记奇偶，就无法再区分 1 点和 3 点。合并结果后要重新判断是否等可能。

单点集 $\{\omega\}$ 是基本事件（elementary event），$S$ 是必然事件，$\varnothing$ 是不可能事件。连续空间中只考虑可测事件。

## 事件运算

| 题意 | 记号 |
| --- | --- |
| $A$ 发生必有 $B$ | $A\subseteq B$，双向包含则 $A=B$ |
| 至少一个（at least one） | 并集 $A\cup B$，包括同时发生 |
| 都发生（both） | 交集 $A\cap B=AB$ |
| $A$ 不发生（complement） | $A^c=\overline A=S\setminus A$ |
| 只有 $A$ 发生（difference） | $A-B=AB^c$ |
| 恰好一个（exactly one） | $AB^c\cup A^cB$ |
| 都不发生（neither） | $(A\cup B)^c=A^cB^c$ |
| 至多一个（at most one） | $(AB)^c=A^c\cup B^c$ |

![自绘：和、积、差与补事件的维恩图，阴影分别表示各运算结果](../assets/event-operations.webp)

自绘。阴影表示集合归属，**面积不代表概率**。[来源与许可](../assets/README.md)。

**互斥（mutually exclusive）**只要求 $AB=\varnothing$。若还有 $A\cup B=S$，则两者互为对立事件（complementary events）。多个事件两两互斥，要求任意两项的交集都为空。

并、交满足交换律、结合律，彼此可分配，如 $A(B\cup C)=AB\cup AC$。**德摩根律（De Morgan's laws）**把“至少一个”的否定写成“全都不”，把“全部”的否定写成“至少一个不”。有限或可列个事件都适用。

$$
\left(\bigcup_i A_i\right)^c=\bigcap_i A_i^c,\qquad
\left(\bigcap_i A_i\right)^c=\bigcup_i A_i^c.
$$

### 作业｜习题一 A4：至少、最多与恰好

**题目。**用 $A,B,C$ 表示三个随机事件，写出：（1）至少两个发生；（2）最多一个发生；（3）恰有一个不发生；（4）至少一个不发生。

**解析。**直接把数量条件转换为集合运算：

| 小问 | 所求事件 | 理由 |
| --- | --- | --- |
| (1) | $(AB)\cup(AC)\cup(BC)$ | 至少有一对同时发生，也包含三者都发生 |
| (2) | $\bigl[(AB)\cup(AC)\cup(BC)\bigr]^c$ | “至少两个”的补事件 |
| (3) | $(ABC^c)\cup(AB^cC)\cup(A^cBC)$ | 恰有两个发生 |
| (4) | $(ABC)^c=A^c\cup B^c\cup C^c$ | “三个都发生”的补事件 |

第 (1) 问的三项可重叠；求概率时须用容斥，不能直接相加。

若 $A_i$ 表示第 $i$ 个元件正常，串联系统（series）正常对应 $\bigcap_i A_i$，并联系统（parallel）正常对应 $\bigcup_i A_i$。计算见[系统可靠性](06-independence.md#b7)。

## 参考资料

主课件第 6–33 页；原始第一章课件第 3–25 页。
