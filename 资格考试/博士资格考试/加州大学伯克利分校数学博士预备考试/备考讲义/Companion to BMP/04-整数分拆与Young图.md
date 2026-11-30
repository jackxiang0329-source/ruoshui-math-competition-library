# 整数分拆、Young 图与 Jordan 标准形

> 来自原文 The Companion to BMP 的备考讲义片段；保留原稿内容，不代表已完成数学审校。

<!-- 来源文件：MinerU_markdown_1977-2026年UBC数学系博资考PDF合并_601-677_2127270201065054208.md；原稿行 1541–1914 -->

## 5.1 Partitions of Integers

The relationship between the partitions of an integer and Young diagrams (also known as Ferrers diagrams) is a fundamental correspondence in combinatorics and representation theory. A Young diagram serves as the visual and geometric realization of an integer partition. 

## 5.1.1 Formal Definition

A partition of a positive integer n is a way of writing n as a sum of positive integers where the order of the summands is irrelevant. Traditionally, partitions are written in non-increasing order: 

$$
\lambda = \left(\lambda_ {1}, \lambda_ {2}, \dots , \lambda_ {k}\right) \quad \text { where } \quad \lambda_ {1} \geqslant \lambda_ {2} \geqslant \dots \geqslant \lambda_ {k} > 0 \quad \text { and } \quad \sum_ {i = 1} ^ {k} \lambda_ {i} = n
$$

A Young diagram associated with the partition  is a finite collection of boxes, or cells, arranged in left-justified rows, where the i-th row contains $\lambda _ { i }$ boxes. 

Example: For $n = 5$ , the partition $\lambda = ( 3 , 2 )$ is represented by a diagram with 3 boxes in the first row and 2 boxes in the second row: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/e3043d1b-74eb-4a13-8a82-a850413b344f/28adc094ec04319eacb758874aed4e192af05b0e237b95db7534720767200d7a.jpg)


## 5.1.2 Conjugate Partitions

One of the most powerful features of the Young diagram is the definition of the conjugate partition, denoted $\lambda ^ { \prime }$ . The conjugate is obtained by reflecting the Young diagram across its main diagonal (essentially swapping rows for columns). 

For the partition $\lambda = ( 3 , 2 )$ , the reflection yields: 

• Column 1 becomes Row 1: 2 boxes. 

• Column 2 becomes Row 2: 2 boxes. 

• Column 3 becomes Row 3: 1 box. 

Thus, the conjugate partition is $\lambda ^ { \prime } = ( 2 , 2 , 1 )$ . 

## 5.1.3 Mathematical Applications

Young diagrams allow for the study of complex algebraic structures through visual combinatorics: 

<table><tr><td>Concept</td><td>Relationship to Young Diagrams</td></tr><tr><td>Symmetric Group Sn</td><td>The irreducible representations of Sn are indexed by the Young diagrams of size n.</td></tr><tr><td>Hook Length Formula</td><td>The dimension of an irreducible representation is calculated by filling the boxes of a Young diagram with their respective “hook lengths.”</td></tr><tr><td>Young Tableaux</td><td>Filling a Young diagram with integers (standard or semi-standard) is used to study Schur functions and polynomial rings.</td></tr></table>

## 5.1.4 Summary

If partitions represent the arithmetic of decomposing an integer, Young diagrams represent the geometry. They reveal symmetries, such as conjugation and the dominance order, that are not immediately apparent from numerical lists. 

## 5.2 Young Diagrams and the Jordan Canonical Form

## 5.2.1 The Relationship Between JCF and Young Diagrams

The structure ofa linear operator T on a generalized eigenspace is uniquely determined by the sizes of its Jordan blocks. This structure corresponds directly to a Young diagram. 

The relationship between Young tableaux (specifically Young diagrams) and the Jordan Canonical Form (JCF) is found in how we track the structure of nilpotent operators. Essentially, the Young diagram is a geometric map of the sizes of the Jordan blocks associated with a single eigenvalue. 

