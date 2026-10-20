# The physical rank-three continuous trace

Date: 2026-10-20. The complete rank-three period at its actual balanced regulator has a small, numerically nonzero remainder after subtracting the four order-three Hong--Liu groups:

$$
\mathcal I_3-\sum_{\omega\in\{1,\tau,\tau+1,\tau+2\}}\mathcal B_\omega
\simeq 0.00772138630715949+0.000629328283007021\,i.
\tag{1}
$$

Provided the four groups are isolated from the continuous fiber and the complete collision is nondegenerate, the new [global physical trace identity](finite-beta-global-koszul-trace.md) identifies this remainder with the proper continuous group; that identity awaits independent review. The degree-three classification below gives the support and explicit nondegeneracy criterion. At the actual parameter the four computed determinants are far from zero numerically, but this batch does not certify that criterion, and does not evaluate the collision derivative. Accordingly, (1) is reported as the numerical difference \(\mathcal I_3-\mathrm{HL}_4\), with its continuous-group identification conditional as stated. It is a fixed-rank evaluation, not a large-rank estimate.

This note also derives an explicit one-dimensional integral for the continuous trace under the compact reduced rank-one hypothesis of [adjunction](finite-beta-continuous-koszul-adjunction.md). The first normal derivative of the source enters that integral. The companion [period and jet calculation](finite-beta-continuous-period-jet.md) reduces it further to elliptic periods and finite residues.

Subsequent result: [the nonzero continuous-group certificate](finite-beta-rank-three-nonzero-continuous-group.md) now proves the stated nondegeneracy and compact-component conditions at this actual parameter and encloses (1) with error below \(6\times10^{-50}\) in each component. [The direct period evaluation](finite-beta-continuous-period-evaluation.md) resolves the same contribution through its elliptic period and source jets. The conditional wording above records the scope of the original calculation.

## Fiber classification

Use logarithmic quotient coordinates \(P=\log z_1\), \(Q=\log z_2\), and set, on the elliptic curve,

$$
q_1=Q,\qquad q_2=P-Q,\qquad q_3=-P.
\tag{2}
$$

The actual multipliers satisfy

$$
A_1=\frac{\mathcal R(q_2)}{\mathcal R(q_3)},\qquad
A_2=\frac{\mathcal R(q_1)}{\mathcal R(q_2)}.
\tag{3}
$$

Thus, away from the zero and pole divisor of \(\mathcal R\), a Bethe solution is precisely a triple of equal multiplier values with \(q_1+q_2+q_3=0\). The multiplier has degree three and its fiber divisor has Abel sum zero, as established in [continuous-branch grouping](finite-beta-continuous-branch-grouping.md).

* If the three points are distinct, they are the complete ordered fiber. This is the continuous branch.
* If exactly two are equal, write the triple as \((q,q,-2q)\), with \(q\ne-2q\). The third point of the degree-three divisor containing \(q,-2q\) must be \(q\), by its Abel sum. Hence \(q\) is a repeated fiber point, and the configuration belongs to the closure of that same continuous branch.
* If all three are equal, \(3q=0\). The eight nonzero points of \(E[3]\) give the four cyclic order-three groups. The identity gives the complete collision.

The unresolved zero/pole configurations add no new set-theoretic candidates. If the common multiplier tends to zero, all three points must belong to the divisor \(2[\alpha]+[-2\alpha]\), where \(\alpha\) is represented by \(p/v\). Their sum can be zero only for the three orderings of \((\alpha,\alpha,-2\alpha)\). The pole case gives their three inversions. The physical \(\alpha\) is not a torsion point of the orders that would permit the other triples. In the resolved chart \(u=w^2q\), each of these six bases has one nonzero transverse derivative at the finite target, as described in [the physical base resolution](finite-beta-physical-base-resolution.md). The exact continuous branch then supplies the local common divisor. These bases belong to its proper group.

This classifies the support; it does not replace the compact reduced rank-one condition needed to apply a smooth-curve formula at every point. If an exceptional collision or a nonreduced point remains in a chosen resolution, it is included in the proper complementary group rather than silently omitted from its trace.

