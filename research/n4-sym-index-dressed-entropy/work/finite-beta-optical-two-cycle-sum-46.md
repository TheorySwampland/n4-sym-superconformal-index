# Uniform bound for the optical two-cycle sum

Date: 2026-10-25. Batch 46, baseline `91b79cd`. On every actual positive stationary cell, the total weight of all directed optical cycles of length two obeys

\[
\boxed{
\sum_{|C|=2}w_C(\theta)
\le\frac{112\,t\,H_{n-1}}{l},
\qquad
\delta=\frac{t}{l^2},\quad l=n+k,\quad n\le k,
\quad 0\le\theta\le\frac12,
}
\tag{1}
\]

provided \(k\delta\le1/4\). Here \(H_m=\sum_{j=1}^m j^{-1}\), with \(H_0=0\). For bounded \(t\), the condition holds at every sufficiently large catalog size, and the right side tends to zero uniformly over all color fractions. Each cycle is counted once, up to its cyclic starting point.

The proof groups cycles by their common coefficient monomial before applying the positive stationary residual. It does not charge that residual separately to every cycle. Cycles of length at least three remain uncontrolled, so (1) is not an endpoint M-matrix theorem.

The [entry](../ENTRY.md) was reread in full. Inputs are the [positive optical pencil](finite-beta-optical-frequency-log-convexity-45.md) and [general stationary cycle rooting](finite-beta-optical-cycle-stationary-rooting-46.md). The separate [Hardy projection formulation](finite-beta-hardy-projection-bloch-linearization-46.md) supplies complementary stationary moment constraints; none of those moment estimates is needed for the proof below. This is a new analytic derivation, with no computation, previous-certificate rerun, or independent review.

## Exact grouping by coefficient

Let

\[
A(z)=z^n-\sum_{p=1}^n\alpha_p z^{n-p},
\qquad
B(z)=z^k+\sum_{j=1}^{k-1}b_jz^j-1,
\qquad \alpha_p,b_j\ge0,
\tag{2}
\]

be an actual stationary cell. Set \(b_k=1\), \(\lambda=1+\delta\), \(c=\lambda l\). Its degree-\(n\) stationary residual is exactly

\[
\boxed{
nk\delta=\sum_{p=1}^n W_p\alpha_p b_p,
\qquad W_p=cp-nk\delta>0.
}
\tag{3}
\]

Every optical two-cycle has one minority vertex and one majority vertex. If its downward edge has minority deficit \(p\), its upward edge must have majority degree \(p\). Its coefficient product is therefore \(\alpha_p b_p\). The possible vertex pairs are indexed uniquely by

\[
2\le p\le n,\qquad 1\le r\le p-1,
\]

with minority coordinate \(n-r\) and majority coordinate \(n+p-r\). All these vertices are optical.

Put

\[
a=r-\theta,\qquad b=p-a,
\qquad A=n-a,\qquad B=k-p+a,
\qquad d=k\delta,\qquad e=n\delta.
\tag{4}
\]

The letters \(a,b,A,B\) in (4) denote positive scalar factors only in the following estimates. They are distinct from the polynomials in (2) and the coefficients \(b_j\). One has

\[
a\ge\frac12,\quad b\ge1,\quad A\ge1,\quad B\ge a,
\qquad a+b=p.
\tag{5}
\]

The product of the two normalized edge multipliers is exactly

\[
\boxed{
K_{p,r}(\theta,\delta)=
\left[1+\frac{p(B+a+e)}{A(a-d)}\right]
\left[1+\frac{p(A+b+d)}{B(b-e)}\right].
}
\tag{6}
\]

This follows from the two column-normalized optical formulas. Define

\[
S_p(\theta,\delta)=\sum_{r=1}^{p-1}K_{p,r}(\theta,\delta).
\tag{7}
\]

Then the complete two-cycle sum is

\[
\sum_{|C|=2}w_C(\theta)
=\sum_{p=2}^n\alpha_p b_p S_p(\theta,\delta)
\le nk\delta\max_{2\le p\le n}\frac{S_p(\theta,\delta)}{W_p}.
\tag{8}
\]

The last inequality uses (3) once. This avoids the multiplicity issue left open for general rooted paths. If \(n=1\), there are no such cycles and (1) holds trivially.

## Uniform multiplier estimate

First set \(\delta=0\) in (6), while keeping the same \(n,k,p,r,\theta\). Its two factors are

\[
U_0=1+\frac{pB}{aA}+\frac pA,
\qquad
V_0=1+\frac{pA}{bB}+\frac pB.
\]

The useful inequalities are