## 5.2.2 The Partition of the Generalized Eigenspace

For a given eigenvalue  of an $n \times n$ matrix, the algebraic multiplicity m tells us the total number of boxes in the Young diagram associated with . 

If the Jordan blocks associated with  have sizes $k _ { 1 } , k _ { 2 } , \ldots , k _ { t }$ , then these sizes form a partition of m: 

$$
k _ {1} + k _ {2} + \dots + k _ {t} = m
$$

By convention, we arrange these in non-increasing order. This partition is represented by a Young diagram where each row corresponds to a Jordan block. 

Example: If an eigenvalue  has three Jordan blocks of sizes 3, 2, and 1, the Young diagram is: 

## 5.2.3 The “Weyr” Characteristic and Columns

The relationship becomes even deeper when you look at the columns of the Young diagram. This is related to the Weyr Canonical Form, which is a reordering of the Jordan form. 

• Row lengths: Tell you the sizes of the individual Jordan blocks $( k _ { i } )$ 

• Column lengths: Tell you the “jumps” in the dimensions of the kernels of powers of $( A - \lambda I )$ 

If $n _ { i } = \dim ( \ker ( A - \lambda I ) ^ { i } )$ , then the number of boxes in the i-th column of the Young diagram is: 

$$
c _ {i} = n _ {i} - n _ {i - 1}
$$

This tells us how many Jordan blocks have a size of at least i. 

## 5.2.4 Visualizing the Generalized Eigenspace

If you pick a basis for the generalized eigenspace consisting of Jordan chains, the Young diagram efectively “slots” these vectors into boxes: 

• Each row of the diagram represents a single Jordan chain (a single Jordan block). 

• The first column represents the “true” eigenvectors (the basis for the eigenspace ker $( A - \lambda I ) )$ . 

• The subsequent columns represent the generalized eigenvectors of higher ranks. 

## 5.2.5 Row and Column Correspondence

For a single eigenvalue , the Jordan blocks provide a partition of the algebraic multiplicity m. 

• Row Lengths: Each row in the Young diagram corresponds to the size of a single Jordan block. 

• Geometric Multiplicity: The total number of rows equals the number of Jordan blocks (the dimension of the eigenspace ker $( T - \lambda I ) )$ . 

• Column Lengths: The height of the k-th column tells us how many Jordan blocks have size at least k. 

<table><tr><td>Feature of Jordan Form</td><td>Feature of Young Diagram</td></tr><tr><td>Algebraic Multiplicity</td><td>Total number of boxes (n)</td></tr><tr><td>Geometric Multiplicity</td><td>Number of rows</td></tr><tr><td>Size of Largest Block</td><td>Number of columns</td></tr><tr><td>Jordan Chain Lengths</td><td>Lengths of the individual rows</td></tr><tr><td>dim(ker(A - λI)k) - dim(ker(A - λI)k-1)</td><td>Length of the k-th column</td></tr></table>

## 5.2.6 The “Nilpotent” Case

Let N be a nilpotent matrix. The similarity class of N is uniquely determined by a partition $\lambda = ( \lambda _ { 1 } , \lambda _ { 2 } , \ldots , \lambda _ { k } )$ of n. The corresponding Young diagram has rows of length $\lambda _ { i }$ , representing Jordan blocks $J _ { \lambda _ { i } } ( 0 )$ 

For example, a $6 \times 6$ nilpotent matrix with blocks of size 3, 2, and 1 corresponds to: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/e3043d1b-74eb-4a13-8a82-a850413b344f/04d363d03f1ab0c9dc2be1df932b949f106e69ab8c030a1d976c68dbda790831.jpg)


The geometric multiplicity (nullity of N) is the number of rows (3), and the index of nilpotency is the number of columns (3). 

## 5.2.7 Worked Example: Kernel Dimensions to Jordan Blocks

To determine the Young diagram (and thus the Jordan Form) of a nilpotent operator N, we analyze the sequence of nullities $n _ { k } = \dim ( \ker N ^ { k } )$ 

