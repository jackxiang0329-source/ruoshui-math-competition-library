# Hermite 多项式与 Sturm 振荡

> 来自原文 The Companion to BMP 的备考讲义片段；保留原稿内容，不代表已完成数学审校。

<!-- 来源文件：MinerU_markdown_1977-2026年UBC数学系博资考PDF合并_601-677_2127270201065054208.md；原稿行 1915–1994 -->

## 6.1 Problem Fa19-7: Hermite polynomials: three– term recurrence and Sturm oscillation

Let 

$$
\langle u, v \rangle = \int_ {- \infty} ^ {\infty} u (x) v (x) e ^ {- x ^ {2} / 2} d x
$$

and let $H _ { n }$ be the orthogonal polynomials obtained from $1 , x , x ^ { 2 } , \ldots$ : by Gram– Schmidt. It is convenient to take the monic normalization: for each n let $P _ { n }$ be the unique monic polynomial of degree n orthogonal to all polynomials of degree $< n$ (Thus $P _ { n }$ is a nonzero scalar multiple of $H _ { n }$ , so zeros are the same.) We prove $P _ { n }$ has n distinct real zeros. 

## Three–term recurrence

Since deg ${ \mathfrak { g } } ( x P _ { n } ) = n + 1$ , we may expand $x P _ { n }$ in the orthogonal basis $\{ P _ { 0 } , P _ { 1 } , \ldots , P _ { n + 1 } \}$ Orthogonality forces all coeficients except those of $P _ { n + 1 } , P _ { n } , P _ { n - 1 }$ to vanish: 

$$
x P _ {n} = P _ {n + 1} + a _ {n} P _ {n} + b _ {n} P _ {n - 1} \qquad (n \geqslant 1),
$$

hence 

$$
P _ {n + 1} (x) = (x - a _ {n}) P _ {n} (x) - b _ {n} P _ {n - 1} (x).\tag{R}
$$

Taking inner products with $P _ { n }$ and $P _ { n - 1 }$ gives 

$$
a _ {n} = \frac {\langle x P _ {n} , P _ {n} \rangle}{\langle P _ {n} , P _ {n} \rangle} \in \mathbb {R}, \qquad b _ {n} = \frac {\langle x P _ {n} , P _ {n - 1} \rangle}{\langle P _ {n - 1} , P _ {n - 1} \rangle} = \frac {\langle P _ {n} , P _ {n} \rangle}{\langle P _ {n - 1} , P _ {n - 1} \rangle} > 0,
$$

where the last equality uses $\langle x P _ { n - 1 } , P _ { n } \rangle = \langle P _ { n } , P _ { n } \rangle$ from the expansion of $x P _ { n - 1 }$ , and positivity uses $\langle P _ { m } , P _ { m } \rangle > 0$ 

Thus $\left( P _ { n } \right)$ satisfies a three–term recurrence .R/ with $b _ { n } > 0$ 

## Sturm oscillation and interlacing

We prove by induction on n the stronger statement: 

Claim. For each $n \geqslant 1 , P _ { n }$ has n simple real zeros, and the zeros of $P _ { n - 1 }$ interlace those of $P _ { n }$ 

Base cases. $P _ { 0 } = 1$ . Also $P _ { 1 } ( x ) = x - a _ { 0 }$ has exactly one real simple zero. 

Inductive step. Assume $P _ { n }$ has n simple real zeros 

$$
\xi_ {1} <   \xi_ {2} <   \dots <   \xi_ {n}
$$

and the zeros of $P _ { n - 1 }$ interlace them. In particular, $P _ { n - 1 } ( \xi _ { j } ) \neq 0$ for all $j$ , and the signs $P _ { n - 1 } ( \xi _ { j } )$ alternate with $j$ 

Evaluate the recurrence $( R )$ at a zero $\xi _ { j }$ of $P _ { n }$ 

$$
P _ {n + 1} (\xi_ {j}) = (\xi_ {j} - a _ {n}) P _ {n} (\xi_ {j}) - b _ {n} P _ {n - 1} (\xi_ {j}) = - b _ {n} P _ {n - 1} (\xi_ {j}).
$$

Since $b _ { n } > 0$ , the values $P _ { n + 1 } ( \xi _ { j } )$ also alternate in sign as j increases. Therefore, by the Intermediate Value Theorem, for each $j = 1 , \dotsc , n - 1$ there exists a point $\eta _ { j } \in ( \xi _ { j } , \xi _ { j + 1 } )$ with 

$$
P _ {n + 1} (\eta_ {j}) = 0.
$$

So $P _ { n + 1 }$ has at least $n - 1$ real zeros, one in each open interval $( \xi _ { j } , \xi _ { j + 1 } )$ 

To get two more, use that $P _ { n + 1 }$ is monic, so 

$$
\lim _ {x \to + \infty} P _ {n + 1} (x) = + \infty , \quad \lim _ {x \to - \infty} P _ {n + 1} (x) = (- 1) ^ {n + 1} \infty .
$$

Since the signs $P _ { n + 1 } ( \xi _ { 1 } )$ and $P _ { n + 1 } ( \xi _ { n } )$ are fixed nonzero values, there must be one additional real zero in $( - \infty , \xi _ { 1 } )$ and one in $( \xi _ { n } , \infty )$ . Hence $P _ { n + 1 }$ has at least $( n - 1 ) + 2 = n + 1$ real zeros. 

But deg $P _ { n + 1 } = n + 1 , \mathrm { { s o } } P _ { n + 1 }$ has exactly nC1 real zeros, all simple. Moreover, we have found one zero in each interval $( \xi _ { j } , \xi _ { j + 1 } )$ and one on each side, so these zeros interlace the zeros of $P _ { n }$ . This completes the induction. 

## Conclusion

Therefore $P _ { n }$ has n distinct real zeros for all $n \geqslant 0$ . Since $H _ { n }$ difers from $P _ { n }$ only by a nonzero scalar factor, the same holds for $H _ { n }$ 

$H _ { n }$ has exactly n distinct real zeros. 



