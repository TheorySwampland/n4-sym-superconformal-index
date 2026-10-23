# Local coefficient rate of the complete mixed-source pole

Date: 2026-10-23. Batch 36. The canonical polar part of the complete source divisor in [the source-radius theorem](antipodal-source-radius-obstruction-35.md) has an exactly computable local coefficient rate in the original bounded charge variables. The rate is positive on an open region at transverse degree proportional to \(N^2\). Thus this part of the positive second-nome tail cannot be removed by an original-charge cutoff or declared to have zero entropy. This strengthens the earlier [charge upper bound](antipodal-mixed-source-charge-bound-35.md) to a matching local formula.

This is a theorem about one complete source-pole component of the auxiliary \(U(N)\) highest scalar aggregate. It is not a lower bound for the full index or the whole scalar aggregate. Near an angular support facet, the established full-index upper bound forces the complete scalar/source assembly to cancel this component's excess. The argument does not determine whether that cancellation occurs in the same-wall holomorphic source remainder, in lower normal orders, at other scalar walls, or in the remaining contour. The original polynomial filters are not removed to infer a filtered statement.

The [entry](../ENTRY.md) was read in full. The identities and estimates below are new deductions from the complete source residue and await independent review.

## Original charge and exact coefficient

Let \(N=2m\), fix an integer \(a\ge1\), and use the original variables

\[
(x_1,x_2,x_3,y)=(t,u,z,p),\qquad
q=\frac{tuz}{p},\qquad
t_0=-p^{-a},\qquad h=1-p^{2a}t^2.
\tag{1}
\]

The actual highest aggregate \([h^{-m}]I_N^U\), with the two nomes independent before substitution, has the canonical source polar part

\[
\mathscr P_N(p,u,q)
=\frac{C_N(u;p)}{1-qp^{-aN}},\qquad
C_N(u;p)=\frac{u^{L_N}}{2^m m!}
\left[\frac{\theta(u^2;p^2)}{(p^2;p^2)_\infty^2}\right]^m,
\qquad L_N=\frac{aN(N+1)}2.
\tag{2}
\]

This is the complete residue of that physical source divisor, including its incidence. At \(h=0\), put

\[
c_N=a(N+1)+1,\qquad
\widehat{\mathscr P}_N(p,u,z)
=\mathscr P_N(p,u,-p^{-a-1}uz)
=\frac{C_N(u;p)}{1+uzp^{-c_N}}.
\tag{3}
\]

The coefficient completion is the initial geometric source series in \(z\), the unique Laurent series of the theta numerator in \(u\), and the positive \(p\)-series of the reciprocal Pochhammer. For each fixed \(z\)-degree and fixed \(p\)-degree, only finitely many theta vectors contribute. The component alone may have negative \(u\)-powers even though the full physical index does not.

