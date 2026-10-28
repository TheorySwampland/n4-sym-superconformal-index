# Uniform inserted head bound on a fixed antipodal arc

Date: 2026-10-28. Status: analytic bound for the actual inserted integrals and a strict benchmark coefficient-arc exclusion. The universal entropy equality remains unresolved. The derivation awaits independent review.

## Result

Take the original physical torus with

\[
|x|=e^{-\tau/N^2},\qquad
|u|=|v|=|p|=2/5,\qquad q=xuv/p,
\]

and restrict the scalar phase to

\[
x=-e^{-\tau/N^2+i\theta},\qquad |\theta|\le1/1000.
\tag{1}
\]

Uniformly over all three transverse phases, every regular-source head cutoff, and every product of normalized adjoint-character insertions, the complete signed Haar integral has upper pressure at most

\[
E_*:=\frac{363253}{8100000}<\frac1{20}.
\tag{2}
\]

The insertion length and total Adams degree may grow arbitrarily with rank; in particular this controls the entire family required in [the signed remainder reduction](signed-remainder.md). The original full index is included by taking the complete regular source and the empty insertion.

At the benchmark \(\alpha_*=(5,3,3,0)\), the actual four-charge Cauchy integral restricted to (1) has local coefficient upper rate at most

\[
6\log(5/2)+E_*<\frac{111}{20}<6
<\frac{\pi\sqrt{15}}2.
\tag{3}
\]

Thus this entire fixed scalar arc, with every transverse phase included, is separated from the proposed benchmark entropy. The estimate also controls its complete four-charge Gaussian norm. It does not decide the complementary phase region or supply a lower bound.

A wider option is also available: the half-width \(1/100\) has raw pressure below \(9/20\), giving benchmark coefficient rate below \(119/20=5.95<6\). Its full Gaussian rate is below six for every \(\kappa\ge16\). This wider arc can be used when phase coverage matters more than the stronger gap in (3).

## Actual inserted integral

Write \(n=N^2\), \(r=e^{-\tau/n}\), and

\[
\chi_m(U)=\operatorname{Tr}U^m\operatorname{Tr}U^{-m}-1,
\qquad
f_m=x^m+g_m,
\qquad
g_m=(1-x^m)h_m,
\]
\[
h_m=
\frac{u^m+v^m-u^mv^m-p^m-q^m+p^mq^m}
{(1-p^m)(1-q^m)}.
\tag{4}
\]

For a head cutoff \(J\in\mathbb N\cup\{\infty\}\), let

\[
f_{m,J}=x^m+\mathbf1_{m<J}g_m.
\]

For any finite partition \(\lambda=(1^{\nu_1}2^{\nu_2}\cdots)\), define

\[
A_{N,\lambda}(U)
=\prod_m\left(\frac{\chi_m(U)}{n-1}\right)^{\nu_m},
\qquad
\mathcal W_{N,J,\lambda}
=\int_{SU(N)}dU\,
e^{\sum_m f_{m,J}\chi_m/m}A_{N,\lambda}(U).
\tag{5}
\]

On the original unitary cycle, \(|A_{N,\lambda}|\le1\). The full signed integral in (5) is the object being bounded. The estimate is uniform in \(\lambda\), rather than a comparison with the uninserted signed value.

The specialized contraction proved in [inserted-ward.md](inserted-ward.md) is a useful starting point. For every real \(-1<x<0\), and on the entire balanced transverse torus with

\[
0<t<\sqrt2-1,
\qquad |u|=|v|=|p|=t,
\qquad q=xuv/p,
\tag{6}
\]

one has

\[
\operatorname{Re}K_m>0,
\qquad
K_m=1-h_m
=\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{7}
\]

The positive scalar measure and the Hall–Littlewood contraction then bound the scalar-normalized (5) uniformly in \(N,J,\lambda\). This uses the activity \([\operatorname{Re}h_m]_+<1\), not a requirement that \(|h_m|<1\). It includes transverse phases outside the earlier small polydisk.

Only (7) is needed for the fixed arc below. In particular, the proof does not analytically continue a positive scalar measure to a nonreal scalar.

## Why the radius threshold occurs

The full proof of (7) is in the cited insertion note. Its boundary mechanism can be seen directly. For an odd Adams mode at \(x=-1\), set \(s=t^m\) and write

\[
u^m=se^{ic+id},\quad v^m=se^{ic-id},
\quad p^m=ise^{ic+ie},\quad q^m=ise^{ic-ie}.
\]

This parametrization retains \(p^mq^m=-u^mv^m\). With \(A=s+s^{-1}\), \(B=s^{-1}-s\),

\[
\operatorname{Re}K_m
=\frac{B\,[A-2\cos d\cos c+2\cos e\sin c]}
{|B\cos c-i(A\sin c+2\cos e)|^2}.
\tag{8}
\]

The bracket is at least \(A-2\sqrt2\), which is positive when \(s<\sqrt2-1\). Even modes have \(x^m=1\) and hence \(f_m=1\) at the boundary. For interior negative scalars, clearing the denominator makes the relevant real part affine in \(|x|^m\); the positive endpoint estimates in the insertion note prove (7) throughout the interval. In particular (7) applies at every rank-dependent radius \(r\) used here.

