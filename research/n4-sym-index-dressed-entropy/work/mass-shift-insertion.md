# Chiral-wall mass-shift insertion

Date: 2026-10-17. The generic-mass rank-one duality gives an exact characteristic-polynomial insertion identity. A compensated mass shift produces a rational magnetic insertion, but also moves a pole through the usual magnetic contour. The resulting residue is essential. A polynomial representative obtained from the one-hole quotient includes that residue automatically.

This note concerns the completed hyperbolic model of [wall-duality.md](wall-duality.md). It does not extend the result to the finite-\(\tau\) elliptic insertion or establish a bound for the original index.

## Generic mass

For \(n\ge3\), set \(K=n-1/2\), \(S=\sum_{a=1}^3\mu_a\), \(T=\sum_{a=1}^3\mu_a^2\), and

\[
Z_n(\boldsymbol\mu;L)[F]
=\frac1{n!}\int_{\mathcal C_e^n}
e^{-\pi iK\sum_jx_j^2-\pi iL\sum_jx_j}
D_n(x)^2\prod_{j,a}\Gamma_h(x_j+\mu_a)
F(e^{2\pi x_1},\ldots,e^{2\pi x_n})\,d^nx.
\tag{1}
\]

Write \(\zeta=e^{\pi i/12}\) and

\[
\begin{aligned}
A_n(\boldsymbol\mu,L)
={}&-(n+1)T+\frac12S^2+(2n-3)iS
-n^2+3n-\frac{11}{2}\\
&+\frac12L^2+L(S-3i),\\
\mathcal P_n(\boldsymbol\mu,L)
={}&\zeta^{n(n-1)}e^{\pi iA_n/2},\\
M_{\boldsymbol\mu,L}(y)
={}&e^{\pi iK y^2-\pi i(3i-L)y}
\prod_{a=1}^3\Gamma_h(i-\mu_a-y).
\end{aligned}
\tag{2}
\]

Then

\[
Z_n(\boldsymbol\mu;L)[1]
=\mathcal P_n(\boldsymbol\mu,L)
\int_{\mathcal C_m}M_{\boldsymbol\mu,L}(y)\,dy.
\tag{3}
\]