Write \(p_K(n)=[w^n](w;w)_\infty^{-K}\), with \(p_K(n)=0\) for \(n<0\). By the [Jacobi triple product](https://dlmf.nist.gov/17.8),

\[
\widehat{\mathscr P}_N
=\frac1{2^m m!}
\sum_{D\ge0}(-1)^Dz^Du^{L_N+D}p^{-c_ND}
\frac1{(p^2;p^2)_\infty^{3m}}
\sum_{\boldsymbol n\in\mathbb Z^m}
(-1)^{\sum_i n_i}
p^{\sum_i n_i(n_i-1)}u^{2\sum_i n_i}.
\tag{4}
\]

For an integer coefficient label \((b,D,\ell)\), set

\[
s=\frac{b-L_N-D}{2},\qquad
J=\ell+c_ND,\qquad
E(\boldsymbol n)=\sum_{i=1}^m n_i(n_i-1).
\tag{5}
\]

If \(s\notin\mathbb Z\) or \(J\notin2\mathbb Z\), the coefficient vanishes. Otherwise every summand at that fixed coefficient has the same sign \((-1)^{D+s}\), and

\[
\boxed{
\left|[u^bz^Dp^\ell]\widehat{\mathscr P}_N\right|
=\frac1{2^m m!}
\sum_{\substack{\boldsymbol n\in\mathbb Z^m\\ \sum_i n_i=s}}
p_{3m}\!\left(\frac{J-E(\boldsymbol n)}2\right).
}
\tag{6}
\]

Thus no uncontrolled cancellation is discarded in the lower estimate below.

## Fixed-charge lattice minimum

Write \(s=mr+r_0\), with \(r\in\mathbb Z\) and \(0\le r_0<m\). The minimum of \(E\) at total charge \(s\) is attained by \(m-r_0\) entries equal to \(r\) and \(r_0\) entries equal to \(r+1\). It is

\[
E_{\min}(s,m)
=m r(r-1)+2rr_0
=\frac{s^2}{m}-s+r_0\left(1-\frac{r_0}{m}\right).
\tag{7}
\]

This follows by replacing a pair \(n_i,n_j\) with \(n_i-1,n_j+1\) whenever \(n_i-n_j\ge2\), which strictly decreases the sum of squares while preserving its sum. In particular,

\[
E_{\min}(s,m)=s^2/m-s+O(m).
\tag{8}
\]

Every \(n_i(n_i-1)\) is nonnegative and even. Therefore, for \(J\ge0\), the number of theta vectors with \(E\le J\) is at most \((2\sqrt{J}+3)^m\). Let

\[
M=\frac{J-E_{\min}(s,m)}2.
\]

When the parity conditions hold and \(M\ge0\), monotonicity of the colored-partition numbers gives

\[
\frac{p_{3m}(M)}{2^m m!}
\le \left|[u^bz^Dp^\ell]\widehat{\mathscr P}_N\right|
\le \frac{(2\sqrt J+3)^m p_{3m}(M)}{2^m m!}.
\tag{9}
\]

For \(J=O(N^3)\), all factors outside \(p_{3m}(M)\) change the logarithm by only \(O(N\log N)\). If \(M<0\), the coefficient is zero.

## Colored-partition asymptotic

If \(K_N/N\to k>0\) and \(M_N/N^3\to\mu>0\), then

\[
\boxed{
\log p_{K_N}(M_N)
=\pi\sqrt{\frac{2K_NM_N}{3}}+o(N^2).
}
\tag{10}
\]

An elementary two-sided argument suffices in this regime. For \(\tau>0\),

\[
\log p_K(M)
\le \tau M+K\log(e^{-\tau};e^{-\tau})_\infty^{-1}
\le \tau M+\frac{\pi^2K}{6\tau}.
\tag{11}
\]

The last inequality follows by expanding the logarithm and using \((e^{\tau j}-1)^{-1}\le(\tau j)^{-1}\). Optimizing gives the upper side of (10). For the lower side, distribute \(M\) among the \(K\) colors as integers \(M_i\) differing by at most one. Then

\[
p_K(M)\ge\prod_{i=1}^K p(M_i).
\tag{12}
\]

The classical partition asymptotic \(\log p(n)=\pi\sqrt{2n/3}+O(\log n)\), recorded for example in [DLMF §27.14](https://dlmf.nist.gov/27.14), applies uniformly because \(M_i\asymp N^2\). Summing it in (12) gives the lower side of (10), with error \(O(N\log N)\). When \(M_N=o(N^3)\) and \(K_N=O(N)\), the upper estimate instead gives \(\log p_{K_N}(M_N)=o(N^2)\).

## Exact local rate

Consider bounded original charge sequences

\[
\frac{b_N}{N^2}\to b,\qquad
\frac{D_N}{N^2}\to\eta\ge0,\qquad
\frac{\ell_N}{N^2}\to\nu.
\tag{13}
\]

Then

\[
\frac{s_N}{N^2}\to\frac{b-a/2-\eta}{2},\qquad
\frac{J_N}{N^3}\to a\eta,
\qquad
\frac{E_{\min}}{N^3}\to\frac{(b-a/2-\eta)^2}{2}.
\tag{14}
\]

Define

\[
\Delta_a(b,\eta)
=2a\eta-(b-a/2-\eta)^2
=a(b+\eta)-(b-\eta)^2-a^2/4.
\tag{15}
\]

For every parity-compatible sequence with \(\Delta_a(b,\eta)>0\), equations (9)–(10) give

\[
\boxed{
\lim_{N\to\infty\atop N\ {m even}}
\frac1{N^2}\log\left|[u^{b_N}z^{D_N}p^{\ell_N}]
\widehat{\mathscr P}_N\right|
=\frac\pi2\sqrt{\Delta_a(b,\eta)}.
}
\tag{16}
\]

The leading rate is independent of the bounded first-nome coordinate \(\nu\). For \(\Delta_a<0\), the coefficients vanish for all sufficiently large ranks. At \(\Delta_a=0\), their logarithmic rate with one added is zero.

Parity is immaterial for the prescribed local-window observable: changing \(b_N\) and \(\ell_N\) by at most one enforces both conditions in (5). There are only polynomially many coefficient labels in a bounded three-dimensional window. The resulting local absolute coefficient-mass rate, with one added, is therefore exactly

\[
\boxed{
\mathfrak s_a^{\rm pole}(b,\eta,\nu)
=\frac\pi2\sqrt{[\Delta_a(b,\eta)]_+}.
}
\tag{17}
\]

The window limit is taken after the even-rank limit. Equation (17) is equally the lower and upper even-rank local rate. It is not an all-rank lower bound for the original signed index.

For \(b=a/2+\eta\), equation (17) reaches \(\pi\sqrt{a\eta/2}\), exactly matching the earlier unrestricted-flavor upper bound. Consequently that upper bound cannot be improved to zero for a fixed positive transverse density using only the original bounded charge restriction.

For nonnegative \(b,\eta\), one also has \(4b\eta-\Delta_a=(b+\eta-a/2)^2\). Thus \(\mathfrak s_a^{\rm pole}\le\pi\sqrt{b\eta}\), uniformly in the fixed integer depth \(a\). The positive-rate interval is \((\sqrt\eta-\sqrt{a/2})^2<b<(\sqrt\eta+\sqrt{a/2})^2\); in particular it already lies in the nonnegative flavor sector.

## Flavor symmetry in the nonnegative sector

Although (3) treats \(z\) as the source, its coefficients in \(b,D\ge0\) are exactly invariant under interchanging \(u\) and \(z\). This is stronger than the symmetry of (15).

Indeed, \(L_N=m(c_N-1)\). In (6), interchanging \(b,D\) and mapping

\[
n_i\longmapsto n_i'= -n_i-(c_N-1)
\tag{18}
\]

gives

\[
s'=-s-L_N,\qquad
E(\boldsymbol n')=E(\boldsymbol n)+2c_Ns+m c_N(c_N-1).
\tag{19}
\]

Since \(J'=\ell+c_Nb\), it follows that \(J'-E(\boldsymbol n')=J-E(\boldsymbol n)\). Also \(b+s'=D+s\). The map is bijective and preserves the coefficient including its sign. Hence

\[
\boxed{
[u^bz^Dp^\ell]\widehat{\mathscr P}_N
=[u^Dz^bp^\ell]\widehat{\mathscr P}_N
\quad(b,D\ge0).
}
\tag{20}
\]

Equivalently, theta quasi-periodicity gives \(C_N(u;p)=C_N(z;p)\) on the source divisor \(uz=-p^{c_N}\). The difference of the two canonical presentations is holomorphic along that divisor and has no coefficient in the nonnegative \((u,z)\) sector. Thus the positive local rate is not an artifact of choosing which scalar flavor is called the source.

## Scalar extraction and the four-charge map

The isolated highest normal term is \(h^{-m}\widehat{\mathscr P}_N\). Its contribution to minus the scalar residue at \(t=t_0\), at first scalar charge \(k\ge0\), is

\[
\mathscr C_N(k;u,z,p)
=\frac{(-1)^kp^{ak}}2
\frac{(k/2+1)_{m-1}}{(m-1)!}
\widehat{\mathscr P}_N(p,u,z).
\tag{21}
\]

This follows from \(dt/t=-dh/[2(1-h)]\). The rising factorial in (21) is nonzero and its logarithm is \(O(N\log N)\) for \(0\le k\le LN^2\); its reciprocal also costs at most \(e^{O(N\log N)}\). The factor \(p^{ak}\) changes a bounded first-nome label by \(O(N^2)\). Neither affects (17).

The original charge vector of this coefficient is exactly

\[
(a_1,a_2,a_3,a_4)=(k,b,D,\ell).
\tag{22}
\]

In particular, if \(k/N^2\to\kappa\ge0\), the four-charge local rate of (21) is

\[
\mathfrak s_a^{\rm pole}(\kappa,b,\eta,\nu)
=\frac\pi2\sqrt{[\Delta_a(b,\eta)]_+}.
\tag{23}
\]

The physical relation \(q=tuz/p\) generates additional lower normal terms when the full meromorphic index is expanded. Equation (21) specifies only the contribution of its actual highest coefficient after that substitution. It does not neglect those lower terms in an assertion about the complete residue.

## Forced cancellation near the angular facet

Fix \(\eta>0\), set \(b=a/2+\eta\), and choose \(\kappa>\eta\). For a small fixed \(\delta>0\), consider the interior original charge

\[
\alpha_\delta=(\kappa,a/2+\eta,\eta,-\eta+\delta).
\tag{24}
\]

All three scalar coordinates and all three shifted coordinates \(\alpha_i+\alpha_4\) are positive. Under the exact spin-exchange symmetry

\[
T(\alpha_1,\alpha_2,\alpha_3,\alpha_4)
=(\alpha_1+\alpha_4,\alpha_2+\alpha_4,
\alpha_3+\alpha_4,-\alpha_4),
\]

this point becomes

\[
T\alpha_\delta
=(\kappa-\eta+\delta,a/2+\delta,\delta,\eta-\delta).
\tag{25}
\]

It lies in a fixed bounded box at distance \(\delta\) from a scalar support facet. The exact full-index theorem in [Macdonald cycle](macdonald-cycle.md#exact-four-charge-boundary-window), and the physical-series \(SU/U\) transfer in [the abelian chamber note](scalar-abelian-chamber-34.md#transfer-of-the-full-facet-upper-bound), imply an upper bound

\[
s_{+,U}(\alpha_\delta)\le F_L(\delta),\qquad
\lim_{\delta\downarrow0}F_L(\delta)=0.
\tag{26}
\]

The box size \(L\) is fixed before \(\delta\) is reduced. In contrast, (23) gives

\[
\mathfrak s_a^{\rm pole}(\alpha_\delta)
=\pi\sqrt{a\eta/2}>0,
\tag{27}
\]

independently of \(\delta\). Choose a sufficiently small **fixed** \(\delta\) so that (26) is strictly below (27), and only then take rank to infinity. The complete physical assembly must cancel the excess of (21) in these original bounded charge windows. The conclusion uses the proven full-index upper bound, not the gravitational conjecture.

Only the full physical indices are compared under the abelian factor. No isolated \(U(N)\) residue is divided by an abelian value on an exterior flavor annulus to claim an \(SU(N)\) coefficient theorem. Likewise, (26) does not bound the whole highest scalar aggregate, so it cannot locate the cancellation specifically in the holomorphic source remainder of (2).

## Consequence for the transverse band

The separate [finite-band theorem](macdonald-finite-transverse-band-36.md) controls the complete unfiltered scalar principal part for \(D_N=o(N/\log N)\). The present result shows that the canonical complete source pole has positive coefficient entropy at \(D_N\asymp N^2\), even though the final first-nome charge remains \(O(N^2)\). Its compensating theta/partition energy is \(O(N^3)\), precisely balancing the negative first-nome exponent \(-c_ND_N\) in (4).

The [complete-residue support witness](macdonald-transverse-charge-support-36.md) independently proves that a bounded original charge box actually contains nonzero complete wall-residue coefficients at transverse degree proportional to \(N^2\). Together, the results rule out closing the positive-second-nome problem by a degree cutoff alone. A proof for the entire source, particularly with the prescribed filters of degree proportional to \(N^2\), still needs the signed contraction of the complete aggregate and its remaining scalar assembly.