## Regular-source variation

Let \(0<t<\sqrt2-1\) for now, and define

\[
D_t=\frac6{(1-t)^2},\qquad
C_t=\frac{14}{(1-t)^3},\qquad
B_t=-2D_t\log(1-t).
\]

For a fixed mode put \(z=x^m\), \(U=u^m\), \(V=v^m\), \(P=p^m\), and \(W=(uv/p)^m\). On the transverse torus, \(|U|=|V|=|P|=|W|=t^m\), and

\[
g_m=G_m(z)=(1-z)
\left[1-\frac{(1-U)(1-V)}{(1-P)(1-zW)}\right].
\]

For every \(|z|\le1\),

\[
|g_m|\le2D_tt^m,
\qquad
|G_m'(z)|\le C_tt^m.
\tag{9}
\]

For the derivative bound, the bracket has modulus at most \(6t^m/(1-t^m)^2\), while the derivative of its subtracted fraction has modulus at most \(4t^m/(1-t^m)^3\). Multiplication by \(|1-z|\le2\) gives (9).

At \(x=-r\), (7) gives, for every retained mode,

\[
\operatorname{Re}f_{m,J}-r^m\le1-r^m.
\tag{10}
\]

Indeed, for even \(m\) the left side is \((1-r^m)(1-\operatorname{Re}K_m)\), while for odd \(m\) it is \(1-r^m-(1+r^m)\operatorname{Re}K_m\). An unretained mode has left side at most zero.

Now let \(x=-re^{i\theta}\), with \(|\theta|\le\delta\). Changing the scalar part from \(\theta=0\) costs at most \(m^2\delta^2/2\): its change is nonpositive for even \(m\), and is \(r^m(1-\cos m\theta)\) for odd \(m\). Equation (9) bounds the regular-source change by \(C_tt^m m\delta\). Consequently, for every fixed positive integer \(L\),

\[
\sum_{m\ge1}\frac{[\operatorname{Re}f_{m,J}-r^m]_+}{m}
\le\frac{\tau L}{n}+E_{t,L}(\delta),
\tag{11}
\]
\[
E_{t,L}(\delta)
=\frac{L(L+1)}4\delta^2
+\frac{C_tt}{1-t}\delta
+\frac{2D_tt^{L+1}}{(L+1)(1-t)}.
\tag{12}
\]

For modes \(m\le L\), use (10), \(1-r^m\le\tau m/n\), and the two variation bounds. For \(m>L\), retain \(\operatorname{Re}x^m-r^m\le0\) and use \(|g_m|\le2D_tt^m\). The estimate is uniform in \(J\), including \(J=\infty\), and in all physical phases.

For any prescribed \(\eta>0\), first choosing \(L\) sufficiently large and then a fixed \(\delta>0\) sufficiently small gives \(E_{t,L}(\delta)<\eta\). The arc width is fixed before the rank limit.

## Complete finite-rank Haar estimate

For unit-circle eigenvalues \(z_i\) and \(0<r<1\),

\[
|1-z_i/z_j|^2\le r^{-1}|1-rz_i/z_j|^2.
\]

Multiplying over pairs and using the absolutely convergent Fourier logarithm gives

\[
\log|\Delta(z)|^2
\le-\sum_{m\ge1}\frac{r^m}{m}
\bigl(|\operatorname{Tr}U^m|^2-N\bigr)
-\frac{N(N-1)}2\log r.
\tag{13}
\]

This pointwise inequality remains valid at coincident eigenvalues, where its left side is \(-\infty\). In the Weyl integral, keep the complete singlet factor, apply (13), and use \(|A_{N,\lambda}|\le1\). Since \(|\operatorname{Tr}U^m|^2\le n\),

\[
|\mathcal W_{N,J,\lambda}|
\le
\frac{2e^{B_t}}
{N!\,(1-r)^N r^{N(N-1)/2}}
\exp\left[n\sum_{m\ge1}
\frac{[\operatorname{Re}f_{m,J}-r^m]_+}{m}\right].
\tag{14}
\]

The factor two bounds the exact scalar singlet \(|1-x|\). The remaining singlet satisfies \(|\sum_{m<J}g_m/m|\le B_t\). The identity between SU and U integrals is valid because the integrand and every insertion depend only on eigenvalue ratios. No SU normalization is dropped.

At \(r=e^{-\tau/n}\), the prefactor in (14) has logarithm \(O_{t,\tau}(N\log N)\). Combining (11)–(14) therefore proves the uniform signed bound

\[
\boxed{
\limsup_N\frac1n\log
\sup_{\substack{|\theta|\le\delta\\
                 \arg u,\arg v,\arg p\in\mathbb T\\J,\lambda}}
|\mathcal W_{N,J,\lambda}|
\le E_{t,L}(\delta).
}
\tag{15}
\]

