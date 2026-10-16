# Conjugate-ray positivity and its coefficient obstruction

The complete physical index has zero scalar rank pressure on a conjugate tangential ray, at arbitrary fixed admissible positive angular fugacities. The Gaussian Ward formula also has an exact damping inequality on that ray for every summable sequence of negative activities. Neither statement controls the independent tangential coefficient norm. A degree-two calculation rules out the most direct transfer through a positive semidefinite coefficient kernel, even after restoring the scalar grand factor. These are new derivations awaiting independent review.

The notation and exact identities are those of [ward-gaussian.md](ward-gaussian.md) and [ward-cluster.md](ward-cluster.md). The fixed-radius coefficient target is stated in [corner-threshold.md](corner-threshold.md).

## Physical conjugate ray

Write the two tangential electric fugacities as \(q,u\), the third electric fugacity as \(z\), and the angular fugacities as \(s,h\), with balancing relation

$$
h=quz/s.
$$

Fix \(q\) with \(|q|<1\), put \(u=\overline q\), and take \(0<s,z<1\) such that \(h=|q|^2z/s<1\). Then every Adams letter is real and strictly less than one:

$$
f_m
=1-\frac{|1-q^m|^2(1-z^m)}{(1-s^m)(1-h^m)}
<1.
\tag{1}
$$

All four fixed radii are strict, so \(\sum_m|f_m|<\infty\). Set \(\gamma_m=\max(f_m,0)\). Then \(0\le\gamma_m<1\), \(\sum_m\gamma_m<\infty\), and the Haar moment comparison gives

$$
\begin{aligned}
0<\mathcal I_N^U
&=\int_{U(N)}\exp\!\left(\sum_{m\ge1}\frac{f_m}{m}|\operatorname{Tr}U^m|^2\right)dU\\
&\le\int_{U(N)}\exp\!\left(\sum_{m\ge1}\frac{\gamma_m}{m}|\operatorname{Tr}U^m|^2\right)dU\\
&\le\prod_{m\ge1}(1-\gamma_m)^{-1}<\infty.
\end{aligned}
\tag{2}
$$

The comparison in the last line follows by expanding in power sums and using

$$
\int_{U(N)}|p_\nu(U)|^2dU\le z_\nu.
$$

Jensen's inequality also supplies a uniform positive lower bound:

$$
\log\mathcal I_N^U
\ge\sum_{m\ge1}\frac{f_m}{m}\min(m,N)
\ge-\sum_{m\ge1}|f_m|.
\tag{3}
$$

Consequently \(N^{-2}\log\mathcal I_N^U\to0\) on this ray. The \(SU(N)\) index differs by the positive rank-independent factor \(\exp(-\sum_mf_m/m)\), so it has the same scalar pressure. The equality of the relevant \(U(N)\) and \(SU(N)\) integrals follows because the integrand depends only on the adjoint traces.

For any fixed \(0<z<s<1\), this ray exists as both tangential radii approach one, with \(h=|q|^2z/s\to z/s\). Thus (2) applies at common transverse radii even when \(\log(1/s)\log(s/z)<\pi^2\). It bounds the value of the already-signed index, not the sum of absolute values of its independent coefficients, and therefore does not meet the hypothesis of the corner criterion.

## Ward damping inequality

Use the Gaussian Ward formula with mode activities \(b_m=-r_m\), where \(0\le r_m<1\) and \(\sum_mr_m<\infty\). Write

$$
a_m=\frac{b_m}{1+b_m}=-\frac{r_m}{1-r_m},
\qquad
F(\mathbf b)=\prod_m(1-r_m)^{-1}.
$$

On \(u=\overline q\), the paired kernel in the constant-term formula is nonnegative. Indeed, for \(|x|=1\),

$$
\mathscr F(x)=\frac{(1-x)(1-|q|^2x)}{(1-qx)(1-\overline qx)},
\qquad
\mathscr F(x^{-1})=\overline{\mathscr F(x)},
$$

and hence

$$
\Delta_N(z)=\prod_{i<j}|\mathscr F(z_i/z_j)|^2\ge0.
$$

The scalar normalization \((1-|q|^2)/|1-q|^2\) is positive. The contraction factor is a damping factor because

