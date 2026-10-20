# Physical length weight and a signed cone obstruction

Date: 2026-10-20. The actual balanced-regulator length weights lie in a sector of opening $2\pi/5+O(N^{-1})$, uniformly through length $N$. Their magnitudes have only subquadratic logarithms. This would preserve a positive length sum, but the complete physical Hall diagonal has no such positivity: already in homogeneous degree three, its three length contributions surround the origin, before and after multiplication by the physical weights. The latter statement persists at the actual positive regulator for every sufficiently large rank divisible by five.

These results complement the signed trace band in [finite-beta-root-trace-band.md](finite-beta-root-trace-band.md) and the generic frozen-source transfer in [finite-beta-root-weight-generic.md](finite-beta-root-weight-generic.md). They do not prove a physical weighted lower bound or disprove positive quadratic pressure. The new derivation has not received an independent review.

## Exact weight

Write

$$
\delta=\frac\beta{N^2},\qquad \zeta=e^{2\pi i/5},\qquad
t_N=\zeta e^{-\delta},\qquad
w_N(l)=\prod_{j=N-l+1}^{N}(1-t_N^j).
\tag{1}
$$

Set $m=N-l$, $N=5K+r$, $m=5M+s$, $0\le r,s<5$, and $k=K-M$. Define

$$
C_a=\prod_{b=1}^a(1-\zeta^b),\qquad
\gamma_a=\arg C_a=\frac{\pi a(a-4)}{10}.
\tag{2}
$$

The identity

$$
\frac{1-\zeta^a e^{-x}}{1-\zeta^a}
=e^{-x/2}\left[\cosh(x/2)+i\cot(\pi a/5)\sinh(x/2)\right]
\tag{3}
$$

for $a\not\equiv0\pmod5$, together with $1-e^{-x}=x e^{-x/2}\sinh(x/2)/(x/2)$, gives the exact expression

$$
\boxed{
w_N(l)=\frac{C_r}{C_s}(25\delta)^k\frac{K!}{M!}
\exp\left[-\frac\delta4\{N(N+1)-m(m+1)\}+R_N(l)+i\Phi_N(l)\right].}
\tag{4}
$$

Here

$$
\begin{aligned}
R_N(l)={}&\sum_{\substack{m<j\le N\\5\mid j}}
\log\frac{\sinh(\delta j/2)}{\delta j/2}\\
&+\frac12\sum_{\substack{m<j\le N\\5\nmid j}}
\log\left[1+\csc^2(\pi j/5)\sinh^2(\delta j/2)\right]\ge0,\\
\Phi_N(l)={}&\sum_{\substack{m<j\le N\\5\nmid j}}
\arctan\left[\cot(\pi j/5)\tanh(\delta j/2)\right].
\end{aligned}
\tag{5}
$$

Uniformly for $0\le l\le N$ and fixed positive $\beta$,

$$
R_N(l)=\frac{5\beta^2}{72N}\left[1-\left(\frac mN\right)^3\right]+O_\beta(N^{-2}),
\qquad
\Phi_N(l)=O_\beta(N^{-1}).
\tag{6}
$$

For the real correction, expand (5) quadratically and average its periodic coefficient:

$$
\frac15\left[\frac1{24}+\frac18\sum_{a=1}^4\csc^2(\pi a/5)\right]=\frac5{24}.
$$

The resulting sum of $j^2$ gives (6); its bounded periodic discrepancy contributes $O(N^{-2})$. For the phase, its linear term is

$$
\frac\delta2\sum_{m<j\le N}j\,c_j,
\qquad c_j=\begin{cases}\cot(\pi j/5),&5\nmid j,\\0,&5\mid j.\end{cases}
$$

The periodic sequence $c_j$ has zero mean, so this sum is $O(\delta N)=O(N^{-1})$. The absolute cubic remainder is $O(\delta^3N^4)=O(N^{-2})$.

Since $(\gamma_0,\ldots,\gamma_4)=(0,-3\pi/10,-2\pi/5,-3\pi/10,0)$, all weight phases belong to

$$
[\gamma_r,\gamma_r+2\pi/5]+O_\beta(N^{-1}).
\tag{7}
$$

