# Root determinant connection data

The fixed-coupling positive lower bound remains unresolved. This batch obtains exact connection data for the full-mode sample determinant, including its complex phase, and relates the five rank channels to a single monodromy determinant. The complementary exact one-mode Toda and Bessel recurrence is in [root-recurrence.md](root-recurrence.md). The formulas below provide boundary data for that connection problem; they do not replace the missing uniform rank asymptotic.

## Full-mode boundary value

Use the notation and analytic-annulus assumptions of [fermion-root.md](fermion-root.md). In particular,

$$
D=D_\zeta,\quad \zeta=e^{-2\pi i/5},\qquad
P=\sum_{5\nmid m}a_mS^m,\qquad
Q=\sum_{5\nmid m}\frac{b_m}{\zeta^m-1}(S^*)^m,
$$

$$
A=e^P,\quad X_-=e^Q,\quad
X_+=\exp\left[\sum_{5\nmid m}\frac{a_m}{\zeta^{-m}-1}S^m\right],
$$

and the trace-class defect is

$$
E=X_+^{-1}D X_-^{-1}[A,X_-]X_+.
$$

The sample determinant is

$$
F(s;V)=\det\left[I+s(I+sD)^{-1}E\right].
$$

Since $D$ is invertible, its continuation to $s=\infty$ exists. In fact,

$$
\boxed{
F(\infty;V)=\exp\left[\sum_{5\nmid m}
\frac{m a_mb_m}{1-\zeta^m}\right].}
\tag{1}
$$

Here the limit is an ordinary trace-norm determinant limit: $s(I+sD)^{-1}\to D^{-1}$ in operator norm as $s\to\infty$. To compute it, use

$$
D^{-1}X_+^{-1}D=A^{-1}X_+^{-1}
$$

to obtain

$$
I+D^{-1}E
=X_+^{-1}\left(A^{-1}X_-^{-1}AX_-\right)X_+.
$$

The operator in parentheses is a multiplicative commutator and differs from the identity by a trace-class operator. Its determinant can be calculated directly. For bounded $P,Q$ with trace-class commutator, define $H(u)=e^{-P}e^{-uQ}e^Pe^{uQ}$. Its logarithmic derivative has trace

$$
\frac{d}{du}\log\det H(u)
=\operatorname{Tr}(Q-e^{-P}Qe^P)
=\operatorname{Tr}[P,Q].
$$

The second equality follows by integrating the derivative of $e^{-vP}Qe^{vP}$ and using trace invariance on the trace-class commutator. Since $H(0)=I$,

$$
\det(e^{-P}e^{-Q}e^Pe^Q)=e^{\operatorname{Tr}[P,Q]}.
$$

Finally $\operatorname{Tr}[S^m,(S^*)^n]=-m\delta_{mn}$, which proves (1). Geometric coefficient decay justifies all traces and the passage from finitely many modes to the full sequence. This derivation is an instance of the multiplicative-commutator determinant identity, but no unproved determinant regularization is used here.

In the one-mode notation $w=ab$, (1) reads

$$
\boxed{F(\infty,w)=e^{w/(1-\zeta)}.}
\tag{2}
$$

Thus one of the five possible exponential branches identified by the Toda equation is selected exactly at the rank-fugacity boundary. The branch is $\kappa_0=(1-\zeta)^{-1}=1/2-0.6881909602\ldots i$. This establishes connection data at $s=\infty$, not a connection formula uniform at finite $s$.

## Fivefold monodromy

Let

$$
K=D\,T(e^V),\qquad C=X_-X_+,\qquad L=C^{-1}KC=D+E.
$$

Then $K^5-I$ is trace class, because $L^5-D^5$ is trace class and $D^5=I$. Define $v(s)=s^5/(1+s^5)$. An exact full-mode identity is

$$
\boxed{
\prod_{j=0}^4F(\zeta^j s;V)
=\det\left[I+v(s)(K^5-I)\right].}
\tag{3}
$$

To prove it, write each factor as the relative determinant of $I+s\zeta^jL$ against $I+s\zeta^jD$. For bounded invertible reference operators, relative determinants multiply: conjugating successive identity-plus-trace-class factors shows that the product equals the relative determinant of the two operator products. The factors within each product commute, so

$$
\prod_{j=0}^4(I+s\zeta^jL)=I+s^5L^5,
\qquad
\prod_{j=0}^4(I+s\zeta^jD)=(1+s^5)I.
$$