$$
M_ma_m=|1-q^m|^2a_m\le0.
$$

Removing that factor from the positive integral gives the exact inequality

$$
0\le\frac{\mathcal C_N(\mathbf b;q,\overline q)}{\phi_N(q)}
\le F(\mathbf b)[\xi^N]G(\xi;q,\overline q).
\tag{4}
$$

The quotient on the left, rather than \(\mathcal C_N\) itself, is the nonnegative integral. For real \(0<\xi<1\), \(G(\xi;q,\overline q)>0\), so summing (4) yields

$$
\boxed{\qquad
0\le\overline{\mathcal C}(\xi;\mathbf b;q,\overline q)
\le\prod_m(1-r_m)^{-1}.
\qquad}
\tag{5}
$$

This is a bound for the complete cycle contraction with independent negative activities; it does not require \(r_m=r^m\). The same Ward operator represents the full physical index, including positive \(s\), through

$$
A_m=-b_m
=\frac{s^m+h^m-(sh)^m-z^m}{1-z^m},
\qquad
1-A_m=\frac{(1-s^m)(1-h^m)}{1-z^m},
$$

$$
\sum_{N\ge0}\xi^N\mathcal I_N^U
=\frac{G(\xi;q,u)}{F}\operatorname{Tr}_{\Lambda}(\Psi_{\mathbf A}\mathsf R_\xi),
\qquad
F=\prod_{m\ge1}(1-A_m)^{-1}
=\frac{(z;z)_\infty}{(s;s)_\infty(h;h)_\infty}.
$$

There is no separate positive-parameter extension to establish for this representation. On the physical conjugate ray, whenever \(z<h\), one has \(0<A_m<1\) for every \(m\), and \(\sum_m A_m<\infty\). This includes the common transverse-radius regime \(0<z<s<1\), \(|q|^2>s\), since \(h=|q|^2z/s\). Therefore (4) applies directly and gives

$$
0<\mathcal I_N^U\le[\xi^N]G(\xi;q,\overline q).
$$

The scalar argument in (1)–(3) also covers the admissible conjugate-ray points where some \(A_m\) are negative.

## Coefficient-kernel obstruction

A possible transfer would assert that, for real \(\xi\) and negative activities, the coefficient matrix of

$$
\overline{\mathcal C}(\xi;\mathbf b;q,u)
=\sum_{a,b\ge0}C_{ab}q^au^b
$$

is positive semidefinite. Such a property would imply \(|C_{ab}|\le\sqrt{C_{aa}C_{bb}}\), making a conjugate-ray bound useful for an independent coefficient estimate. The property is false.

Put \(d_{(2)}=[p_2]\mathsf R_\xi p_2\). The exact degree-two formula from [ward-gaussian.md](ward-gaussian.md) is

$$
d_{(2)}
=\frac{1-\xi}{2(1-\xi qu)(1-\xi q^2u)(1-\xi qu^2)}
\left[2+\xi(q^2u^2-q^2u-qu^2-2qu-q-u+1)+2\xi^2q^2u^2\right].
\tag{6}
$$

At \(\xi=1/2\), its coefficient matrix on indices \(0,1,2\) is

$$
\left([q^au^b]d_{(2)}\right)_{0\le a,b\le2}
=
\begin{pmatrix}
5/8&-1/8&0\\
-1/8&1/16&1/8\\
0&1/8&5/32
\end{pmatrix}.
\tag{7}
$$

The principal minor on indices \(1,2\) has determinant

$$
\frac1{16}\frac5{32}-\left(\frac18\right)^2
=-\frac3{512}<0.
\tag{8}
$$

This also obstructs positivity for the complete trace. Set only \(b_2=-r\), with all other activities zero. Its analytic expansion for sufficiently small positive \(r\) is

$$
\overline{\mathcal C}
=1+r d_{(2)}+O(r^2).
$$

The same principal minor of its coefficient matrix is \(-3r^2/512+O(r^3)<0\). Thus the full negative-activity damping inequality (5) is not a consequence of a positive semidefinite coefficient kernel. This counterexample uses independent activities; it does not establish the same failure after imposing every physical activity relation.

Restoring \(G\) does not fix this obstruction. At real \(0<\xi<1\),

