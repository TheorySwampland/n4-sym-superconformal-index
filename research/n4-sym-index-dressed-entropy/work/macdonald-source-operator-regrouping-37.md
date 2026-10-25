# Complete source regrouping in occupation degree

Date: 2026-10-25. Batch 37. The physical source admits an exact finite regrouping at each transverse degree inside the **complete** antipodal current. At transverse degree \(D\), only occupation modes \(n\le D\) are marked, their total marked weight is at most \(D\), and an original second-scalar coefficient of degree \(b\) only uses homogeneous trace degrees \(b-D\le d\le b+D\). This statement includes the nilpotent part of the current. It does not truncate that part using the one-flavor eigenvalue band.

On a bounded range \(d=O(N^2)\), the complete diagonal source multiplier has additional coefficient pressure \(O(\eta\log(1/\eta))\) through \(D\le\eta N^2\). This estimate does not require a representation by paired gauge configurations and remains valid on the full normal disk used to extract every scalar Laurent order. A sufficient remaining hypothesis is a degree-truncated absolute occupation-diagonal bound for the complete current, defined below. The known bound for its signed one-flavor trace does not establish this stronger hypothesis; no such current bound is claimed here.

The [entry](../ENTRY.md) and [original question](../input/81-n4-sym-index-dressed-entropy.md) were read in full. The style-markdown skill is used for this note. Inputs are the [occupation trace](macdonald-ward.md#exact-occupation-trace), [complete source operator](macdonald-complete-source-nilpotent-trace-35.md), and [universal insertion denominator](macdonald-universal-insertion-denominator-34.md). The finite-degree source regrouping and its pressure estimate below are new deductions and await independent review.

The accompanying [exact finite algebra script](macdonald-source-operator-regrouping-37.py) and [output](macdonald-source-operator-regrouping-37.json) check the source ratio, marked expansion, and trace-degree band for all 272 partitions through homogeneous degree 12 and transverse degree 6, as well as the rank-two marked identity below. They do not test or assume the unresolved current norm.

## Complete filtered current

Fix \(a\ge1\), let \(m=\lfloor N/2\rfloor\), and put

\[
t=-p^{-a}s,\qquad s=(1-h)^{1/2},\qquad u=p^av,\qquad q=tuz/p.
\tag{1}
\]

Let \(F_N(Z)\) be a fixed symmetric common-rotation-invariant Laurent polynomial. In particular, \(F_N\) may be either original binomial filter with its prescribed degree, threshold, and normalization; these data are not changed. Write

\[
\chi_n=\frac{1-p^n}{1-t^n},\qquad
z_\lambda=\prod_{n\ge1}n^{m_n(\lambda)}m_n(\lambda)!,
\qquad
\chi_\lambda=\prod_{n\ge1}\chi_n^{m_n(\lambda)}.
\]

For every partition \(\lambda\), define the complete diagonal moment

\[
\boxed{
k^F_{N,\lambda}(h;p)=
\frac{h^m\mathcal M_N^U[F_Np_\lambda(Z)p_\lambda(Z^{-1})](t;p)}
{z_\lambda\chi_\lambda(p,t)}.
}
\tag{2}
\]

The axis functional \(\mathcal M_N^U\) in (2) is the physical continuation of the original inside integral. Thus (2) includes every crossed contour contribution and their incidence. The universal insertion theorem makes its numerator holomorphic at \(h=0\); the stable factors \(\chi_n\) are holomorphic and nonzero there. Consequently (2) is holomorphic for each fixed \(N,\lambda\). At fixed \(N\), the disk may be chosen to avoid the finitely many other scalar-wall factors in the universal denominator. The norm statement below explicitly assumes existence in its inherited coefficient completion on the stated disk.

The physical virtual alphabet is

\[
B_n=\frac{u^n+z^n-(uz)^n-q^n}{1-q^n}
=u^n+\frac{z^n(1-u^n)(1-(tu/p)^n)}{1-q^n}.
\tag{3}
\]

Expanding the complete source in power sums gives the exact identity

\[
\boxed{
h^m I_N^U[F_N]
=\sum_\lambda k^F_{N,\lambda}(h;p)\prod_{n\ge1}B_n^{m_n(\lambda)}.
}
\tag{4}
\]

Indeed the source is
\(\exp(\sum_n B_n p_n(Z)p_n(Z^{-1})/(n\chi_n))\), so its occupation coefficient is exactly \((z_\lambda\chi_\lambda)^{-1}\). Equality is coefficientwise in the original scalar variables and first holds in the original chamber. Formula (2), rather than an individual Macdonald eigenvalue, performs the required scalar continuation. For \(F_N=1\), (2) is the power-sum diagonal entry of the complete operator \(\mathsf K_N[d](h)=h^mH_N\mathsf P_N|_{\Lambda_d}\).

## Marked occupation formula

Let \(\mathsf N_n p_\lambda=m_n(\lambda)p_\lambda\), and set \(\kappa=t/p\). The diagonal multiplier can be written

\[
\Gamma_B=u^{\mathsf L}\prod_{n\ge1}(1+\delta_n)^{\mathsf N_n},
\qquad
\delta_n=\frac{(z/u)^n(1-u^n)(1-\kappa^nu^n)}{1-(\kappa uz)^n},
\tag{5}
\]

where \(\mathsf Lp_\lambda=|\lambda|p_\lambda\). The inverse powers of \(u\) in (5) are genuine and must be retained in coefficient estimates. On each homogeneous space, the binomial expansion terminates:

\[
\prod_n(1+\delta_n)^{\mathsf N_n}
=\sum_{\boldsymbol k\ge0}
\prod_n\binom{\mathsf N_n}{k_n}\delta_n^{k_n}.
\tag{6}
\]

Write \(S=\sum_n nk_n\). Every selected \(\delta_n\) starts at transverse degree \(n\), so a coefficient of \(z^D\) in (6) has

\[
S\le D,\qquad k_n=0\quad(n>D).
\tag{7}
\]

This is a bound on marked occupation, not on the number of unmarked quanta.

For an equivalent formula without inverse thermal powers, define the signed marked trace

\[
\mathcal T^F_{N,\boldsymbol k}(u;h,p)
=\sum_{d\ge S}u^{d-S}
\sum_{\lambda\vdash d}k^F_{N,\lambda}(h;p)
\prod_n\binom{m_n(\lambda)}{k_n}.
\tag{8}
\]

Then (4) becomes

\[
\boxed{
h^mI_N^U[F_N]
=\sum_{\boldsymbol k\ge0}
\mathcal T^F_{N,\boldsymbol k}(u;h,p)
\prod_n
\left[
\frac{z^n(1-u^n)(1-\kappa^nu^n)}{1-(\kappa uz)^n}
\right]^{k_n}.
}
\tag{9}
\]

In particular \(\mathcal T^F_{N,\boldsymbol0}\) is the complete one-flavor trace, and all signed sums in (8) are performed before taking any norm. For the unfiltered current, (8) also equals the complete moment with the insertion \(\prod_n X_n^{k_n}/(k_n!n^{k_n}\chi_n^{k_n})\) in the one-flavor source, where \(X_n=p_n(Z)p_n(Z^{-1})\). This follows by differentiating the source exponential with respect to independent variables added to its \(B_n\).

## Exact trace-degree band

For a term in (6), expand each denominator in its inherited nonnegative \(z\)-series. Let \(R\) be the total weighted denominator occupation. Its transverse degree is

\[
D=S+R.
\]

Before selecting numerator terms, its scalar degree is \(d-S+R=d+D-2S\). The product \(\prod_n(1-u^n)^{k_n}(1-\kappa^nu^n)^{k_n}\) adds a degree between zero and \(2S\). Therefore every monomial of original second-scalar degree \(b\) satisfies

\[
d+D-2S\le b\le d+D.
\]

Using \(S\le D\) proves

\[
\boxed{b-D\le d\le b+D.}
\tag{10}
\]

The lower endpoint can be replaced by zero. Thus a bounded original scalar window \(0\le b\le LN^2\), \(0\le D\le\eta N^2\) only probes \(d\le(L+\eta)N^2\). Equation (10) does not imply that the physical transverse degree is submacroscopic, nor that the nilpotent part of the complete operator vanishes. It replaces an infinite trace by a finite trace only after fixing the actual scalar window.

## Source pressure on the complete normal disk

Fix \(\beta>0\), set

\[
\rho=e^{-\beta/(N+1)},\qquad
\epsilon=c/(N+1)^2,
\tag{11}
\]

and use the coefficient norm in \(p,v\) with both radii \(\rho\), together with transverse radius \(R\). The normal variable is kept analytic on \(|h|\le\epsilon\). In the adapted chart,

\[
\|u^{-n}\|=\rho^{-(a+1)n},\qquad
\|\kappa u\|=|s|,
\qquad
\|q\|=|s|R,
\tag{12}
\]

because \(\kappa u=-sv/p\). Consequently, for a fixed \(R_0<1/4\), all \(0<R\le R_0\), and sufficiently large \(N\),

\[
\|\delta_n\|_{\rho,R}
\le
\frac{2\rho^{-(a+1)n}(1+|s|^n)R^n}
{1-|s|^nR^n}
\le C_{a,\beta}r_N^n,
\qquad
r_N=R e^{C_{a,\beta}/N}<1/2.
\tag{13}
\]

For \(\lambda\vdash d\), the diagonal ratio in (5) therefore obeys

\[
\begin{aligned}
\left\|u^{-d}\prod_n B_n^{m_n(\lambda)}\right\|_{\rho,R}
&\le\prod_n(1+\|\delta_n\|_{\rho,R})^{m_n(\lambda)}\\
&\le\exp\!\left(C\sum_n m_n(\lambda)r_N^n\right)
\le\exp(CdR).
\end{aligned}
\tag{14}
\]

The last inequality uses \(\sum_n m_n(\lambda)\le d\), and is uniform over every occupation partition of the same degree. It does not introduce \(N^{2D}\), \(D!\), or a separate cost per source quantum. In particular, for \(d\le L'N^2\), Cauchy coefficient extraction with \(R\) proportional to \(\eta\) gives

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\left(
1+\sum_{D\le\eta N^2}
\sup_{\lambda\vdash d,\ d\le L'N^2}
\left\|[z^D]u^{-d}\prod_nB_n^{m_n(\lambda)}\right\|_\rho
\right)
\le C_{L'}\eta+\eta\log\frac{C_{L'}}\eta.
}
\tag{15}
\]