## 5.2.8 Example Scenario

Consider a $4 \times 4$ nilpotent matrix N with the following nullities: 

$$
n _ {1} = \dim (\ker N) = 2
$$

$$
n _ {2} = \dim (\ker N ^ {2}) = 3
$$

$$
n _ {3} = \dim (\ker N ^ {3}) = 4
$$

## 5.2. Young Diagrams and the Jordan Canonical Form

## 5.2.9 Step 1: Calculate Column Lengths

The number of boxes in the i-th column, $c _ { i }$ , is the growth in nullity: $c _ { i } = n _ { i } - n _ { i - 1 }$ 

$$
\bullet c _ {1} = n _ {1} - n _ {0} = 2 - 0 = 2
$$

$$
\bullet c _ {2} = n _ {2} - n _ {1} = 3 - 2 = 1
$$

$$
\bullet c _ {3} = n _ {3} - n _ {2} = 4 - 3 = 1
$$

## 5.2.10 Step 2: The Resulting Diagram and Partition

By assembling these columns, we obtain the following Young diagram: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/e3043d1b-74eb-4a13-8a82-a850413b344f/ce3501d7be170e7129e84e744a52e68d2951898aed3678a2af883706361b4179.jpg)


Reading the rows gives the partition $\lambda = ( 3 , 1 )$ . This implies the matrix consists of one $3 \times 3$ Jordan block and one $1 \times 1$ Jordan block: 

$$
J = \left( \begin{array}{c c c c} 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{array} \right)
$$

## Nilpotent similarity classes via Young diagrams – Part A

Theorem: Two nilpotent n - n matrices A and B are similar if and only if they are associated with the same Young diagram. 

Proof. Let A be a nilpotent operator. By the Jordan Canonical Form theorem, A is similar to a direct sum of Jordan blocks of sizes $\lambda _ { 1 } \geqslant \lambda _ { 2 } \geqslant \dots \geqslant \lambda _ { k }$ . We associate A with a Young diagram $Y _ { A }$ having row lengths $\lambda _ { i }$ 

1. The Invariants Similarity preserves the dimensions of subspaces derived from the operator. Specifically, define the sequence: 

$$
d _ {j} (A) = \dim (\ker (A ^ {j}))
$$

If $A \sim B$ , then $d _ { j } ( A ) = d _ { j } ( B )$ for all $j \geqslant 1$ 

2. Relating Kernels to Columns Consider the basis vectors of the Jordan blocks placed into the boxes of $Y _ { A }$ . The operator A maps a vector in box $( r , c )$ to the box $( r , c - 1 )$ , and maps column 1 to zero. Therefore, $A ^ { j }$ annihilates exactly those basis vectors residing in the first j columns of the diagram. 

dim.ker.A<sup>j</sup> // D Total number of boxes in the first j columns of $Y _ { A }$ 

3. Determining the Shape Let $C _ { j }$ be the length of the j -th column of $Y _ { A }$ (which corresponds to the number of Jordan blocks of size $\geqslant j )$ . From the previous step: 

$$
d _ {j} (A) - d _ {j - 1} (A) = C _ {j}
$$

Thus, the geometric shape of the diagram (its column lengths) is uniquely determined by the similarity invariants $\{ d _ { j } \}$ 

## Conclusion

• If $A \sim B$ , then $d _ { j } ( A ) = d _ { j } ( B )$ , so $C _ { j } ( A ) = C _ { j } ( B )$ . The diagrams are identical. 

• If $Y _ { A } = Y _ { B }$ , the Jordan blocks have the same sizes. Thus A and B share the same Jordan Normal Form (up to permutation), implying $A \sim B$ 

□ 

## Nilpotent similarity classes via Young diagrams – Part B