This follows by inverting [Benini–Closset–Cremonesi, equation (5.18)](https://arxiv.org/html/1108.5373#S5.SS4), with source electric rank one, magnetic rank \(n\), \(k=-K\), \((s_1,s_2)=(3,0)\), source masses \(i-\mu_a\), and source FI variable \(3i-L\). With \(\bar\mu=S/3\), the source flavor splitting contributes \(-(n+1)\sum_a(\mu_a-\bar\mu)^2\); adding this to the equal-mass expression gives (2). At equal masses, (2) reduces exactly to [wall-duality.md, equation (16)](wall-duality.md).

The initial domain is \(\mu_a\) close to \(ir_a\), \(0<r_a<1\), with \(\mathcal C_e=e^{-i\theta}\mathbb R\), \(\mathcal C_m=e^{i\theta}\mathbb R\), \(0<\theta<\pi/4\). Mass continuation includes the associated contour deformation.

## Single shift

Put

\[
z_j=e^{2\pi x_j},\qquad v=e^{2\pi y},\qquad
a_a=e^{-2\pi\mu_a},\qquad
R=e^{-\pi(L+S)},\qquad
P_a(z)=\prod_{j=1}^n(z_j-a_a).
\tag{4}
\]

The round hyperbolic-gamma recurrence is

\[
\frac{\Gamma_h(x+\mu+i)}{\Gamma_h(x+\mu)}
=-2i\sinh\pi(x+\mu)
=-i e^{\pi\mu}z^{-1/2}(z-e^{-2\pi\mu}).
\tag{5}
\]

Consequently, the simultaneous shift \(\mu_a\mapsto\mu_a+i\), \(L\mapsto L+i\) cancels the half-integral determinant factor and gives

\[
Z_n(\boldsymbol\mu;L)[P_a]
=(-i e^{\pi\mu_a})^{-n}
Z_n(\boldsymbol\mu+i e_a;L+i)[1].
\tag{6}
\]

Thus the FI shift is \(\xi\mapsto\xi+i/2\) when \(L=2\xi\). The contact-phase change and magnetic weight ratio are

\[
\begin{aligned}
\Delta A_n&=5-n+2i[S+L-(n+1)\mu_a],\\
\frac{M_{\boldsymbol\mu+i e_a,L+i}(y)}
{M_{\boldsymbol\mu,L}(y)}
&=\frac{-i e^{-\pi\mu_a}}{v-a_a}.
\end{aligned}
\tag{7}
\]

All scalar phases cancel between (6) and (7), leaving

\[
\boxed{
Z_n(\boldsymbol\mu;L)[P_a]
=\mathcal P_n(\boldsymbol\mu,L)R
\int_{\mathcal C_m^{(a)}}
\frac{M_{\boldsymbol\mu,L}(y)}{v-a_a}\,dy.
}
\tag{8}
\]

Here \(\mathcal C_m^{(a)}\) is the analytically continued contour, not automatically the original line \(\mathcal C_m\).

## Crossed pole

During \(\mu_a\mapsto\mu_a+i\), the magnetic pole initially at \(i-\mu_a\) ends at \(-\mu_a\). The continued contour remains below this pole. In the initial domain described after (3), returning the contour to \(\mathcal C_m\) gives

\[
\boxed{
Z_n(\boldsymbol\mu;L)[P_a]
=\mathcal P_nR\left[
\int_{\mathcal C_m}\frac{M_{\boldsymbol\mu,L}(y)}{v-a_a}\,dy
+\frac{i}{a_a}M_{\boldsymbol\mu,L}(-\mu_a)
\right].
}
\tag{9}
\]

The sign is positive: the contour below the pole, followed by the reversed contour above it, is positively oriented. Explicitly,

\[
M_{\boldsymbol\mu,L}(-\mu_a)
=e^{\pi iK\mu_a^2+\pi i(3i-L)\mu_a}
\prod_{b\ne a}\Gamma_h(i+\mu_a-\mu_b).
\tag{10}
\]

The residue is generically nonzero. At equal masses its gamma product is one because \(\Gamma_h(i)=1\). The poles of \((v-a_a)^{-1}\) at \(-\mu_a-ij\), \(j\ge1\), are canceled by zeros of the selected unshifted gamma factor, so only \(-\mu_a\) is crossed in this single-shift identity.

## Polynomial representative

Let

\[
Q(v)=v^{n-2}\prod_{b=1}^3(v-a_b)-(-1)^nR.
\tag{11}
\]

This is the one-body polynomial of [wall-duality.md, equation (27)](wall-duality.md). When the \(n\) occupied roots omit one root \(v\), their characteristic polynomial at \(a_a\) equals

\[
P_a=\frac{R}{v-a_a}
=p_a(v),\qquad
p_a(v)=(-1)^n v^{n-2}\prod_{b\ne a}(v-a_b),
\qquad Q(v)=0.
\tag{12}
\]

The difference away from the roots is

\[
p_a(v)-\frac{R}{v-a_a}
=(-1)^n\frac{Q(v)}{v-a_a}.
\tag{13}
\]

The magnetic recurrence is

\[
\frac{M(y-i)}{M(y)}
=\frac{v^{n-2}\prod_b(v-a_b)}{(-1)^nR}
=1+\frac{Q(v)}{(-1)^nR}.
\tag{14}
\]

For a Laurent-polynomial insertion, the downward contour translation in (14) crosses no poles of \(M\), so the magnetic functional annihilates every Laurent multiple of \(Q\). Applying the same translation with \((v-a_a)^{-1}\) does cross the pole at \(-\mu_a\), and gives

\[
\int_{\mathcal C_m}M(y)p_a(v)\,dy
=R\left[
\int_{\mathcal C_m}\frac{M(y)}{v-a_a}\,dy
+\frac{i}{a_a}M(-\mu_a)
\right].
\tag{15}
\]

Therefore (9) is exactly equivalent to the polynomial insertion identity

\[
\boxed{
Z_n(\boldsymbol\mu;L)[P_a]
=\mathcal P_n\int_{\mathcal C_m}M(y)p_a(v)\,dy.
}
\tag{16}
\]

Replacing a polynomial representative by a rationally equal function on the roots can change a fixed-contour integral, because the rational denominator introduces poles. Equation (15) exhibits the correction explicitly.

## Multiple shift

For integers \(k_a\ge0\), put \(r=\sum_a k_a\). The shift \(\mu_a\mapsto\mu_a+ik_a\), \(L\mapsto L+ir\) gives

\[
\boxed{
Z_n(\boldsymbol\mu;L)\left[\prod_aP_a^{k_a}\right]
=\mathcal P_nR^r
\int_{\mathcal C_m^{(\boldsymbol k)}}
M(y)\prod_a(v-a_a)^{-k_a}\,dy.
}
\tag{17}
\]

The integer-shift gamma signs \((-1)^{k_a(k_a-1)/2}\), the FI factors, and the contact phases cancel exactly. A useful algebraic check is

\[
\begin{aligned}
\Delta A_n={}&2i\left[r(S+L)-(n+1)\sum_a k_a\mu_a\right]\\
&+(n+1)\sum_a k_a^2-2r^2+2(3-n)r.
\end{aligned}
\tag{18}
\]

On the original magnetic contour, (17) is accompanied by the finite crossed-pole ladder. Before cancellations by zeros of the unshifted weight, the possible new poles for flavor \(a\) are \(y=-\mu_a-ij\), \(0\le j\le k_a-1\). Coincident masses can reduce pole multiplicities through those zeros; they do not justify omitting the continuation prescription.

Mass shifts alone generate only the three characteristic values \(P_a\), not all symmetric polynomials as functions of arbitrary \(z_1,\ldots,z_n\). On the finite one-hole quotient, each \(P_a=R/(v-a_a)\) is injective on distinct roots and therefore generates the quotient algebra. For arbitrary symmetric Laurent insertions, the determinant/FI-shift method is cleaner: it gives a Laurent-polynomial function of the hole variable and avoids the rational insertion poles displayed above.

## Verification

The equal-mass reduction of (2), the single-shift difference in (7), and the multiple-shift difference in (18) were checked by symbolic algebra. Equations (14) and (15) also provide a direct contour derivation of the residue correction, independently of the contact-phase calculation. No large-rank estimate for the full finite-\(\tau\) insertion is asserted.
