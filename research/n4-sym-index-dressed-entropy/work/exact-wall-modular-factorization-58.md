# Exact-wall modular factorization of the complete period

At the commensurate wall below, the complete physical pair admits an exact modular factorization into the gravitational cubic, a Cauchy pair with positive real nome, and a nonconstant degree-66 elliptic interaction. Consequently the full finite-rank index equals the gravitational exponential times an explicit signed period on the original cycle. This is an identity, not a proof that the residual period has zero pressure. The transformed Cauchy factor has an on-cycle pole canceled by the interaction, so its tiny nome does not justify a separate free-Fermi evaluation.

This note uses the full vector and all three chiral factors. It complements [the finite theta interaction](exact-wall-theta-interaction-58.md), [the exact original-cycle residue decomposition](exact-wall-original-period-58.md), and [the commensurate period analysis](full-source-commensurate-period-58.md). No pure-mode truncation, finite-rank index integration, or contour replacement is made.

## Exact wall and dual parameter

Use additive fugacities

\[
\sigma=\frac{-33+4i\sqrt{17}}{2722},\qquad
\tau=50\sigma+\frac12,\qquad
\Delta=17\sigma+\frac12=\tau-33\sigma.
\tag{1}
\]

Thus \(3\Delta=\sigma+\tau+1\). With \(p=e^{2\pi i\sigma}\), \(q=e^{2\pi i\tau}\), and all \(x_j=e^{2\pi i\Delta}\),

\[
q=-p^{50},\qquad x_j=-p^{17},\qquad
|x_j|=e^{-c_{\mathrm w}},\quad
c_{\mathrm w}=\frac{68\sqrt{17}\pi}{1361}.
\tag{2}
\]

The canonical origin and exact gravitational core at this wall scale are derived in [the gravitational chiral-wall note](gravitational-canonical-chiral-wall-58.md). This \(c_{\mathrm w}\) is distinct from the gravitational zero-pressure threshold \(c_*\).

The elementary arithmetic behind the modular reduction is

\[
-\frac1\sigma=66+8i\sqrt{17},\qquad
\frac\tau\sigma=17-4i\sqrt{17},\qquad
a:=\frac\sigma\tau=\frac1{33}+\frac{4i}{33\sqrt{17}},\qquad
-\frac1\tau=100a-2.
\tag{3}
\]

Define

\[
r=e^{2\pi ia},\qquad t=e^{-8\pi\sqrt{17}},\qquad
r^{33}=e^{-8\pi/\sqrt{17}},\qquad r^{1122}=t^2.
\tag{4}
\]

Both \(|r|<1\) and \(0<t<1\). Numerically \(t\simeq9.91419\times10^{-46}\); it is fixed as \(N\to\infty\).

For \(\theta(z;v)=(z;v)_\infty(v/z;v)_\infty\), set

\[
S_t(V)=
\frac{\theta(V;t^2)\theta(1/V;t^2)}
{\theta(tV;t^2)\theta(t/V;t^2)}
=-V^{-1}\frac{\theta(V;t^2)^2}{\theta(tV;t^2)^2},
\tag{5}
\]

and

\[
H_r(Z)=
\frac{\displaystyle\prod_{k=34}^{66}
\theta(r^kZ;r^{100})\theta(r^k/Z;r^{100})}
{\displaystyle\prod_{k=1}^{33}
\theta(r^kZ;r^{100})\theta(r^k/Z;r^{100})}.
\tag{6}
\]

The numerator and denominator of \(H_r\) each have degree 66 on \(\mathbb C^*/r^{100\mathbb Z}\), with no common divisor. In particular \(H_r\) is nonconstant.

## Complete pair identity

Write the original complete unordered-root pair as

\[
W(u)=
\frac{[\Gamma(\Delta+u;\sigma,\tau)
\Gamma(\Delta-u;\sigma,\tau)]^3}
{\Gamma(u;\sigma,\tau)\Gamma(-u;\sigma,\tau)},
\qquad
\Phi=-\frac{\pi i\Delta^3}{\sigma\tau}.
\tag{7}
\]

Here additive gamma notation means the ordinary multiplicative elliptic gamma at exponentiated arguments. The exact meromorphic identity is

\[
\boxed{
W(u)=e^{2\Phi}
H_r\!\left(e^{2\pi iu/\tau}\right)
S_t\!\left(e^{2\pi iu/\sigma}\right).
}
\tag{8}
\]

Its scalar has