Conjugation by $C$ then yields (3). The formula first holds off the vacuum singularities and extends as an identity of the continued Fredholm determinants; it does not require either side to be nonzero.

As a consequence of (1) and $s\to\infty$ in (3),

$$
\boxed{
\det K^5
=\exp\left[5\sum_{5\nmid m}\frac{m a_mb_m}{1-\zeta^m}\right].}
\tag{4}
$$

The determinant in (4) is legitimate because $K^5-I$ is trace class. The bare determinant of $K$ has not been introduced. Equations (3)–(4) preserve the complete complex phase and apply to all nonresonant modes, rather than to the first-mode truncation alone.

## Gaussian boundary value at the physical benchmark

In the exact Gaussian representation set

$$
a_m=\sqrt{\gamma_m/m}\,\xi_m,
\qquad b_m=\sqrt{\gamma_m/m}\,\overline{\xi_m},
\qquad g_m=\frac{\gamma_m}{1-\zeta^m},
$$

where the same complex square root is used in both factors. Then (1) gives

$$
F(\infty;V_\xi)=\exp\left[\sum_{5\nmid m}g_m|\xi_m|^2\right].
$$

If $\operatorname{Re}g_m<1$ for every mode and $\sum_m|g_m|<\infty$, the boundary value has an absolutely convergent Gaussian expectation and

$$
\boxed{
\mathbb E F(\infty;V_\xi)
=\prod_{5\nmid m}(1-g_m)^{-1}\ne0.}
\tag{5}
$$

Indeed its absolute expectation is $\prod_m(1-\operatorname{Re}g_m)^{-1}<\infty$, and independent Gaussian integration gives the complex product. The condition concerns real parts, so $|g_1|>1$ does not by itself invalidate this particular expectation.

The physical benchmark satisfies this domain. With $r=e^{-\pi/\sqrt{15}}$, $p=re^{\pi i/5}$ and $z=re^{-3\pi i/5}$,

$$
g_m=1-\frac{(1-z^m)^2}{(1-p^m)^2},\qquad g_{5k}=0.
$$

Direct interval evaluation gives $\operatorname{Re}g_1<0.740$ and $|g_2|<0.537$. For every $m\ge3$,

$$
|g_m|\le\frac{4r^m+2r^{2m}}{(1-r^m)^2}<0.45,
$$

and the right side decays geometrically. Therefore (5) applies and simplifies to

$$
\boxed{
\mathbb E F(\infty;V_\xi)
=\left[\frac{(p;p)_\infty}{(z;z)_\infty}\right]^2.}
\tag{6}
$$

This is the expectation of the sample boundary value. No exchange of $s\to\infty$ with a Gaussian expectation at finite $s$, and no interchange with the rank expansion, is asserted. Those operations require an additional uniform estimate. In particular (6) does not imply that the physical $Q_N$ have zero entropy.

## Fixed-coupling lower gap

The exact Toda equation, the real Bessel propagation spectrum, and the boundary value (2) now constrain the same sample function. A fixed-coupling lower still requires its connection data uniformly on the contour used to extract rank $N$ when the field variable is $w=N^2u$. The Gaussian integral then requires phase control on a compatible radial contour. A pointwise nonzero value at $s=\infty$ gives neither of these uniform estimates.

The most elementary positivity attempt fails for a specific reason. At $t=\zeta$ and real eigenvalue difference $\theta$,

$$
(1-\zeta e^{i\theta})(1-\zeta e^{-i\theta})
=2\zeta\bigl(\cos(2\pi/5)-\cos\theta\bigr).
$$

Thus the scalar weight has a constant phase on each chamber separated by its root poles, but adjacent chambers have different signs. Removing the poles also introduces finite-part contributions from those walls. For a large positive real one-mode coupling, the coincident-eigenvalue chamber suggests a Gaussian saddle. A crude complement bound loses $e^{O(N^2\log\gamma)}$ against a one-outlier penalty only $e^{-c\gamma N}$, and consequently requires a coupling growing at least faster than $N\log\gamma$. It cannot establish a lower bound at the fixed physical coupling. No moving-coupling asymptotic is used as a substitute for the required limit.

The full-mode formulas (1)–(6) provide exact phase-retaining data for a connection analysis, while the triangular recurrence in [root-recurrence.md](root-recurrence.md) supplies finite-rank propagation. No positive fixed-coupling rate, four-charge local lower bound, or counterexample has been established in this batch.