The constants depend on the fixed \(a,\beta,R_0,L'\), and the right side tends to zero with \(\eta\). The sum over \(D\) adds only a polynomial factor. The statement includes the negative scalar and nome powers in (5) through (12).

## A sufficient completed-current norm

Let \(\|\cdot\|_{p,\rho}\) mean the inherited Laurent coefficient norm in the first nome only. Define

\[
\boxed{
\mathfrak A^F_{N,L'}
=\sup_{|h|\le\epsilon}
\sum_{0\le d\le L'N^2}\rho^{(a+1)d}
\sum_{\lambda\vdash d}
\|k^F_{N,\lambda}(h;p)\|_{p,\rho}.
}
\tag{16}
\]

If an entry does not belong to this coefficient completion, set the right side to infinity. Equation (16) is a norm of complete physical moments and contains all normal orders. It is stronger than a bound for their signed sum \(\sum_\lambda k^F_{N,\lambda}u^{|\lambda|}\).

Combining (10), (14), and (16) gives the finite-window estimate

\[
\sum_{D\le\eta N^2}
\left\|\operatorname{pr}_{0\le b\le LN^2}
[z^D]h^mI_N^U[F_N]\right\|_\rho
\le
(1+\eta N^2)\,
\mathfrak A^F_{N,L+\eta}
\exp\!\left[N^2\left(C_L\eta+\eta\log\frac{C_L}\eta\right)\right]
\tag{17}
\]

for small fixed \(\eta>0\), after harmless changes in constants. The projection is onto the original \(u\)-degree, which is also the \(v\)-degree. No filter coefficient or filter degree is absorbed into the source estimate: the unchanged \(F_N\) appears in (2) and (16).

For a scalar charge \(k=O(N^2)\), its complete wall residue is

\[
-\frac{(-1)^kp^{ak}}2
[h^{m-1}](1-h)^{-k/2-1}
\bigl(h^mI_N^U[F_N]\bigr).
\tag{18}
\]

On (11), the scalar factor \((1-h)^{-k/2-1}\) is bounded by \(e^{O(1)}\), and Cauchy extraction costs \(\epsilon^{-(m-1)}=e^{O(N\log N)}\). Removing the coefficient weights in any bounded original \((k,b,D,\ell)\) box costs \(e^{O(N)}\). Thus a hypothetical estimate

\[
\log(1+\mathfrak A^F_{N,L'})=o(N^2)
\tag{19}
\]

would imply a vanishing near-face upper pressure for the complete filtered scalar residue, with the additional cost in (15). This implication includes every lower normal derivative through (18). The note proves the implication, not hypothesis (19).

The signed marked traces (8) offer a weaker alternative to (19): they can be estimated only after the sums over \(\lambda\) have been completed. Such an estimate could preserve cancellations that the absolute diagonal norm (16) discards. The present result makes the exact mode and degree range of that alternative explicit.

The companion [original-filter obstruction](macdonald-filter-normal-order-obstruction-37.md) proves that the unchanged quadratic-degree binomial filter cannot instead be pulled outside the current and bounded by a subquadratic occupation-multiplier norm. On admissible nome phases that multiplier already grows as \(\exp\{K_N\log N+O(N^2)\}\) at \(z=0\). Its reciprocal occupation normalization can cancel this growth exactly, so the filter remains inside the moments in (2), as required here.

## A nilpotent marked witness

At \(N=2,a=1,h=0\), the known complete source coefficient is

\[
[z]\mathcal T_2^U
=-\frac{p^2}{2(1-p^2)}
(1-u^2)(1-u^2/p^2)(1-u^2/p^4).
\]

Since the unique degree-one marking has multiplier \(z(1-u)(1+u/p^2)\), formula (9) gives

\[
\boxed{
\mathcal T_{2,(k_1=1)}(u)
=-\frac{p^2}{2(1-p^2)}
(1+u)(1-u^2/p^2)(1-u/p^2).
}
\tag{20}
\]

Its coefficient of \(u^4\), which belongs to homogeneous trace degree \(d=5\), is

\[
-\frac1{2p^2(1-p^2)}\ne0.
\tag{21}
\]

The unmarked trace has degree at most four, and \(\mathsf K_2[5]\) is nilpotent. Thus even the first marked signed trace is not obtained by retaining only the nonzero limiting eigenvalues. Equations (20)–(21) are compatible with the exact degree band (10), and show why a bound on the unmarked trace cannot be substituted for a bound on (8) or (16).

## Source cancellation and the original group

The [ramified source-pole family](antipodal-ramified-source-assembly-36.md) has positive quadratic-rank entropy already at transverse degree zero, while its completed highest aggregate has subquadratic coefficient mass there. Formula (4) includes that family and its compensating remainder in each complete moment (2). None of the estimates in this note is an absolute sum of those separate polar pieces. Nonetheless (16) can discard further occupation cancellation, and its validity at subquadratic size is a separate unresolved issue.

For the original \(SU(N)\) index, start in the specified chamber \(|t|,|u|,|z|,|p|,|tuz/p|<1\), or the positive physical grading. The identity with the auxiliary \(U(N)\) moment is

\[
I_N^{SU}[F_N]=I_N^U[F_N]/I_1^U
\tag{22}
\]

with the **complete physical** abelian index, before any continuation or coefficient extraction. Equivalently, construct (2) with \(\mathcal M_N^{SU}\) and multiply (4) by

\[
\Omega\!\left[-\frac{1-t}{1-p}B\right],
\tag{23}
\]

because the physical \(SU(N)\) source uses \(p_np_{-n}-1\). Equations (22)–(23) specify the exact group correction; dividing only by the axis abelian factor is incorrect. The inherited Laurent completion after (1) must be justified for that complete correction before an \(SU(N)\) coefficient bound is inferred. No isolated exterior \(U(N)\) current is transferred to the original \(SU(N)\) chamber here, and the entropy proposition remains open.