\[
\Phi=
\frac{16352\pi\sqrt{17}}{23137}
+i\frac{8576\pi}{1361},\qquad
\Re\Phi=9.1545745408447594673\ldots.
\tag{9}
\]

Equation (8) includes every factor depending on \(N^2\); none has been absorbed into an unspecified normalization.

### Modular derivation

Use the Felder–Varchenko modular identity in the convention of [Narukawa, equation (1)](https://arxiv.org/pdf/math/0306164#page=2), with the two original nomes exchanged:

\[
\Gamma(z;\sigma,\tau)=e^{-\pi iQ(z;\sigma,\tau)}
\frac{\Gamma(z/\tau;\sigma/\tau,-1/\tau)}
{\Gamma((z-\tau)/\sigma;-\tau/\sigma,-1/\sigma)},
\tag{10}
\]

where

\[
Q(z;\sigma,\tau)=
\frac{z^3}{3\sigma\tau}
-\frac{\sigma+\tau-1}{2\sigma\tau}z^2
+\frac{\sigma^2+\tau^2+3\sigma\tau-3\sigma-3\tau+1}{6\sigma\tau}z
+\frac{(\sigma+\tau-1)(\sigma+\tau-\sigma\tau)}{12\sigma\tau}.
\tag{11}
\]

All transformed nomes in (10) have modulus below one at (1). Choose the equivalent additive flavor lifts

\[
(\delta_1,\delta_2,\delta_3)
=(\Delta-1,\Delta-1,\Delta),\qquad
\sum_j\delta_j=\sigma+\tau-1.
\tag{12}
\]

Integer shifts do not change the original gamma factors. Direct substitution in (11) gives the holonomy-independent polynomial identity

\[
\sum_{j=1}^3[Q(\delta_j+u)+Q(\delta_j-u)]
-Q(u)-Q(-u)
=\frac{2\Delta(\Delta-1)^2}{\sigma\tau}.
\tag{13}
\]

The terms proportional to \(u^2\) cancel because of (12). This cancellation would be lost if the three equal lifts \(\Delta\) were used without their accompanying theta shifts.

The numerator gamma sector in (10) has nomes \((r,r^{100})\) and flavors \((r^{67},r^{67},r^{-33})\), since

\[
\frac{\Delta-1}{\tau}=67a-1,
\qquad \frac\Delta\tau=1-33a.
\tag{14}
\]

Let \(\Gamma_A\) denote gamma with these two nomes. Reflection and consecutive \(r\)-shifts give

\[
\Gamma_A(r^{67}Z)\Gamma_A(r^{67}/Z)
=\prod_{k=34}^{66}\theta(r^kZ;r^{100}),
\]
\[
\Gamma_A(r^{-33}Z)\Gamma_A(r^{-33}/Z)
=\left[\prod_{k=-33}^{133}\theta(r^kZ;r^{100})\right]^{-1}.
\tag{15}
\]

The vector pair is \(-Z^{-1}\theta(Z;r)\theta(Z;r^{100})\). To track the constant, use

\[
\prod_{k=-33}^{133}\theta(r^kZ;r^{100})
=-r^{-1122}Z^{-1}\theta(Z;r)
\prod_{k=0}^{33}\theta(r^kZ;r^{100})
\prod_{k=67}^{99}\theta(r^kZ;r^{100}).
\tag{16}
\]

The resulting complete numerator-sector pair is exactly \(r^{1122}H_r(Z)=t^2H_r(Z)\). Pairing \(k\) with \(100-k\) proves the symmetric expression (6).

The denominator gamma sector in (10) has nomes \((t,t^2)\). If \(V=e^{2\pi iu/\sigma}\), its combined pair contribution is

\[
\frac{\Gamma_B(tV)\Gamma_B(t/V)}
{[\Gamma_B(t^2V)\Gamma_B(t^2/V)]^2
\Gamma_B(V)\Gamma_B(1/V)}
=S_t(V).
\tag{17}
\]

This follows by applying the \(t\)- and \(t^2\)-shift equations and gamma reflection; it keeps the vector sector. Finally,

\[
\frac{\Delta(1-2\Delta)}{\sigma\tau}=8i\sqrt{17},
\qquad
t^2e^{-2\pi i\Delta(\Delta-1)^2/(\sigma\tau)}
=e^{-2\pi i\Delta^3/(\sigma\tau)}.
\tag{18}
\]

Equations (13), (16), (17), and (18) prove (8).

## Original cycle and finite-rank normalization

The exact Cartan factor is

\[
C=(p;p)_\infty(q;q)_\infty\Gamma(-p^{17};p,q)^3
=\frac{(p;p)_\infty^4}
{(q;q)_\infty^2\displaystyle\prod_{k=1}^{33}\theta(p^k;q)^3}.
\tag{19}
\]

For example, \(\Gamma(p;p,q)=(q;q)_\infty/(p;p)_\infty\), and reflection reduces \(\Gamma(-p^{17})\) to \(\Gamma(p^{34})^{-1}\), proving the second expression. No factor in (19) vanishes at (1).

The physical singlet-removed index is

\[
\mathcal I_{SU(N)}=
\frac{C^{N-1}}{N!}
\int_{[0,1]^N}
\prod_{i<j}W(u_i-u_j)\,du_1\cdots du_N.
\tag{20}
\]

The common \(U(1)\) integral is one because the integrand depends only on differences. Thus using \(N\) variables in (20) preserves the \(SU(N)\) normalization. Define the explicit residual period

\[
\mathcal J_N=
\frac{(Ce^{-\Phi})^{N-1}}{N!}
\int_{[0,1]^N}
\prod_{i<j}
H_r\!\left(e^{2\pi i(u_i-u_j)/\tau}\right)
S_t\!\left(e^{2\pi i(u_i-u_j)/\sigma}\right)
\,du_1\cdots du_N.
\tag{21}
\]

The product in (21) is interpreted through its removable cancellations, equivalently by (8). Then every finite rank satisfies

\[
\boxed{\mathcal I_{SU(N)}=e^{(N^2-1)\Phi}\mathcal J_N.}
\tag{22}
\]

In particular, at nonzero values,

\[
\frac1{N^2}\log|\mathcal I_{SU(N)}|
=\left(1-\frac1{N^2}\right)\Re\Phi
+\frac1{N^2}\log|\mathcal J_N|.
\tag{23}
\]

The equality also holds in the extended sense at zeros. Establishing zero pressure for \(\mathcal J_N\), or a strictly positive or negative correction, remains an analytic problem about the full signed period. The exact extraction of \(\Phi\) does not establish any of those alternatives.

### Canceled pole on the integration cycle

No contour deformation was used in (20)–(22). For a real pair difference \(u\in[0,1]\), the two transformed additive variables follow

\[
\frac u\sigma=(-66-8i\sqrt{17})u,
\qquad
\frac u\tau=(2-100a)u.
\tag{24}
\]

They are correlated complex paths, not two independent unit circles. In particular \(|V|=t^{-2u}\), so the smallness of \(t\) does not put \(tV\) uniformly inside a small disk.

At the actual real-cycle point \(u=1/2\),

\[
V=t^{-1},\qquad Z=r^{-50}.
\tag{25}
\]

Both denominator factors in (5) vanish simply there, giving \(S_t\) a double pole. In (6), precisely the two numerator factors with \(k=50\) vanish simply, giving \(H_r\) a double zero. Its denominator is nonzero. These zeros cancel the Cauchy pole, and the complete \(W(1/2)\) is finite and nonzero, as its original theta formula also shows.

Consequently the Cauchy factor alone is not an integrable replacement on this original cycle. A usual unit-circle Cauchy evaluation would use \(u\in\sigma[0,1]\), which is a different path and does not separately close the interaction. The exact identity supplies no permission to change to it or omit the interaction. Any deformation must account for the complete divisor described in [the theta interaction note](exact-wall-theta-interaction-58.md).

## Verification and scope

The derivation is algebraic. The accompanying [light diagnostic script](exact-wall-modular-factorization-58.py) compares the original complete theta pair with (8), at 90 decimal digits, at five nondivisor points: four real points, including both sides of the canceled pole, and one nonreal point. The [saved diagnostic](exact-wall-modular-factorization-58.json) has maximum relative discrepancy below \(4.1\times10^{-88}\). It also checks both scalar identities in (4) and (18). These are ordinary arbitrary-precision checks, not interval certificates or rank asymptotics.

At this wall the gravitational cubic becomes an exact factor of the full original finite-rank period. The unresolved object is now the explicit \(\mathcal J_N\) in (21), with its degree-66 interaction, correlated paths, and canceled poles. No all-rank lower bound, phase-norm upper bound, or conclusion about the original coefficient-window claim follows without controlling that residual period.
