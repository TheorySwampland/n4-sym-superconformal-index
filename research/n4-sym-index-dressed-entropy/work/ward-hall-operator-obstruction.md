# Hall operator growth and character selection

The Hall zero-mode operator is unbounded in the ordinary Hall Hilbert norm for every fixed complex parameter \(u\ne0,1\). An explicit staircase family proves this already at the first power, so a degree-uniform power bound cannot establish the full Hall character estimate. The entries producing this growth are absent from contraction against characters with a sufficiently small tail. Thus the result does not disprove the normalized character estimate in [ward-character-test.md](ward-character-test.md). These are new derivations awaiting independent review.

## Operator

Let Schur functions be orthonormal for the positive Hermitian Hall norm. Write

\[
H(z)=\exp\left(\sum_{m\geq1}\frac{p_mz^m}{m}\right),
\qquad
B(z)=H(z)\exp\left(-\sum_{m\geq1}z^{-m}\partial_{p_m}\right)
=\sum_{r\in\mathbb Z}B_rz^r.
\]

The classical Bernstein operator satisfies \(B_rs_\nu=s_{(r,\nu)}\), interpreted by Jacobi–Trudi straightening. Also

\[
H^\perp(w)=\exp\left(\sum_{m\geq1}w^m\partial_{p_m}\right)
=\sum_{r\geq0}h_r^\perp w^r.
\]

The conjugated Hall zero mode is therefore exactly

\[
\begin{aligned}
D_u
&=\operatorname{CT}_z H(z)
\exp\left(\sum_{m\geq1}(u^m-1)z^{-m}\partial_{p_m}\right)\\
&=\operatorname{CT}_z B(z)H^\perp(u/z)
=\sum_{r\geq0}u^r B_rh_r^\perp.
\end{aligned}
\tag{1}
\]

Only finitely many terms act in a fixed homogeneous degree. In the notation of the character test, \(D_u=J\mathscr D_0J\) at \(q=0\), where \(Jp_m=-p_m\). Conjugation by \(J\) is Hall-unitary and commutes with each character operator \(\mathsf K_\gamma\).

## Staircase coefficient

Fix \(k\geq1\), put \(m=2k+1\), and take

\[
\lambda=(m,m-1,\ldots,1),\qquad
d=|\lambda|=\frac{m(m+1)}2.
\]

For each removable corner \(i\in\{1,\ldots,m\}\), let \(\nu^{(i)}=\lambda-e_i\). The horizontal-strip rule gives

\[
h_1^\perp s_\lambda=\sum_{i=1}^m s_{\nu^{(i)}}.
\]

The beta numbers used to straighten \(B_1s_{\nu^{(i)}}\) are

\[
1,\qquad
t_j-\delta_{ij}\quad(1\leq j\leq m),
\qquad
t_j=\lambda_j-j=2(k+1-j).
\tag{2}
\]

For \(i=k\), the modified number \(t_k-1=1\) collides with the inserted number, so \(B_1s_{\nu^{(k)}}=0\). For every \(i\ne k\), exactly \(k\) of the other numbers exceed one, and there is no collision. Define the resulting partition \(\beta^{(i)}\) by

\[
B_1s_{\nu^{(i)}}=(-1)^k s_{\beta^{(i)}}.
\tag{3}
\]

The \(m-1\) partitions \(\beta^{(i)}\) are distinct. Their beta-number sets consist of the fixed even set \(\{t_j\}\), with its \(i\)-th entry replaced by \(t_i-1\), together with the inserted one; the replaced entry uniquely identifies \(i\).

The full coefficient, including every power of \(u\), is

\[
\boxed{\qquad
[s_{\beta^{(i)}}]D_us_\lambda=(-1)^k(u-u^2),
\qquad i\ne k.
\qquad}
\tag{4}
\]

Here is a direct inverse-straightening proof. A contribution from \(B_rh_r^\perp\) must select one nonnegative beta number \(r\) of the target as the inserted particle and remove it. The remaining ordered beta numbers must form a partition \(\eta\) for which \(\lambda/\eta\) is a horizontal \(r\)-strip. Since consecutive rows of \(\lambda\) differ by one, this condition is exactly

\[
\eta_j\in\{\lambda_j,\lambda_j-1\}
\quad(1\leq j\leq m),
\qquad \ell(\eta)\leq m.
\tag{5}
\]

Selecting \(r=1\) recovers \(\eta=\nu^{(i)}\), with coefficient \((-1)^k\). Selecting \(r=2=t_k\), which is present because \(i\ne k\), gives \(\eta=\lambda-e_i-e_k\). It is a horizontal two-strip, and the inserted two occupies one position earlier than the inserted one. Its straightening sign is therefore \((-1)^{k-1}\).

No other \(r\) is possible. If \(r=0\) is present and selected, the retained inserted one occupies the beta-number position where (5) allows only zero or minus one. If \(r>2\) is selected, the missing beta number lies strictly above the position of two. The next remaining beta number is at least two below its corresponding \(t_j\), whereas (5) permits a decrease of at most one. This also covers selection of the displaced odd number \(t_i-1>2\). All other target beta numbers are negative and cannot be indices in (1). Thus precisely \(r=1,2\) contribute, proving (4).

## Norm consequence

Since the targets in (4) are distinct orthonormal Schur functions,