\[
A\ge b,\quad B\ge a,
\qquad
A\ge\frac np b,\quad B\ge\frac kp a.
\tag{9}
\]

For example, \(A-(n/p)b=a(n/p-1)\ge0\), and
\(B-(k/p)a=(k-p)(1-a/p)\ge0\). Expanding the product in grouped form gives

\[
U_0V_0=
\left(1+\frac pA\right)\left(1+\frac pB\right)
+\frac{p(B+p)}{aA}
+\frac{p(A+p)}{bB}
+\frac{p^2}{ab}.
\tag{10}
\]

The first term is at most

\[
\left(1+\frac pb\right)\left(1+\frac pa\right)
=1+\frac{2p^2}{ab}\le\frac94\frac{p^2}{ab},
\]

because \(ab\le p^2/4\). Also \(B+p=k+a\le2k\) and \(A+p=n+b\le2n\), so (9) bounds the next two terms by
\(2(k/n)p^2/(ab)\) and \(2(n/k)p^2/(ab)\), respectively. Thus, since \(k/n\ge1\),

\[
K_{p,r}(\theta,0)
\le\left(\frac{13}{4}+2\frac kn+2\frac nk\right)\frac{p^2}{ab}
\le 8\frac kn\frac{p^2}{ab}.
\tag{11}
\]

Now assume \(d=k\delta\le1/4\). Then \(0\le e\le d\). In the first nonconstant term of (6), comparison with its value at \(\delta=0\) gives the factor

\[
\frac{a}{a-d}\frac{B+a+e}{B+a}
\le2\cdot\frac54=\frac52.
\]

For the second term, use \(b\ge1\), \(A+b\ge2\) to obtain

\[
\frac{b}{b-e}\frac{A+b+d}{A+b}
\le\frac43\cdot\frac98=\frac32.
\]

The constant one in each bracket obeys the same upper comparisons. Consequently

\[
\boxed{
K_{p,r}(\theta,\delta)
\le\frac{15}{4}K_{p,r}(\theta,0)
\le32\frac kn\frac{p^2}{ab}.
}
\tag{12}
\]

All estimates are uniform in \(\theta\in[0,1/2]\).

## Harmonic sum and catalog limit

Since \(a+b=p\),

\[
\sum_{r=1}^{p-1}\frac1{ab}
=\frac1p\sum_{r=1}^{p-1}
\left(\frac1{r-\theta}+\frac1{p-r+\theta}\right)
\le\frac{3H_{p-1}}p.
\tag{13}
\]

Here \(r-\theta\ge r/2\) and \(p-r+\theta\ge p-r\). Thus (12) gives

\[
S_p(\theta,\delta)\le96\frac kn pH_{p-1}.
\tag{14}
\]

The residual weight satisfies

\[
W_p=\lambda lp-nk\delta
\ge lp-\frac n4
\ge\frac78lp,
\tag{15}
\]

because \(n\le l/2\), \(p\ge1\), and \(k\delta\le1/4\). Combining (8), (14), and (15) yields the somewhat sharper displayed intermediate bound

\[
\boxed{
\sum_{|C|=2}w_C(\theta)
\le\frac{768}{7}\frac{k^2\delta}{l}H_{n-1}
=\frac{768}{7}\frac{k^2}{l^3}tH_{n-1}
\le\frac{112tH_{n-1}}l.
}
\tag{16}
\]

For \(0<t\le T\), the hypothesis \(k\delta\le1/4\) follows from \(l\ge4T\), since \(k\le l\). Also \(H_{n-1}\le1+\log l\) when \(n\ge2\). Hence

\[
\sup_{\substack{1\le n\le k,\ n+k=l\\0<t\le T,\ 0\le\theta\le1/2}}
\sum_{|C|=2}w_C(\theta)
\le\frac{112T(1+\log l)}l\longrightarrow0,
\tag{17}
\]

where the supremum ranges over existing positive stationary cells. Neither coprimality nor a lower bound on the color fraction is needed.

## Remaining endpoint condition

The [general rooting theorem](finite-beta-optical-cycle-stationary-rooting-46.md) applies to every simple cycle, but its separate path bounds cannot yet be summed with a comparable uniform constant. The present argument resolves that multiplicity issue for length two because all cycles with a given \(p\) share exactly one residual monomial \(\alpha_pb_p\).

Cycles of length at least three, the optical inverse, and the retained full-symbol Schur factor still require control. The stationary moment constraints in the [Hardy projection note](finite-beta-hardy-projection-bloch-linearization-46.md) supply additional information for that task. No endpoint M-matrix conclusion, complete frequency gap, or actual complex-path continuation follows from the two-cycle sum alone.