The supremum may include arbitrarily rank-dependent finite partitions. This estimate controls every required inserted integral and the original full index. It uses a stable real-energy region where the complete estimator is small; no conclusion is drawn about the obstructed phase region elsewhere.

## Explicit fixed arc

Choose

\[
t=\frac25,\qquad L=8,\qquad\delta=\frac1{1000}.
\]

Then \(D_t=50/3\), \(C_t=1750/27\), and

\[
E_{t,8}(1/1000)
=\frac7{162}+\frac9{500000}+\frac{2048}{1265625}
=\frac{363253}{8100000}<\frac1{20}.
\tag{16}
\]

The strict rational margin is \(41747/8100000\). This is a direct rational inequality, with no optimized numerical input. Equations (15)–(16) prove (1)–(2).

Keeping \(t=2/5\), \(L=8\), and increasing the fixed half-width to \(\delta=1/100\) gives

\[
E_{2/5,8}(1/100)
=\frac{35}{81}+\frac9{5000}+\frac{2048}{1265625}
<\frac9{20}.
\tag{16a}
\]

This proves the wider-arc assertion with all the same uniformities in (15).

## Original coefficient and Gaussian transfer

Let \(b_N^{\mathrm{anti}}(a)\) be the original four-charge Cauchy integral of the **full index**, with only the scalar phase restricted to (1), and with the full three-dimensional transverse torus retained. This is an actual portion of the coefficient integral. The resulting array need not have the original support cone, because the scalar Fourier integral is restricted.

Put \(\ell=\log(5/2)\), \(d(\alpha)=\alpha_2+\alpha_3+\alpha_4\). For every fixed local window about \(\alpha\), Cauchy's monomial weight is

\[
\exp\left(\frac\tau n a_1+\ell(a_2+a_3+a_4)\right).
\]

The window contains only polynomially many lattice points. Equation (15) gives

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_N\frac1n
\log\sum_{\|a/n-\alpha\|_\infty<\epsilon}
|b_N^{\mathrm{anti}}(a)|
\le E_*+\ell d(\alpha).
}
\tag{17}
\]

For the complete four-charge Gaussian norm, completing the square over all \(\mathbb Z^4\), without a support assumption, gives

\[
\boxed{
\limsup_N\frac1n\log
\|b_N^{\mathrm{anti}}\|_{\kappa,\alpha}
\le E_*+\ell d(\alpha)+\frac{3\ell^2}{4\kappa}.
}
\tag{18}
\]

These estimates are uniform on compact sets of \(\alpha\) and \(\kappa\ge\kappa_0>0\). The same upper bounds hold for a restricted Cauchy integral of any individual inserted head; the original-index assertion uses the full-source choice directly and needs no absolute summation of the tail expansion.

At \(\alpha_*=(5,3,3,0)\), \(d(\alpha_*)=6\). The elementary inequalities

\[
\log(5/2)<11/12,
\qquad \pi\sqrt{15}/2>6
\]

prove the strict separation in (3). For the logarithmic inequality, the degree-six Taylor polynomial of \(e^{11/12}\) exceeds \(5/2\) by \(1759393/2149908480\). For \(\kappa\ge16\), (18) is also less than \(28/5<6\), since \(3(11/12)^2/64<1/20\).

For the wider half-width \(1/100\), replace \(E_*\) in (17)–(18) by (16a). The benchmark local coefficient rate is then less than \(6(11/12)+9/20=119/20<6\). Its Gaussian rate is less than six for \(\kappa\ge16\), by the same \(1/20\) bound on the Gaussian correction. Thus the equivalence below applies to either arc.

Let \(b_N^{\mathrm{rest}}=c_N-b_N^{\mathrm{anti}}\). Because the discarded arc has upper rate strictly below the fixed comparison at \(\alpha_*\), the target equality at that point holds for \(c_N\) if and only if it holds for \(b_N^{\mathrm{rest}}\), with the same upper and lower local rates required to equal the comparison. This equivalence follows from the two triangle inequalities and the strict exponential gap. It does not assert that removing the arc preserves an arbitrary unknown rate below the error ceiling. The identical qualification applies to the Gaussian target before sending \(\kappa\to\infty\).

## Relation to the retained tail

The bound (15) applies uniformly to the entire family \(\mathcal W_{N,M_N,\lambda}\) in (17) of [signed-remainder.md](signed-remainder.md), including \(|\lambda|=O(n)\) and \(\ell(\lambda)=O(n/\log N)\). Its proof keeps the normalized insertion inside the original signed integral, and the bound does not incur a factorial or a partition-shape cost. Thus the inserted family is controlled sharply on this fixed phase slab.

The full signed index itself satisfies the same slab bound, so the coefficient exclusion uses it directly and retains all macroscopic charge transport automatically. On the complementary phase region, the subexponential external source cost from the tail reduction still does not control the inserted integrals or their cancellations. That remains the outstanding part of this route.

The separate [inserted-degree theorem](inserted-degree.md) proves scalar polynomiality and analytic propagation on shrinking arcs in a larger local transverse domain. Its method and the present fixed-arc bound apply in different regions. Neither result establishes the universal entropy equality or a counterexample.
