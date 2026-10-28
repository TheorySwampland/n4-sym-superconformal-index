# Compact local reduction and order-two mode

Date: 2026-10-28. Twelfth analytic batch. Status: new quantitative local reduction, awaiting independent review. The hard determinant estimate is supplied by [the compact symbol theorem](compact-bethe-symbol.md). The complete soft residue is not bounded here. No numerical scan or unchanged-proof review was used.

This companion derives two consequences of compact quotient geometry. Every order-two character has an explicit polynomial lower bound, and the full local Bethe system can be reduced analytically to the actual polylogarithmic soft subspace with a controlled hard residue density. Neither result estimates the final soft current or assigns its original-cycle incidence.

## Geometry and pole clearance

Use the exact physical family and notation of the compact symbol theorem. Write

\[
L_0=\mathbb Z+\tau_Q\mathbb Z,\qquad
L_H=L_0+H=\omega(\mathbb Z+\sigma\mathbb Z),\qquad
\sigma\in K,
\]

where $K$ is a fixed compact subset of the standard modular fundamental region. Put $T=144Q$. Then

\[
|\omega|\asymp_K N^{-1/2},\qquad
\operatorname{sys}(L_H)\ge c_KN^{-1/2}.
\tag{1}
\]

The quotient image of $\alpha_Q$ is a nonzero $T$-torsion point whose order is divisible by $Q$. The same is true of $2\alpha_Q$ for $Q>2$. Consequently

\[
\operatorname{dist}(\alpha_Q,L_H),\quad
\operatorname{dist}(2\alpha_Q,L_H)
\ge\frac{c_K}{T\sqrt N}.
\tag{2}
\]

Indeed, multiplication by $T$ takes each of these points into $L_H$, and a nonzero vector of the scaled lattice $T^{-1}L_H$ has length at least $\operatorname{sys}(L_H)/T$. Since every $h\in H$ lies in $L_H$ modulo $L_0$, (2) bounds all shifted arguments $h\pm\alpha_Q$ and $h\pm2\alpha_Q$ away from the original theta divisors. Every nonzero pair difference $h\in H$ is at least $c_K/\sqrt N$ from the vector divisor.

On the physical bounded nome strip, convergent theta and gamma products therefore give, throughout a sufficiently small coordinate neighborhood,

\[
\left|\partial_t^j\log R(e^{2\pi it})\right|
\le C_{K,j}(T\sqrt N)^j,\qquad j\ge1,
\tag{3}
\]

and a gamma logarithmic derivative bound $C_KT\sqrt N$ per pair. If the gauge coordinates move by at most $\rho\le c_K/(T\sqrt N)$, the full numerator is holomorphic and nonzero and obeys

\[
\sup_{\|x\|_\infty\le\rho}
\left|\log\left|\frac{\mathcal Z(u_H+x)}{\mathcal Z(u_H)}\right|\right|
\le C_KN^2T\sqrt N\,\rho.
\tag{4}
\]

In particular, $\rho=c_K/(T\sqrt N\log(N+e))$ gives an $O_K(N^2/\log N)$ action variation. This improves the all-label spatial radius by a factor of order $\sqrt N$ in the compact region.

## Complete order-two lower bound

Suppose $\chi$ has order two, and let $K_\chi=\ker\chi$. The intermediate torus

\[
E_0=\mathbb C/(L_0+K_\chi)
\]

is a degree-two cover of $E_\tau/H$. Its reduced shape belongs to a compact set depending only on $K$, and its period scale is comparable to $N^{-1/2}$. The complete character sum descends to the order-two quotient, with the original differential retained.

The exact order-two formula in [the Kronecker companion](kronecker-standard-spectrum.md) has pole degree five. Its entire zero divisor consists of the origin with multiplicity three and the two regular nonzero half-periods with multiplicity one. Its nonzero pole residues are absolute constants in the original differential. On the normalized intermediate torus, compact Green factorization therefore supplies a uniform nonzero prefactor, with all zero and pole locations confined to fixed-order torsion.

The image of $\alpha_Q$ is still $T$-torsion with order divisible by $Q$, because the quotient kernel has order dividing $N$ and $Q\nmid N$. It is separated from every zero in that divisor by $c_K/T$. The Green lower bound, followed by restoration of the differential scale, proves

\[
\boxed{
|\Lambda_\chi(\tau_Q,\alpha_Q)|
\ge c_K\sqrt N\,T^{-5}
\ge c'_K\sqrt N\,Q^{-5}
\quad\text{if }\operatorname{ord}\chi=2.}
\tag{5}
\]

Thus order-two modes never belong to the intrinsic soft set of the compact symbol theorem for sufficiently large $N$. There are at most three such nontrivial characters, but (5) is a lower bound for their actual full eigenvalues, including all winding and alias terms.

## Logarithmic Bethe coordinate