Let F be an algebraically closed field (or just a field over which the Jordan form exists). An $n \times n$ matrix N is nilpotent if $N ^ { m } = 0$ for some $m \geqslant 1$ , equivalently if all eigenvalues are 0. It is a corollary of Jordan theory that nilpotent similarity classes are classified by the multiset of Jordan block sizes. Here is a proof phrased in terms of partitions and Young diagrams. 

## 1. From a nilpotent operator to a partition

Let V be an n-dimensional vector space over F, and let $N : V \to V$ be nilpotent. For $r \geqslant 0$ set 

$$
k _ {r} := \dim \ker (N ^ {r}), \quad k _ {0} = \dim \ker (I) = 0.
$$

Then $0 = k _ { 0 } \leqslant k _ { 1 } \leqslant k _ { 2 } \leqslant \cdots \leqslant n$ , and for r large enough $k _ { r } = n$ . Define the increments 

$$
a _ {r} := k _ {r} - k _ {r - 1} \quad (r \geqslant 1).
$$

Clearly $a _ { r } \geqslant 0$ and $\textstyle \sum _ { r \geq 1 } a _ { r } = n$ . The next lemma shows $( a _ { 1 } , a _ { 2 } , \ldots )$ is a partition of n, i.e. a weakly decreasing sequence of nonnegative integers with sum n. 

Lemma 1. For all $r \geqslant 1$ , one has $a _ { r } \geqslant a _ { r + 1 }$ . Equivalently, 

$$
k _ {r} - k _ {r - 1} \geqslant k _ {r + 1} - k _ {r}.
$$

Proof. Consider the linear map induced by N: 

$$
\overline {{N}}: V / \ker (N ^ {r}) \longrightarrow V / \ker (N ^ {r - 1}), \quad \overline {{N}} ([ v ]) = [ N v ].
$$

## 5.2. Young Diagrams and the Jordan Canonical Form

It is well-defined because if $v { - } v ^ { \prime } \in \ker ( N ^ { r } )$ , then $N ( v - v ^ { \prime } ) \in \ker ( N ^ { r - 1 } )$ . Moreover, N is injective: if $[ N v ] = 0$ in $V / \ker ( \dot { N } ^ { r - 1 } )$ , then $N v \in \ker ( N ^ { r - 1 } )$ , hence $N ^ { r } v =$ $0 , \operatorname { s o } \left[ v \right] = 0 \operatorname { i n } V / \ker ( N ^ { r } )$ . Thus 

$$
\dim (V / \ker (N ^ {r})) \leqslant \dim (V / \ker (N ^ {r - 1})),
$$

i.e. $n - k _ { r } \leqslant n - k _ { r - 1 }$ . Rewriting gives $k _ { r } - k _ { r - 1 } \geqslant k _ { r + 1 } - k _ { r }$ , which is $a _ { r } \geqslant$ $\boldsymbol { a } _ { r + 1 }$ 

Hence $\lambda ^ { \prime } ( N ) : = ( a _ { 1 } , a _ { 2 } , \dots )$ is a partition of n. We draw its Young diagram: $a _ { 1 }$ boxes in the first row, $a _ { 2 }$ in the second row, etc. 

Similarity invariance. If N and M are similar, then dim ker $( N ^ { r } ) = \dim \ker ( M ^ { r } )$ for all r, so they determine the same sequence $\left( a _ { r } \right)$ and the same Young diagram. 

## 2. Reading Jordan block sizes from the Young diagram

Suppose (for the moment) that N is already in nilpotent Jordan form with Jordan blocks of sizes 

$$
\lambda_ {1} \geqslant \lambda_ {2} \geqslant \dots \geqslant \lambda_ {\ell}, \quad \sum_ {i = 1} ^ {\ell} \lambda_ {i} = n.
$$

This is a partition $\lambda \vdash n$ . For a single Jordan block $J _ { \lambda _ { i } } ( 0 )$ one checks directly that 

$$
\dim \ker \left(J _ {\lambda_ {i}} (0) ^ {r}\right) = \min (r, \lambda_ {i}).
$$

Therefore, for $N = \bigoplus _ { i } J _ { \lambda _ { i } } ( 0 )$ , 