At the complete collision, \(\mathcal R(0)=-1\), and the logarithmic Jacobian is \(D_0\begin{pmatrix}2&-1\\-1&2\end{pmatrix}\), where \(D_0=(\log\mathcal R)'(0)\). When \(D_0\ne0\), its local trace is zero because the three vector factors give a source zero of order six. The isolated-sector formulas below likewise require their indicated nonzero Jacobians. The displayed actual-parameter numerical evaluation finds those determinants well separated from zero; no separate interval proof is supplied here.

## Compact curve formula

Assume that the continuous group is represented by a smooth compact isolated curve \(C\) with \((f_1,f_2)=\mathcal I_C\), where \(f_i=1-A_i\). Work on a chart with

$$
f_1=h,\qquad f_2=h\phi(h,q),\qquad
\Omega=\omega(h,q)\,dh\wedge dq.
\tag{4}
$$

Write \(\phi_0=\phi|_C\), \(\phi_1=\partial_h\phi|_C\), \(\omega_0=\omega|_C\), \(\omega_1=\partial_h\omega|_C\), and \(B=1+|\phi_0|^2\). Let \(\rho_i\) be the smooth period coordinates in the canonical source descent. With the orientation \(dh\wedge dq\), the trace is

$$
\boxed{\mathfrak T_C=\frac1{2\pi i}\int_C\eta_C,}
\tag{5}
$$

where the chart expression is

$$
\begin{aligned}
\eta_C=dq\wedge\Bigg[
&\frac{\omega_0}{B}
\left(\bar\partial\rho_2-\overline{\phi_0}\bar\partial\rho_1\right)\\
&-\frac{\omega_1+\omega_0(\rho_1+\phi_0\rho_2)}{B^2}
\bar\partial\overline{\phi_0}
+\frac{2\omega_0\phi_1\overline{\phi_0}}{B^3}
\bar\partial\overline{\phi_0}
\Bigg].
\end{aligned}
\tag{6}
$$

At a zero of the first normal coefficient, use the second equation as normal coordinate. Formula (6) is the chart version of the invariant normal-residue construction below; it is not a prescription to integrate a singular first chart across such a point.

To derive it, write generally \(f=h b\), put \(s_i=\overline b_i/(|b_1|^2+|b_2|^2)\), and let

$$
k=s_1\bar\partial s_2-s_2\bar\partial s_1,
\qquad
M=e^{-\rho\cdot\ell}\Omega,
\qquad g_i=\frac{\ell_i}{f_i}.
$$

The compact Koszul contraction is \(H=\sigma-\sigma\bar\partial\sigma\), with \(\sigma=(s_1e_1+s_2e_2)/h\). Its degree-minus-two coefficient on the canonical source cocycle is

$$
(H\alpha)_{12}
=M\left[
\frac{s_1g_2\bar\partial\rho_2-s_2g_1\bar\partial\rho_1}{h}
+\frac{k}{h^2}\right].
\tag{7}
$$

Shrink the compact cutoff to the normal disk. The smooth highest component has vanishing volume. The collar term in (7) gives the normal residue: the simple pole uses the source restriction, while the double pole differentiates its coefficient once in the holomorphic normal direction. The complex volume reordering gives the minus sign in that normal residue. Substituting \(b=(1,\phi)\), \(g_i|_C=-1\), and

$$
\partial_h(e^{-\rho\cdot\ell}\omega)|_C
=\omega_1+\omega_0(\rho_1+\phi_0\rho_2)
$$

gives (6). The expression (7), defined by the global contraction off the curve, also gives its transition rule between normal charts. As a normalization check, the blowup of the identity map has \(f=(h,hq)\), \(\Omega=h\,dh\wedge dq\). Equation (6) becomes \(-dq\wedge d\bar q/(1+|q|^2)^2\), whose normalized integral is one.

For the actual source, all entries in (6) are explicit theta/gamma derivatives. Put \(a=d_2+d_3\), \(b=d'_2-d'_3\), and \(K=(\log W)'(q_2)-(\log W)'(q_3)\), where \(d_i=(\log\mathcal R)'(q_i)\). In the chart \(q=Q\),

$$
\omega_0=-\frac{\mathcal W_C}{a},\qquad
\omega_1=\omega_0\left(1-\frac K a+\frac b{a^2}\right),
\qquad \phi_0=-\frac{d_2}{a},
\tag{8}
$$
$$
\phi_1=-\frac12\left[
\frac{d_2^2-d'_2}{a^2}+\frac{d_2}{a}+\frac{d_2b}{a^3}
\right].
\tag{9}
$$

These follow by differentiating \(\partial_hP=-[(1-h)a]^{-1}\) at fixed \(Q\). They retain the complete source. In particular, replacing \(\omega_1\) by zero is not justified by knowing \(\mathcal W_C\).

## Exact period expression

At the actual rank-three regulator \(\delta=\beta/9\), set

$$
a_m=\frac{t^m+2v^m-(p^2/t)^m-2(p^2/v)^m-2p^m+2p^{2m}}
{m(1-p^m)^2}.
\tag{10}
$$

On the unit circle the full pair weight is

$$
W(x)=(1-x)(1-x^{-1})
\exp\!\left[\sum_{m\ge1}a_m(x^m+x^{-m})\right]
=\sum_{n\in\mathbb Z}w_nx^n.
\tag{11}
$$

Its Laurent series converges normally on a smaller annulus around that circle. Symmetry gives \(w_{-n}=w_n\). Taking the constant term of \(W(x)W(y)W(x/y)\) therefore proves the exact, absolutely convergent expression

$$
\boxed{\mathcal I_3=\frac{\mathcal I_1^2}{6}\sum_{n\in\mathbb Z}w_n^3.}
\tag{12}
$$

For \(\omega\in\{1,\tau,\tau+1,\tau+2\}\), put \(x_\omega=e^{2\pi i\omega/3}\), \(y_\omega=x_\omega^2\), and \(D(x)=d\log\mathcal R(x)/d\log x\). Define

$$
J_\omega=
[D(x_\omega)+D(x_\omega/y_\omega)]
[D(y_\omega)+D(x_\omega/y_\omega)]
-D(x_\omega/y_\omega)^2.
\tag{13}
$$

The two labelings in each quotient group give

$$
\boxed{
\mathcal B_\omega=
\frac{\mathcal I_1^2}{3}
\frac{W(x_\omega)W(y_\omega)W(x_\omega/y_\omega)}{J_\omega}.
}
\tag{14}
$$

The factor two multiplying \(\mathcal I_1^2/3!\) is explicit. No additional center factor is to be inserted in these quotient coordinates. Combining (12)--(14) with the global physical trace identity gives an exact convergent formula for the complementary proper trace, once those points are isolated. Under the compact reduced-curve hypothesis, its continuous part is also the integral (5), with physical normalization \(\mathcal I_1^2/6\).

## Numerical value

The [standalone evaluator](finite_beta_rank_three_continuous_trace.py) uses the complete elliptic-gamma product for (14), logarithmic differentiation for its Jacobian, and an arbitrary-precision FFT for (11)--(12). The completed run used 145 product terms, 45-digit parameter and sector arithmetic, 1400 logarithmic Fourier modes, and 60-digit Fourier arithmetic. The [recorded output](finite_beta_rank_three_continuous_trace.json) preserves the actual completed refinement; its printed sector sum limits the recorded subtraction to about 29 decimal places.

| Group | Contribution |
| --- | --- |
| \(\omega=1\) | \(-0.0212307033289041-0.0137445492120660i\) |
| \(\omega=\tau\) | \(8783.30357590805527-24045.77584128495437i\) |
| \(\omega=\tau+1\) | \(0.0320589164269664-0.0394458696610275i\) |
| \(\omega=\tau+2\) | \(-0.0178976765489907+0.0469491169101503i\) |
| Sum | \(8783.29650644460434-24045.78208258691731i\) |
| Complete period | \(8783.30422783091150-24045.78145325863430i\) |

The 512-point and 1024-point complete periods differ by less than \(2.7\times10^{-14}\); the 1024-point and 2048-point values differ by less than \(2.5\times10^{-34}\). These are convergence observations, not rigorous rounding or tail enclosures. The values of \(J_\omega\), in the same order as the table, are approximately \(7.4941-6.9044i\), \(-28.4858+108.9972i\), \(-9.7345-1.0305i\), and \(5.4520+11.9669i\).

The evaluated difference is nonzero at the numerical precision achieved. Its small size compared with the basic group does not imply a uniform suppression theorem. The general-rank question remains a signed estimate of the proper trace. The additional finite-rank step needed for an unconditional identification of (1) as the continuous-group value is a nondegeneracy certificate for the four torsion groups and the complete collision, together with the stated compact-curve hypotheses if formula (5) is used.