Let $V=\{x\in\mathbb C^N:\sum_i x_i=0\}$, equipped with its Euclidean norm. Near a standard configuration choose the logarithms of the actual Bethe multipliers so that they vanish there. The reciprocal pair identity $R(z^{-1})=R(z)^{-1}$ makes the sum of the logarithmic rows zero. Thus the local map can be written as a holomorphic map

\[
G:V\longrightarrow V,\qquad G(0)=0,
\tag{6}
\]

with $G_i$ equal to the appropriately normalized sum of the pair logarithms. Multiplication by the fixed factor $2\pi i$ only changes the constants below. Its derivative is the exact convolution Laplacian, diagonal in the unitary character basis, with eigenvalues $\Lambda_\chi$ for $\chi\ne1$.

This logarithmic map is locally equivalent to the actual equations $F_i=1-A_i$. The analytic change is $1-e^w=-w(1+O(w))$, whose quotient by $w$ is a nonvanishing unit at the origin. The usual elimination of the common multiplier and the choice of an orthonormal coordinate on $V$ introduce only fixed linear coordinate factors. The exact standard normalization remains $\mathcal B_H=(-1)^{N-1}\mathcal Z_H/\prod_{\chi\ne1}\Lambda_\chi$; no rank power is reassigned to the gamma numerator.

For a sufficiently small ball contained in (2), (3) implies the uniform bilinear bound

\[
\|D^2G(x)[v,w]\|_2
\le M_N\|v\|_2\|w\|_2,
\qquad M_N=C_KT^2N^2.
\tag{7}
\]

For example each second derivative is a sum of terms
$g''(h_{ij}+x_i-x_j)(v_i-v_j)(w_i-w_j)$, with $|g''|\le C_KT^2N$. Expanding the four products, or using Cauchy–Schwarz followed by the zero-sum condition, gives (7).

## Hard elimination

Take the intrinsic soft set $\mathcal S_H$ from the compact symbol theorem, and let $V_s,V_h$ be the orthogonal spans of its characters and their complement. This is an exact splitting of $V$ and

\[
k:=\dim V_s\le T.
\tag{8}
\]

With

\[
E_N=C_K\{T^2+T\log(NT+e)\},
\qquad
\gamma_N=c_K\sqrt N\,e^{-E_N},
\tag{9}
\]

the hard linear operator $J_h=D G(0)|_{V_h}$ satisfies

\[
\|J_h^{-1}\|_{2\to2}\le A_N:=\gamma_N^{-1}.
\tag{10}
\]

Choose

\[
\boxed{
r_N=c_KT^{-2}N^{-3/2}e^{-E_N},}
\tag{11}
\]

with $c_K$ small enough that $8A_NM_Nr_N\le1$. This radius also lies within the pole-free ball (2). For every $s\in V_s$ with $\|s\|_2<r_N$, the equation

\[
P_hG(s+h)=0
\tag{12}
\]

has a unique solution $h=h(s)$ with $\|h\|_2<r_N$. The solution is holomorphic, $h(0)=Dh(0)=0$, and

\[
\|h(s)\|_2\le2A_NM_N\|s\|_2^2.
\tag{13}
\]

To prove this, write (12) as

\[
h=-J_h^{-1}P_h\{G(s+h)-DG(0)(s+h)\}.
\]

The Taylor remainder and (7) show that this is a self-map of the hard ball and a contraction with constant at most one half. Holomorphic dependence follows either by the analytic implicit-function theorem or by the uniformly convergent holomorphic contraction sequence.

The full local zero set inside this product neighborhood is therefore exactly the zero set of the retained map

\[
g_s(s)=P_sG(s+h(s))\in V_s.
\tag{14}
\]

Every actual soft character is retained. No limiting zero eigenvalue replaces its finite-$N$ equation.

The hard derivative along the graph has the estimate

\[
\|[D_hP_hG(s+h(s))]^{-1}\|\le2A_N,
\]

and hence

\[
\boxed{
\log^+\left|\det D_hP_hG(s+h(s))\right|^{-1}
\le C_KN\{T^2+T\log(NT+e)\}=o(N^2).}
\tag{15}
\]

This controls the actual hard analytic prefactor throughout the reduction patch, rather than only its value at the standard point.

## Residue density and retained current

A complete isolated local zero cluster of the actual Bethe map that lies in the above product neighborhood can be integrated first in the hard directions. The standard residue transformation law gives the exact remaining $k$-variable residue density

\[
\frac{\mathcal A_H(s)\,ds_1\wedge\cdots\wedge ds_k}
{g_{s,1}(s)\cdots g_{s,k}(s)},
\qquad
\mathcal A_H(s)=
\frac{\mathcal Z(u_H+s+h(s))\,U_H(s)}
{\det D_hP_hG(s+h(s))}.
\tag{16}
\]