Consequently, for any nonnegative real coefficients $b_l$,

$$
\left|\sum_l b_lw_N(l)\right|
\ge\left[\cos(\pi/5)-O_\beta(N^{-1})\right]\sum_l b_l|w_N(l)|.
\tag{8}
$$

The positive magnitudes are far from constant. Whenever $l+5\le N$, equations (4)–(6) give

$$
\frac{|w_N(l+5)|}{|w_N(l)|}
=\frac{25\beta M}{N^2}\,[1+O_\beta(N^{-1})]
\le\frac{5\beta}{N}[1+O_\beta(N^{-1})].
\tag{9}
$$

Stirling's formula in (4), uniformly including $m=0$, yields, with $x=m/N$ and $0\log0=0$,

$$
\log|w_N(l)|=-\frac l5\log N
+\frac N5\left[(1-x)\{\log(5\beta)-1\}-x\log x\right]
+O_\beta(\log N).
\tag{10}
$$

Thus individual magnitudes cost $O(N\log N)$, but multiplying different signed terms by them can alter their cancellations. Replacing (4) by its fixed-phase positive leading expression gives an error bounded only by $O(N^{-1})\sum_l|b_lw_N(l)|$; this requires control of weighted total variation before it controls the signed sum.

## Complete physical coefficient in degree three

Use the full physical source, without a Fourier-mode truncation,

$$
\beta=\frac\pi{\sqrt{15}},\qquad p=e^{-\beta-i\pi/5},\qquad
v_\delta=p\zeta^2e^{\delta/2},\qquad
h_j(\delta)=1-\frac{(1-v_\delta^j)^2}{(1-p^j)^2}.
\tag{11}
$$

Let $a_\lambda(q,\mathbf h)$ be the Hall–Littlewood diagonal of $\mathcal T_{\mathbf h}p_j=h_jp_j$. At degree three exactly the source monomials $h_1^3,h_1h_2,h_3$ occur; all higher physical modes are retained but cannot enter that homogeneous degree. Put $A=h_1^3$, $B=h_1h_2$, $C=h_3$. Direct Hall basis conjugation gives

$$
\begin{aligned}
6a_{(3)}={}&(1-q)^2A+3(1-q^2)B+2(1+q+q^2)C,\\
6a_{(2,1)}={}&(1-q)(q+2)^2A+3q^2(1+q)B+2(1-q^3)C,\\
6a_{(1,1,1)}={}&(1+q)(1+q+q^2)A+3(1-q^3)B+2(1-q)(1-q^2)C.
\end{aligned}
\tag{12}
$$

For completeness, the rows of the Hall basis in the ordered power basis $(p_1^3,p_1p_2,p_3)$ are

$$
M(q)=\begin{pmatrix}
(1-q)^2/6&(1-q^2)/2&(1+q+q^2)/3\\
(2-q-q^2)/6&(q+q^2)/2&-(1+q+q^2)/3\\
1/6&-1/2&1/3
\end{pmatrix}.
$$

Equation (12) is the diagonal of $M\operatorname{diag}(A,B,C)M^{-1}$ and sums to $A+B+C$, as required by trace invariance.

At $(q,\mathbf h)=(\zeta,\mathbf h(0))$, write $a_1,a_2,a_3$ for (12), ordered by length. Their values are

$$
\begin{aligned}
a_1&=-5.1919991685\ldots+5.5634914962\ldots i,\\
a_2&=-28.2134818711\ldots-23.6652412844\ldots i,\\
a_3&=11.9427334288\ldots-6.8165737466\ldots i.
\end{aligned}
\tag{13}
$$

For $N=5K$ and fixed $l\in\{1,2,3\}$,

$$
\frac{w_N(l)}{N\delta}\longrightarrow c_l:=\prod_{j=1}^{l-1}(1-\zeta^{-j}),
\qquad
b_l:=c_la_l.
\tag{14}
$$

In particular $b_1=a_1$, while

$$
\begin{aligned}
b_2&=3.0119454308\ldots-43.1848953325\ldots i,\\
b_3&=22.7485357594\ldots+20.6876029973\ldots i.
\end{aligned}
\tag{15}
$$