$$
k _ {r} = \dim \ker (N ^ {r}) = \sum_ {i = 1} ^ {\ell} \min (r, \lambda_ {i}).\tag{1}
$$

Hence 

$$
a _ {r} = k _ {r} - k _ {r - 1} = \sum_ {i = 1} ^ {\ell} \left(\min (r, \lambda_ {i}) - \min (r - 1, \lambda_ {i})\right) = \# \{i: \lambda_ {i} \geqslant r \}.\tag{2}
$$

But # $\{ i : \lambda _ { i } \geqslant r \}$ is exactly the number of boxes in the r-th column of the Young diagram of . In other words: 

The partition $\lambda ^ { \prime } ( N ) = ( a _ { 1 } , a _ { 2 } , \dots )$ obtained from kernel growth is the conjugate partition <sup>0</sup>, i.e. the Young diagram of $\lambda ^ { \prime } ( N )$ is the transpose of the Young diagram of Jordan block sizes $\lambda$ 

Therefore the Jordan block sizes  can be recovered uniquely from $\lambda ^ { \prime } ( N )$ by transposing the Young diagram. 

## 3. Classification theorem

Theorem 1. Let N; $M \in M _ { n } ( F )$ be nilpotent. Then N and M are similar if and only iftheir Jordan block size multisets coincide (equivalently, their partitions $\lambda ( N )$ and .M/ coincide up to ordering). 

Proof. ()) If $N \sim M$ , then dim ker $( N ^ { r } ) = \dim \ker ( M ^ { r } )$ for all r, so $a _ { r } ( N ) =$ $a _ { r } ( M )$ for all r. Thus $\lambda ^ { \prime } ( N ) = \lambda ^ { \prime } ( M )$ as partitions. Transposing Young diagrams gives $\lambda ( N ) = \lambda ( M )$ , i.e. the Jordan block sizes coincide. 