$$
G(\xi;q,u)=\frac1{1-\xi}g_\xi(q)g_\xi(u),
\qquad
g_\xi(x)=\prod_{k\ge1}(1-\xi x^k)^{-1}.
\tag{9}
$$

Multiplication by \(g_\xi(q)g_\xi(u)\) acts on each finite leading coefficient matrix by an invertible lower-triangular congruence. It preserves whether that matrix is positive semidefinite. Here the activities are independent of \(q,u\), so restoring \(F^{-1}\) is just multiplication by a positive constant. This argument does not assert the same obstruction after substituting the full physical \(A_m\), for which \(h=quz/s\) and \(F\) also depends on the tangential variables.

More generally, boundedness and positivity on the conjugate locus, together with the identity at \(qu=1\), do not imply an independent Wiener estimate. For example,

$$
F_K(q,u)=1+(1-qu)^2T_K(2qu-1)^2
$$

satisfies \(1\le F_K(q,\overline q)\le2\) for \(|q|\le1\), and \(F_K=1\) on \(qu=1\). At \(q=u=i\sqrt r\), \(0<r<1\), it grows exponentially in \(K\), because \(|T_K(-1-2r)|=\cosh(K\operatorname{arcosh}(1+2r))\). This example isolates the limitation of those slice properties; it is not an index calculation.

## Commuting activity ray

On \(b_m=-r^m\), the Ward trace becomes

$$
\overline{\mathcal C}
=\sum_\lambda r^{|\lambda|}R_\lambda.
$$

At every fixed \(0<\rho,Q,U<1\), there is a bound independent of \(\lambda\):

$$
\|R_\lambda\|_{\rho,Q,U}
\le B(\rho,Q,U)
:=
\frac{\displaystyle\prod_{i,j\ge0}(1+\rho Q^jU^i)}
{\displaystyle\prod_{i,j\ge1}(1-\rho Q^jU^i)}<\infty.
\tag{10}
$$

The cell sets in each eigenvalue are subsets of those in the products on the right. Consequently, for every \(0\le r_0<1\),

$$
\|\overline{\mathcal C}\|_{\rho,Q,U,r_0}
\le B(\rho,Q,U)Z(r_0),
\qquad
Z(r_0)=\prod_{k\ge1}(1-r_0^k)^{-1}.
\tag{11}
$$

This sharpens the sufficient condition \(r_0(1+\rho)/(1-\rho)<1\) obtained by bounding each cell separately without strict tangential weights. The prefactor in (10) may diverge as \(Q,U\uparrow1\), which is allowed in the fixed-radius rank-pressure problem.

For the full physical activities, the commuting condition is

$$
\frac{s^m+h^m-(sh)^m-z^m}{1-z^m}=r^m
\qquad(m\ge1),
$$

or equivalently equality of the power sums of the two three-letter alphabets \(\{s,h,rz\}\) and \(\{sh,z,r\}\). For \(0<s,h,z,r<1\), the first two modes already force

$$
\boxed{\qquad
(r=s,\ z=h)
\quad\text{or}\quad
(r=h,\ z=s).
\qquad}
\tag{12}
$$

Indeed, the first mode gives \(z=(s+h-sh-r)/(1-r)\). Substituting this into the second gives

$$
\frac{2(r-h)(h-1)(r-s)(s-1)}{r-1}=0,
$$

which proves (12); either branch satisfies every mode. Physical balancing then gives \(s=qu\) on the first branch and \(h=qu\) on the second. Thus the commuting ray does meet positive interior specializations, but it cannot keep both angular radii fixed strictly below one while both tangential radii approach one. The exact trace bound (11) therefore does not directly supply the common transverse radii required by the corner criterion.

## Scope

The special ray gives a complete scalar zero-pressure statement and an exact Ward damping inequality, with the full physical activities represented by the same operator \(\mathsf R_\xi\). The independent coefficient norm required by the corner criterion remains uncontrolled. The explicit degree-two obstruction rules out a positive semidefinite coefficient-kernel transfer for general negative activities, while (12) prevents the commuting activity identity from keeping both angular radii fixed as the tangential radii approach one. These failures do not disprove a more specialized physical coefficient inequality.
