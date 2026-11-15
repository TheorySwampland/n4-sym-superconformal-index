# A cutoff remainder for a source with limited horizon regularity

The source form-domain condition in [the Schur criterion](massive-schur-interface.md) can be weakened for a specified class of massive pencils. If a source has a power-law horizon singularity that is still square-integrable in proper volume, a cutoff at one inverse mass gives a positive-power improvement over the leading local exchange. The source need not have a square-integrable extra derivative. The estimate is uniform with polynomial growth on a fixed right-half-plane frequency line.

For a scalar-type source behaving as \(\rho^{n-1}\), where \(\rho\) is horizon proper distance and \(n=\sigma+it\), the resulting Schur remainder is \(O(h^{3+\sigma}\operatorname{poly}|n|)\) when each mixing carries a factor \(h\), \(0<\sigma<1\), and \(h\) is the inverse squared mass scale. This is sufficient for an \(o(h^3)\) comparison on a logarithmic frequency window. An exact Bessel example proves that this fractional power can be sharp for such a source class.

The result does not establish the full IIB source bound or the target continuation. In particular, a differentiated tensor component need not have a scalar massive operator or its form domain. The physical current source and the complete gauge and RR system must still be put in an admissible common form. A fractional power in this deliberately broad source class is not a prediction of a fractional string correction in SYM.

The subsequent [covariant vector calculation](horizon-vector-source.md) exhibits this distinction explicitly: a Proca source with the same component power law has an integer-power massive expansion after a scalar-curl reduction, while assigning independent component Friedrichs domains would change the selected branch.

## A common-form massive pencil

Let \(H\) be a Hilbert space, and let \(a,b\) be nonnegative symmetric forms with dense common closed form domain \(V\). Use

\[
\|v\|_V^2=\|v\|_H^2+a(v,v)+b(v,v),
\qquad k_n=a+n^2b.
\tag{1}
\]

Write \(K_n:V\to V^*\) for the associated pencil. Fix \(0<\sigma_0\leq\operatorname{Re}n\leq\sigma_1<\infty\), put \(N=1+|n|\), and define

\[
S_h(n)=(I+hK_n)^{-1},\qquad
R_h(n)=(h^{-1}I+K_n)^{-1}=hS_h(n),
\qquad 0<h\leq1.
\tag{2}
\]