Define $\Delta(u,v)=\operatorname{Im}(\overline u v)$. The accompanying [Arb certificate](finite_beta_length_phase.py), run with `uv run research/n4-sym-index-dressed-entropy/work/finite_beta_length_phase.py`, rigorously encloses

$$
\begin{array}{c|ccc}
&\Delta(1,2)&\Delta(2,3)&\Delta(3,1)\\\hline
(a_1,a_2,a_3)&(279,280)&(474,475)&(31,32)\\
(b_1,b_2,b_3)&(207,208)&(1044,1045)&(233,234)
\end{array}
\tag{16}
$$

Every displayed oriented area is positive. In particular the exact vector identity

$$
\Delta(b_2,b_3)b_1+\Delta(b_3,b_1)b_2+\Delta(b_1,b_2)b_3=0
\tag{17}
$$

has three strictly positive coefficients. Since the vectors are noncollinear, they cannot all belong to any closed half-plane through the origin. The same holds for the unweighted $a_l$.

The actual quantities

$$
\frac{w_N(l)}{N\delta}\,
a_{\lambda_l}(t_N,\mathbf h(\delta)),
\qquad (\lambda_1,\lambda_2,\lambda_3)=((3),(2,1),(1,1,1)),
\tag{18}
$$

converge to $b_l$ with error $O(N^{-1})$. This follows from (14) and the fixed-degree polynomial expressions (12), since $t_N-\zeta$ and $h_j(\delta)-h_j(0)$ are $O(N^{-2})$. The strict signs in (16) therefore persist for all sufficiently large $N=5K$. Multiplication by the common positive number $N\delta$ preserves them.

This is an obstruction to obtaining the physical lower bound from a common coefficient sector or from the scalar weight sector alone. It does not assert that the actual unmodified degree-three sum vanishes, and it does not determine cancellation at degree proportional to $N^2$.

## Scalar degree bound

A separate finite algebraic estimate quantifies one part of the regulator deformation. Let $|\lambda|=H$, $l=\ell(\lambda)$ and $S=\sum_{j\ge1}\binom{m_j(\lambda)}2$. Hall symmetrization in $H$ variables has numerator of scalar degree at most $\binom H2$ and normalization $v_\lambda(q)$ of degree $\binom{H-l}2+S$. Therefore

$$
\deg_q P_\lambda\le lH-\frac{l(l+1)}2-S.
\tag{19}
$$

Writing $P_\lambda=\sum_{\sigma\vdash H}c_{\lambda\sigma}(q)p_\sigma$, the coefficient of the independent source monomial $h_\sigma$ in $a_\lambda$ is

$$
\frac{b_\lambda(q)z_\sigma c_{\lambda\sigma}(q)^2}
{\prod_i(1-q^{\sigma_i})}.
\tag{20}
$$

This coefficient is a polynomial: the Hall-to-monomial transition and its inverse are polynomial unitriangular matrices, so the entire conjugated operator is polynomial coefficientwise in the independent source variables. Since $\deg b_\lambda=S+l$ and the denominator in (20) has degree $H$, equations (19)–(20) imply

$$
\boxed{\deg_q[h_\sigma]a_\lambda\le(2l-1)H-l^2-S.}
\tag{21}
$$

After fixing any numerical source, the same upper bound without $S$ applies to the homogeneous sum of a fixed length. For any resulting polynomial $F(q)=\sum_{j=0}^D f_jq^j$ and $R=e^{-\beta/N^2}$,

$$
R^D\sum_j|f_j|\le\sum_j|f_j|R^j\le\sum_j|f_j|,
\qquad
R^D\max_{|q|=1}|F(q)|\le\max_{|q|=R}|F(q)|\le\max_{|q|=1}|F(q)|.
\tag{22}
$$

The second lower bound is the maximum principle applied to $F(q)/q^D$ outside the circle of radius $R$. Thus for $H=O(N^2)$ and $l\le N$, radial deformation changes these norms by at most $\exp[O(N)]$. It supplies no comparison of the two signed point values $F(\zeta R)$ and $F(\zeta)$, and holds here with the source frozen. Neither cancellation at the prescribed scalar phase nor the full source deformation is removed by this bound.