\[
\boxed{\qquad
\left\|D_u\big|_{\Lambda_d}\right\|_{\mathrm H}
\geq \|D_us_\lambda\|_{\mathrm H}
\geq |u(1-u)|\sqrt{m-1}.
\qquad}
\tag{6}
\]

For every fixed \(u\ne0,1\), the right-hand side diverges as a constant times \(d^{1/4}\) along these staircase degrees. Hence

\[
\sup_d\left\|D_u\big|_{\Lambda_d}\right\|_{\mathrm H}=\infty.
\]

In particular, neither a degree-independent bound for all powers nor a bound of the form \(C(u)e^{o(n)}\), uniform in degree and valid for every \(n\geq1\), can hold. This obstruction is pointwise in \(u\), stronger than the failure of a joint coefficient norm inferred from the unbounded coefficient \(B_1h_1^\perp=[u]D_u\).

The excluded parameter values have different behavior: \(D_1=I\), while \(D_0=B_0\) is the signed partial permutation used in the full origin theorem of the character test. No contradiction with that theorem arises.

The bound (6) is only a polynomial lower bound in degree. It does not establish exponential growth, estimate all powers at large degree, or exclude a weaker estimate adapted to the character trace.

## Character selection

Let \(\gamma=(d-t,\tau)\), where \(|\tau|=t\). The character operator has Schur matrix

\[
\langle s_\alpha,\mathsf K_\gamma s_\beta\rangle_{\mathrm H}
=g_{\gamma,\alpha,\beta},
\]

where \(g\) is the Kronecker coefficient. A necessary condition for a nonzero entry is

\[
g_{\gamma,\alpha,\beta}>0
\quad\Longrightarrow\quad
|\alpha\cap\beta|\geq d-t.
\tag{7}
\]

For completeness, Pieri's rule makes \(s_\gamma\) a constituent of \(h_{d-t}s_\tau\). Consequently a positive Kronecker coefficient for \(\gamma\) forces a nonzero pairing of \(\alpha\otimes\beta\) with the representation induced from \(\mathbf1_{S_{d-t}}\otimes[\tau]\). Frobenius reciprocity then forces the restrictions of \([\alpha]\) and \([\beta]\) to \(S_{d-t}\) to have a common irreducible constituent. The branching rule supplies a partition of size \(d-t\) contained in both shapes. This proves (7).

For the explicit targets in (4),

\[
d-|\lambda\cap\beta^{(i)}|
=
\begin{cases}
k+1,&i<k,\\
k,&i>k.
\end{cases}
\tag{8}
\]

Indeed straightening (3) gives

\[
\beta^{(i)}_j=
\begin{cases}
\lambda_j-1-\delta_{ij},&1\leq j\leq k,\\
k+1,&j=k+1,\\
\lambda_{j-1}-\delta_{i,j-1},&j\geq k+2.
\end{cases}
\]

The first \(k\) rows account for every lost intersection box, giving (8). Therefore

\[
t<k
\quad\Longrightarrow\quad
g_{\gamma,\lambda,\beta^{(i)}}=0
\quad\text{for every }i\ne k.
\tag{9}
\]

Thus none of the entries proving the operator divergence contributes to the character trace for tails shorter than \(k\asymp\sqrt d\). When they can contribute, the proposed exponential allowance in tail size can absorb the polynomial growth exhibited by (6). The staircase obstruction consequently identifies why an unrestricted Hall operator norm is too strong, while leaving the normalized character route open.

## Finite defect

There is a general form of this selection mechanism for one step of (1). Suppose \(\lambda/\nu\) is a horizontal \(r\)-strip, and the inserted \(r\) in \(B_rs_\nu\) lands at row \(\ell\), giving a nonzero signed Schur function \(s_\beta\). Put

\[
a_j=\lambda_j-\nu_j,\qquad
A=\sum_{j<\ell}a_j,\qquad
C=\lambda_\ell-\sum_{j\geq\ell}a_j.
\]

Horizontal stripping means \(0\leq a_j\leq\lambda_j-\lambda_{j+1}\), so \(C\geq0\). The exact identities are

\[
\boxed{\qquad
r=\lambda_\ell+A-C,\qquad
d-|\lambda\cap\beta|=\max(\ell-1+A,C).
\qquad}
\tag{10}
\]

Indeed straightening gives \(\beta_j=\nu_j-1\) for \(j<\ell\), \(\beta_\ell=r+\ell-1\), and \(\beta_j=\nu_{j-1}\) for \(j>\ell\). The horizontal-strip inequalities imply \(\beta_j\geq\lambda_j\) below the insertion row. Hence the intersection deficit is

\[
\ell-1+A+\max(\lambda_\ell-r-\ell+1,0)
=\max(\ell-1+A,C).
\]

Thus a character of tail \(t\) can retain this transition only if

\[
\ell-1+A\leq t,\qquad C\leq t.
\tag{11}
\]

The surviving transition removes at most \(t-\ell+1\) boxes above the insertion row and leaves at most \(t\) units of the horizontal-strip capacity below that row unused. In particular, \(\ell\leq t+1\) and \(|r-\lambda_\ell|\leq t\). This gives a finite defect description whose two budgets are independent of total degree. It does not by itself control powers of \(D_u\): intermediate transitions in a multi-step path need not satisfy the endpoint character selection rule.