The inverse means the variational inverse, restricted to sources in \(H\). For a scalar on a smooth nonextremal exterior, \(H\) is the proper-volume radial space, \(a\) is the nonnegative radial kinetic form, and \(b\) is the positive Euclidean frequency form. Near the tip they have the respective weights \(\rho\,d\rho\), \(\rho|v'|^2d\rho\), and \(\rho^{-1}|v|^2d\rho\). Smooth comparable coefficients leave the proof unchanged. More general nonminimal or matrix kinetic terms are not covered just by calling them a mass gap.

Set

\[
\|v\|_{E_h}^2=\|v\|_H^2+h\{a(v,v)+b(v,v)\}.
\]

The rotated form obeys

\[
\operatorname{Re}\frac{\|v\|_H^2+ha(v,v)+hn^2b(v,v)}n
=\frac{\operatorname{Re}n}{|n|^2}\{\|v\|_H^2+ha(v,v)\}
+h\operatorname{Re}n\,b(v,v).
\tag{3}
\]

It is coercive on \(E_h\), with a constant bounded below by \(cN^{-2}\). Applying the same rotation to the source gives

\[
\|S_hf\|_H+\sqrt h\,\|S_hf\|_V
\leq CN\|f\|_H.
\tag{4}
\]

There is also form-domain stability without an inverse power of \(h\):

\[
\|S_hf\|_V\leq CN^3\|f\|_V,\qquad f\in V.
\tag{5}
\]

To see this, put \(w=S_hf-f\). Its equation is \((I+hK_n)w=-hK_nf\) in \(V^*\). Since \(|k_n(f,w)|\leq CN^2\|f\|_V\|w\|_V\), the rotated energy estimate gives \(\|w\|_{E_h}\leq C\sqrt h N^3\|f\|_V\), and hence (5). Neither argument requires a spectral gap in the optical Hamiltonian.

## The three pairing bounds

Define the difference from the local mass inverse by

\[
\mathcal E_h(n)=R_h(n)-hI.
\]

For \(f_1,f_2\in V\), the weak identity is

\[
\langle f_1,\mathcal E_h(n)f_2\rangle
=-h^2 k_n(f_1,S_h(n)f_2).
\tag{6}
\]

Here and below a sesquilinear pairing is used for estimates; the transpose bilinear pairing gives the holomorphic response. The opposite-slot estimates follow from \(S_h(n)^*=S_h(\bar n)\). Equations (4)–(6), and density for an \(H\) source in the second slot, give

\[
\begin{aligned}
|\langle f_1,\mathcal E_hf_2\rangle|
&\leq CN^5h\|f_1\|_H\|f_2\|_H,\\
|\langle f_1,\mathcal E_hf_2\rangle|
&\leq CN^5h^{3/2}\|f_1\|_V\|f_2\|_H,\\
|\langle f_1,\mathcal E_hf_2\rangle|
&\leq CN^5h^2\|f_1\|_V\|f_2\|_V.
\end{aligned}
\tag{7}
\]

The common polynomial \(N^5\) is deliberately nonoptimal. In particular, the last estimate is stronger than estimating only one source in the form domain. It is what permits a sharp cutoff balance when both sources have limited regularity.

## The cutoff hypothesis and conclusion

For \(i=1,2\), suppose \(j_i(n)\in H\) admits \(j_{i,\delta}(n)\in V\), \(0<\delta\leq1\), such that

\[
\|j_i-j_{i,\delta}\|_H\leq B_i(n)\delta^{\alpha_i},
\qquad
\|j_{i,\delta}\|_V\leq B_i(n)\delta^{\alpha_i-1},
\qquad 0<\alpha_i<1.
\tag{8}
\]

Constants may depend on the fixed exponents. Apply the three bounds in (7) to the four terms obtained by writing \(j_i=j_{i,\delta}+e_{i,\delta}\). They give

\[
|\langle j_1,\mathcal E_hj_2\rangle|
\leq CN^5B_1B_2
\left[h\delta^{\alpha_1+\alpha_2}
+h^{3/2}\delta^{\alpha_1+\alpha_2-1}
+h^2\delta^{\alpha_1+\alpha_2-2}\right].
\tag{9}
\]

The middle term includes both cross pairings. Choosing \(\delta=\sqrt h\) proves

\[
\boxed{
|\langle j_1,(R_h-hI)j_2\rangle|
\leq CN^5B_1(n)B_2(n)
h^{1+(\alpha_1+\alpha_2)/2}.}
\tag{10}
\]

This proof works at the cutoff exponent itself; it does not lose an arbitrarily small power through a strict fractional Sobolev embedding. If one source is already in \(V\), take its error to be zero and use \(\alpha_i=1\) in the same argument. If the other source is only known to be bounded in \(H\), choosing its form approximation to be zero gives the weaker but still useful one-regular-source exponent \(1+\alpha_1/2\).

For couplings \(h j_1\) and \(h j_2\), (10) becomes

\[
\boxed{
h^2\langle j_1,R_hj_2\rangle
=h^3\langle j_1,j_2\rangle
+O\!\left(N^5B_1B_2h^{3+(\alpha_1+\alpha_2)/2}\right).}
\tag{11}
\]

If \(B_i(n)\leq C_iN^{p_i}\), this is \(o(h^3)\) uniformly on \(|\operatorname{Im}n|\leq A\log(1/h)\), for every fixed \(A\). The favorable \(h\) at each vertex is still a hypothesis; the cutoff argument does not establish string power counting or cancellations between exchange and contact terms.

## Proper-distance source class

In the scalar near-horizon measure, suppose a source and its radial derivative satisfy

\[
|j_n(\rho)|\leq B(n)\rho^{\alpha-1},\qquad
|\partial_\rho j_n(\rho)|\leq B(n)\rho^{\alpha-2},
\qquad 0<\rho<\rho_0,\quad 0<\alpha<1,
\tag{12}
\]

and its part away from the horizon has a \(V\) norm bounded by \(B(n)\). Multiplication by a smooth cutoff that is zero for \(\rho<\delta\) and one for \(\rho>2\delta\) gives (8). Indeed, the removed \(H\) norm squared is \(O(B^2\delta^{2\alpha})\); the radial gradient and inverse-radius terms in the retained \(V\) norm squared are \(O(B^2\delta^{2\alpha-2})\). The derivative of the cutoff has the same order. No assumption about a uniform local proper frequency is needed.

A first radial derivative of \(\rho^n a_n(\rho)\) obeys (12) with \(\alpha=\operatorname{Re}n=\sigma\), provided the regular coefficient and its relevant derivatives have polynomial frequency bounds. Its extra derivative is not square-integrable for \(\sigma\leq1\). Equation (11) nevertheless gives \(O(h^{3+\sigma}\operatorname{poly}|n|)\) for two such scalar-form sources. This overlaps the thermal contour line \(1/2<\sigma<1\) used in [vertical frequency transfer](vertical-frequency-transfer.md).

The quadratic static scalar source in [the massive-current model](massive-current-remainder.md) instead behaves as \(g_n=O(\rho^{2n-2})\). Its cutoff exponent is \(\alpha=2\sigma-1>0\) on that line. A diagonal exchange in this source would have local-inverse error \(O(h^{2\sigma}\operatorname{poly}|n|)\). In the actual two-current model one slot is a smooth static curvature source, so the existing method transferring all derivatives to that slot remains stronger and is not replaced by this bound.

A source with \(d\) uncompensated proper radial derivatives of \(\rho^n\) has candidate cutoff exponent \(\alpha=\sigma-d+1\). For \(d\geq2\), no line \(0<\sigma<1\) makes that raw scalar source square-integrable. Such a vertex requires integration by parts, equation-of-motion reduction, a weaker source space, or tensor cancellations before this theorem applies. Counting boundary-frequency derivatives is insufficient to establish its proper-volume source norm.

For a tensor field, spin connections and constraint equations can alter both this naive power count and the closed form domain. The estimates above concern a scalar-type pencil with the explicitly stated common form; an orthonormal component alone is not an identification of that pencil. This qualification is especially relevant when the R-current's metric and RR components are combined.

## A derivative of the actual classical current profile

The cutoff constants can be bounded for a specified derivative source on the actual classical exterior, without a near-horizon approximation to the current solution. Use \(L=r_h=1\), let \(\rho\) be proper distance, and let \(A_n\) be the boundary-normalized Maxwell solution in [the complex-frequency current estimate](massive-current-remainder.md#complex-frequency-line). Choose a fixed smooth profile \(t(\rho)\), supported in a small fixed proper-distance neighborhood of the horizon and equal to one near zero. Define a scalar-model source

\[
j_n(\rho)=t(\rho)\partial_\rho A_n(\rho).
\tag{13}
\]

The model choice is the use of this radial derivative as a scalar source; it does not identify a covariant IIB interaction. Both the geometry and the probe solution in (13) are nevertheless the actual classical ones.

Write \(s\) for the optical coordinate used in the cited estimate. Near the horizon,

\[
s=-\log\rho+c+O(\rho^2),\qquad
\frac{ds}{d\rho}=-\rho^{-1}+O(\rho).
\]

The already proved Jost bounds give \(|A_n|\leq C_\sigma N^5e^{-\sigma s}\) and \(|\partial_sA_n|\leq C_\sigma N^6e^{-\sigma s}\). The scalar Schrödinger equation for \(u^{-1/4}A_n\), whose potential decays at the horizon, then also gives \(|\partial_s^2A_n|\leq C_\sigma N^7e^{-\sigma s}\). Thus

\[
|j_n(\rho)|\leq C_\sigma N^7\rho^{\sigma-1},
\qquad
|\partial_\rho j_n(\rho)|\leq C_\sigma N^7\rho^{\sigma-2}.
\tag{14}
\]

On the fixed cutoff transition region the same equation and the existing interior estimates give the required polynomial form norm. The source vanishes toward the AdS boundary, so no extra ultraviolet endpoint estimate is needed.

Take the exact scalar massive pencil on the black brane, whose proper-volume form is \(\int r^3[f|\phi'|^2+4n^2f^{-1}|\phi|^2]dr\), with \(f=r^2-r^{-2}\). Its coefficients have precisely the near-tip weights used in (12), and (1)–(3) hold globally. Equations (10) and (14) therefore prove, for \(1/2<\sigma<1\),

\[
\boxed{
h^2\langle j_n,(R_h(n)-hI)j_n\rangle_{\rm bil}
=O_\sigma(h^{3+\sigma}N^{19}).}
\tag{15}
\]

The pairing label indicates the analytic bilinear radial convention: the two opposite-frequency profiles have the same continued positive-frequency radial germ. The absolute estimate also holds for any two such holomorphic source profiles. The exponent \(19\) is only a convenient uniform majorant. This gives a concrete logarithmic-window comparison with a derivative source that need not satisfy the earlier full form-range condition.

## Exact sharpness in the radial Bessel model

Let \(0<n<1\) be real, and use the nonnegative Friedrichs operator

\[
K_n=-\partial_\rho^2-\rho^{-1}\partial_\rho+n^2\rho^{-2}
\quad\text{on }H=L^2((0,\infty),\rho\,d\rho).
\]

Take \(j_n(\rho)=\rho^{n-1}e^{-a\rho}\), \(a>0\). It belongs to \(H\) and satisfies the cutoff condition with exponent \(n\), but it is not in \(V\). With the unitary radial Hankel convention

\[
\widehat j_n(k)=\int_0^\infty\rho J_n(k\rho)j_n(\rho)\,d\rho,
\qquad \|j_n\|_H^2=\int_0^\infty k|\widehat j_n(k)|^2dk,
\]

the elementary Laplace–Bessel integral gives

\[
\widehat j_n(k)=c_n\frac{k^n}{(a^2+k^2)^{n+1/2}},
\qquad c_n=\frac{2^n\Gamma(n+1/2)}{\sqrt\pi}.
\tag{16}
\]

For example, (16) follows by integrating the Bessel power series for \(|k|<a\), applying the gamma duplication identity, and then continuing along real \(k\); the exponentially damped integral is analytic on a connected neighborhood of that axis. The Hankel convention is the radial version of [DLMF, section 10.22(v)](https://dlmf.nist.gov/10.22#v).

The spectral theorem now gives an exact positive integral for the magnitude of the error:

\[
-\langle j_n,(R_h-hI)j_n\rangle
=h^2c_n^2\int_0^\infty
\frac{k^{2n+3}\,dk}{(a^2+k^2)^{2n+1}(1+hk^2)}.
\tag{17}
\]

After \(y=\sqrt h\,k\), divide by \(h^{1+n}\). The integrand is bounded by \(y^{1-2n}/(1+y^2)\), integrable precisely for \(0<n<1\), and converges to it pointwise. Thus

\[
\boxed{
\langle j_n,(R_h-hI)j_n\rangle
=-\frac{\pi c_n^2}{2\sin\pi n}\,h^{1+n}[1+o(1)].}
\tag{18}
\]

The coefficient is nonzero and independent of the outer decay scale \(a\). Hence the power in (10) is optimal for this source class. At \(n=1\), the same integral has leading \(-\tfrac12h^2\log(1/h)\); for \(n>1\) the source is in \(V\), and the leading error is the usual \(-h^2k_n(j_n,j_n)\).

As a numerical calibration, direct quadrature of (17) at \(a=1\) gives ratios to the magnitude of (18) of \(0.786212753376\), \(0.963479444192\), and \(0.994180279307\) for \(n=0.6\) and \(h=10^{-2},10^{-4},10^{-6}\). The proof is the dominated-convergence argument, not these finite-mass values.

## Consequence for the next estimate

This closes one restricted gap in the source-specific Schur approach: failure of one extra horizon derivative does not by itself destroy an \(o(h^3)\) exchange comparison. A common positive scalar-form pencil, a positive cutoff exponent, polynomial control of the regular source coefficients, and the appropriate vertex scaling suffice.

There is a simple diagonal-tower corollary. Suppose the level-\(\ell\) inverse is \(R_{h,\ell}=(\mu_\ell^2/h+K_{n,\ell})^{-1}\), with \(\mu_\ell\geq\mu_*>0\), the common-form bounds uniform in \(\ell\), and the two cutoff exponents fixed at \(\alpha\in(0,1)\). Let the source bounds be \(B_{i,\ell}(n)\leq b_{i,\ell}N^{p_i}\). Replacing \(h\) by \(h/\mu_\ell^2\) in (10) gives

\[
\left|h^2\sum_\ell
\left\langle j_{1,\ell},
\left(R_{h,\ell}-\frac h{\mu_\ell^2}\right)j_{2,\ell}\right\rangle\right|
\leq C h^{3+\alpha}N^{5+p_1+p_2}
\sum_\ell\frac{b_{1,\ell}b_{2,\ell}}{\mu_\ell^{2+2\alpha}}.
\tag{19}
\]

For sufficiently small \(h\), all channel inverse-mass parameters are at most one. A finite leading source majorant \(\sum_\ell\mu_\ell^{-2}b_{1,\ell}b_{2,\ell}\) then bounds the remainder sum as well. Thus no additional degeneracy factor or stronger inverse-mass sum is needed in this restricted class. Uniform cutoff coefficients and kinetic-form bounds across levels are genuine assumptions; fixed-level estimates alone do not establish them.

What remains for the target is the invariant IIB source and kinetic comparison, including its tensor domain, RR background, tower sum, and matching local and boundary terms. Even after that comparison, the result would identify a physical-strip coefficient through the thermal contour theorem; it would not alone decide holomorphy through the bounce corridor.