(() If N and M have the same Jordan block size partition , then by (1) they have the same $k _ { r }$ for all r, hence the same $\lambda ^ { \prime } ( N )$ . But a partition  determines a unique nilpotent Jordan matrix $J _ { \lambda }$ (a block diagonal matrix with nilpotent Jordan blocks of sizes $\lambda _ { i } )$ . Since both N and M are similar to $J _ { \lambda }$ , they are similar to each other. □ 

## 4. A worked example

Take $n = 7$ and suppose the nilpotent Jordan block sizes are 

$$
\lambda = (4, 2, 1).
$$

Then (2) gives 

$$
a _ {1} = \# \left\{\lambda_ {i} \geqslant 1 \right\} = 3, \quad a _ {2} = \# \left\{\lambda_ {i} \geqslant 2 \right\} = 2, \quad a _ {3} = \# \left\{\lambda_ {i} \geqslant 3 \right\} = 1, \quad a _ {4} = \# \left\{\lambda_ {i} \geqslant 4 \right\}
$$

and $a _ { r } = 0$ for $r \geqslant 5 .$ . Thus $\lambda ^ { \prime } = ( 3 , 2 , 1 , 1 )$ 

Compute the kernel dimensions: 

$$
k _ {1} = 3, \qquad k _ {2} = 3 + 2 = 5, \qquad k _ {3} = 6, \qquad k _ {4} = 7,
$$

and $k _ { r } = 7$ for $r \geqslant 4$ . From the Young diagram of $\lambda ^ { \prime } = ( 3 , 2 , 1 , 1 )$ , transposing recovers $\lambda = ( 4 , 2 , 1 )$ 

One can depict the diagrams (boxes) as follows: 

Young diagram of $\lambda = ( 4 , 2 , 1 )$ : 

$$
\begin{array}{c c c c} \square & \square & \square & \square \\ \square & \square \\ \square \end{array}
$$

Transpose (swap rows and columns) gives Young diagram of $\lambda ^ { \prime } = ( 3 , 2 , 1 , 1 )$ 

$$
\begin{array}{c c c} \square & \square & \square \\ \square & \square \\ \square & \\ \square & \end{array}
$$

Interpretation. The numbers $a _ { r } = k _ { r } - k _ { r - 1 }$ count how many Jordan blocks have size at least $r ;$ these are precisely the column lengths of the Jordan diagram. 

## 5.3 Relationship Between Young Diagrams and Finite Abelian p-groups

## 5.3.1 The Fundamental Correspondence

The relationship between Young diagrams (the geometric shapes of Young tableaux) and finite abelian p-groups is a beautiful example of structural isomorphism. Essentially, the classification of finite abelian p-groups is identical to the classification of integer partitions. 

The Fundamental Theorem of Finite Abelian Groups states that every finite abelian p-group G is isomorphic to a direct sum of cyclic p-groups: 

$$
G \cong \mathbb {Z} / p ^ {\lambda_ {1}} \mathbb {Z} \oplus \mathbb {Z} / p ^ {\lambda_ {2}} \mathbb {Z} \oplus \dots \oplus \mathbb {Z} / p ^ {\lambda_ {k}} \mathbb {Z}
$$

By convention, we order the exponents such that $\lambda _ { 1 } \geqslant \lambda _ { 2 } \geqslant \dots \geqslant \lambda _ { k } > 0 .$ 

This sequence of exponents $( \lambda _ { 1 } , \lambda _ { 2 } , \ldots , \lambda _ { k } )$ is a partition of some integer n, where the total order of the group is $| G | = p ^ { n }$ 

## 5.3.2 The Young Diagram Connection

• Each finite abelian p-group of order $p ^ { n }$ corresponds to a unique Young diagram with n boxes. 

• The row lengths of the diagram correspond to the exponents of the cyclic factors. 

## 5.3.3 Subgroups and Conjugate Diagrams

The relationship goes deeper when you look at the dual structure of the group. If  is the partition representing G, the conjugate partition $\lambda ^ { \prime }$ (obtained by transposing the Young diagram) also has a group-theoretic meaning. 

The number of boxes in the j -th column of the Young diagram represents the dimension of a specific quotient space. Specifically, if we define $G [ p ] { \stackrel { \cdot } { = } } \{ g \in G \ |$ $p g = 0 \}$ , then: 

$$
\dim_ {\mathbb {F} _ {p}} (p ^ {j - 1} G / p ^ {j} G) = \lambda_ {j} ^ {\prime}
$$

In simpler terms, the length ofthe j -th column tells you how many cyclic components of G have size at least $p ^ { j }$ 

## 5.3.4 Summary of the Mapping

The following table summarizes how group-theoretic properties map onto the geometry of the Young diagram: 

<table><tr><td>Group Property</td><td>Young Diagram Feature</td></tr><tr><td>Order of the group (<eq>p^n</eq>)</td><td>Total number of boxes (n)</td></tr><tr><td>Number of cyclic factors</td><td>Number of rows</td></tr><tr><td>Exponent of the group</td><td>Number of columns (Length of the 1st row)</td></tr><tr><td>Size of a specific factor (<eq>p^{\lambda_i}</eq>)</td><td>Length of the i-th row</td></tr><tr><td>Rank of the group (dim G/pG)</td><td>Length of the 1st column</td></tr></table>

## 5.3.5 Example: Order $p ^ { 4 }$

If $G \cong \mathbb { Z } / p ^ { 2 } \mathbb { Z }$ ˚ $\mathbb { Z } / p \mathbb { Z }$ ˚ $\mathbb { Z } / p \mathbb { Z }$ , the partition is .2; 1; 1/. The corresponding Young diagram is: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/e3043d1b-74eb-4a13-8a82-a850413b344f/376b939e616a4621649cbb0d44050af5ad3da20644ee8bbf5a0f95315b21a234.jpg)


The rank of this group is 3 (the length of the first column), and its exponent is $p ^ { 2 }$ (the length of the first row). 