Here $U_H$ is the exact holomorphic unit determined by the logarithmic equation change and the chosen SU coordinate normalization; its constant is calibrated by the known standard grouped residue at the origin. In orthonormal Fourier coordinates its constant linear factors have logarithmic modulus at most $O(N\log N)$, and its varying factors are uniformly bounded on (11). Thus (4) and (15) give

\[
\boxed{
\sup_{\|s\|_2<r_N}\log^+
\left|\frac{\mathcal A_H(s)}{\mathcal Z_H}\right|
\le C_KN\{T^2+T\log(NT+e)\}=o(N^2).}
\tag{17}
\]

The cycle in (16) is the actual induced local residue cycle, with its inherited incidence and any required face terms. Equation (16) does not assign a unit weight to a standard root, does not extend the patch to a larger zero cluster, and does not replace a nonzero induced Leray current by a coordinate-box boundary.

The entire uncontrolled factor is now the inverse product of the $k\le T$ retained equations on that actual soft cycle. Even though $k$ is polylogarithmic, a small analytic prefactor of $g_s$ can still carry quadratic pressure. No bound on that prefactor or cycle is proved by (17).

## Transition variant

The height-dependent extension in the compact symbol companion permits the same local reduction when the reduced quotient height $Y=\operatorname{Im}\sigma$ grows. The explicit substitutions are

\[
|\omega|\asymp(NY)^{-1/2},\qquad
\text{physical pole clearance}\ge c/(T\sqrt{NY}),
\]
\[
M_N=C T^2N^2Y,\qquad
E_{N,Y}=C\{T^2Y+T\log(NTY+e)\},
\]
\[
\gamma_{N,Y}=c\sqrt{NY}\,e^{-E_{N,Y}},\qquad
r_{N,Y}=cT^{-2}N^{-3/2}Y^{-1/2}e^{-E_{N,Y}}.
\tag{17a}
\]

The proof of (7) uses only pole clearance and so gives the displayed $M_N$; the hard threshold is the uniform-height symbol theorem. Their product satisfies $\gamma_{N,Y}^{-1}M_Nr_{N,Y}=O(c)$, so the same contraction proves (12)–(16), now with $k\le T$ and

\[
\boxed{
\sup_{\|s\|_2<r_{N,Y}}\log^+
\left|\frac{\mathcal A_H(s)}{\mathcal Z_H}\right|
\le C N\{T^2Y+T\log(NTY+e)\}.}
\tag{17b}
\]

Every constant here is independent of the quotient height. The original base torus remains in its fixed compact family. At $Y\le576Q\log N$, (17b) is $O(N\log^7N)=o(N^2)$, and the full retained soft map still has at most $144Q$ variables. This is a controlled hard density on an explicit local patch, not a bound on the induced soft cycle or its analytic prefactor. The complete frozen-row jet theorem cited below is stated only for a fixed compact quotient shape and is not extended by (17a).

## First soft interaction

The first nonlinear obstruction can be written explicitly. Suppress harmless normalization constants, and write the logarithmic map as

\[
G_i(x)=\sum_j g(h_i-h_j+x_i-x_j),\qquad K=g'.
\]

Take a soft inverse pair $\chi,\chi^{-1}$, set $q(h)=\chi(h)^{-1}$, and suppose $\chi^2$ belongs to the hard subspace. In a character basis without the unitary $N^{-1/2}$ amplitude factor, put

\[
T_\chi=\sum_{h\in H}K'(h)(1-q(h))^2,
\]
\[
U_\chi=\sum_{h\in H}K''(h)(1-q(h))^2(1-q(h)^{-1}).
\tag{18}
\]

For $x_i=a\chi(h_i)+b\chi(h_i)^{-1}+\cdots$, the eliminated $\chi^2$ coefficient begins as $-a^2T_\chi/(2\Lambda_{\chi^2})$. Oddness of $K'$ gives

\[
\sum_hK'(h)(1-q(h)^{-1})(1-q(h)^2)=-T_\chi.
\]

Consequently the coefficient of $a^2b$ in the retained $\chi$ equation is exactly

\[
\boxed{
C_{\chi}^{\rm eff}=\frac12\left(
U_\chi+\frac{T_\chi^2}{\Lambda_{\chi^2}}\right).}
\tag{19}
\]

If $\chi^2$ is also soft, its equation must instead remain in (14); the quadratic $T_\chi$ coupling cannot be divided by a hard eigenvalue. In particular this applies to order-three inverse pairs. Formula (19) displays a new cancellation that an individual row anchor does not control. A uniform lower bound for it, or for an appropriately completed higher interaction when it vanishes, has not been established.

The independent [frozen-row theorem](compact-bethe-cluster.md) controls a complete one-variable cluster and proves a nonzero linear-or-cubic jet for each physical row. That result does not imply a lower bound for (19), because hard elimination changes the cubic coefficient by the second term in (19).
