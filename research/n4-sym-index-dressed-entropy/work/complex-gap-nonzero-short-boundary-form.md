# Finite-part boundary form for the nonzero short target

Date: 2026-10-22. The nonzero direct short determinant has an exact two-endpoint boundary formulation on the fixed interval. Its target value fixes a nonreal off-diagonal entry of the finite-part boundary matrix. The two diagonal entries remain in the Green identity, including for the combination analytic at the moving cusp. This is an exact reduction and an identified gap, not a new exclusion theorem.

## Normalization

Let \(\operatorname{Im}m>0\), \(h\ne0\), and use the [fixed collision coordinate](complex-gap-collision-energy-pinning.md):

$$
Y'=\frac{V}{p(t)},\qquad
V'=\frac{hY}{t-m},\qquad
p(t)=t(1-t),\qquad 0<t<1.
\tag{1}
$$

Write \(f_0=(Y_0,V_0)^{\mathsf T}\) and \(f_1=(Y_1,V_1)^{\mathsf T}\) for the endpoint-analytic columns, both normalized by \((Y,V)=(1,0)\) at their respective endpoints. Continue them along the real interval and put

$$
S=\det(f_1,f_0).
\tag{2}
$$

Thus \(V_0(1)=S\) and \(V_1(0)=-S\). For \(S\ne0\), define the finite parts

$$
A=\lim_{t\downarrow0}\bigl(Y_1(t)+S\log t\bigr),
\qquad
D=\lim_{t\uparrow1}\bigl(Y_0(t)+S\log(1-t)\bigr).
\tag{3}
$$

The logarithms in (3) are real on the integration interval. Frobenius expansion of (1) gives the displayed finite limits, with remainders \(O(t\log t)\) and \(O((1-t)\log(1-t))\), respectively. In particular, the logarithmic solutions are square integrable with respect to the bounded weight \(|t-m|^{-1}\).

## Boundary matrix

For an arbitrary solution \(Y=\alpha Y_0+\beta Y_1\), write

$$
\begin{aligned}
Y(t)&=v_0\log t+b_0+o(1),&&t\downarrow0,\\
Y(t)&=-v_1\log(1-t)+b_1+o(1),&&t\uparrow1.
\end{aligned}
\tag{4}
$$

Here \(v_0=V(0)=-\beta S\), \(v_1=V(1)=\alpha S\), \(b_0=\alpha+\beta A\), and \(b_1=\alpha D+\beta\). The outward flux vector and finite-part value vector consequently obey

$$
q=\begin{pmatrix}-v_0\\v_1\end{pmatrix},\qquad
b=\begin{pmatrix}b_0\\b_1\end{pmatrix},\qquad
\boxed{b=Mq,\qquad
M=\frac1S\begin{pmatrix}A&1\\1&D\end{pmatrix}.}
\tag{5}
$$

This matrix is symmetric. Its symmetry is the bilinear Lagrange relation; it does not assert that the matrix is Hermitian.

## Green identity

Eliminating \(V\) from (1) gives

$$
(pY')'=\frac{h}{t-m}Y.
\tag{6}
$$

Integrating (6) against \(\overline Y\) on \([\delta,1-\delta]\) gives

$$
\int_\delta^{1-\delta}\frac{h}{t-m}|Y|^2\,dt
=[V\overline Y]_\delta^{1-\delta}
-\int_\delta^{1-\delta}p|Y'|^2\,dt.
\tag{7}
$$

The energy integral is real. The divergent part of the endpoint term is
\(-(|v_0|^2+|v_1|^2)\log\delta\), also real. Taking imaginary parts and then the limit therefore proves the finite exact identity

$$
\boxed{
-\operatorname{Im}(q^*Mq)
=\int_0^1\operatorname{Im}\!\left(\frac{h}{t-m}\right)|Y(t)|^2\,dt.
}
\tag{8}
$$

No finite-part regularization of the right side is needed. In terms of \(m=x+iy\), \(h=u+iv\),

$$
\operatorname{Im}\!\left(\frac{h}{t-m}\right)
=\frac{uy+v(t-x)}{|t-m|^2}.
\tag{9}
$$

Equivalently, for the row vector
\(U(t)=S^{-1}(Y_1(t),Y_0(t))\),

$$
\boxed{
-\frac{M-M^*}{2i}
=\int_0^1\frac{uy+v(t-x)}{|t-m|^2}
U(t)^*U(t)\,dt.
}
\tag{10}
$$

Equation (10) follows from (8) for every \(q\). The coefficient in (9) can change sign in the remaining target sector, so (10) is not automatically a positive-kernel identity there.

## Target specialization

Use \(R=D_{\rm r}\), \(C=D_{\rm c}\), \(\sigma=2\pi i\), and \(\kappa=1/(4\pi^2)\). In the upper \(m\) half-plane, the nonzero direct short class is \(\chi_2\), with the exact [marked conditions](complex-gap-infinite-modulus-natural-scale.md)

$$
R^2=C^2,\qquad hC^2=-\kappa,\qquad
R+\sigma CS=0.
\tag{11}
$$

Put \(\varepsilon=R/C\in\{1,-1\}\). Then

$$
S=\frac{\varepsilon i}{2\pi},\qquad
M=-\varepsilon2\pi i
\begin{pmatrix}A&1\\1&D\end{pmatrix},
\tag{12}
$$

and

$$
-\frac{M-M^*}{2i}
=\varepsilon2\pi
\begin{pmatrix}\operatorname{Re}A&1\\1&\operatorname{Re}D\end{pmatrix}.
\tag{13}
$$

In particular, the full matrix in (12) is never Hermitian: its symmetric off-diagonal entries are nonzero and purely imaginary. This does not rule out an individual isotropic boundary vector or a different boundary realization; it prevents silently treating (5) itself as a selfadjoint endpoint relation at the target.

Let \(f_m\) be the canonical column analytic at \(t=m\), normalized by \((Y,V)=(0,1)\), with the same marked continuation used for \(R\) and \(C\). The determinant definitions are

$$
R=\det(f_m,f_0),\qquad C=\det(f_1,f_m).
$$

Since \(S\ne0\), linear algebra gives

$$
\boxed{
f_m=\frac C S\bigl(f_0+\varepsilon f_1\bigr).
}
\tag{14}
$$

For \(\Psi=f_0+\varepsilon f_1\), its second component satisfies

$$
V_\Psi(0)=-\frac{i}{2\pi},\qquad
V_\Psi(1)=\frac{\varepsilon i}{2\pi},\qquad
q_\Psi=\frac{i}{2\pi}\begin{pmatrix}1\\\varepsilon\end{pmatrix}.
\tag{15}
$$

Substitution in (8) yields

$$
\boxed{
\int_0^1\operatorname{Im}\!\left(\frac h{t-m}\right)|Y_\Psi|^2\,dt
=\frac{\varepsilon}{2\pi}
\operatorname{Re}(A+D+2\varepsilon).
}
\tag{16}
$$

The central amplitude in (11) fixes

$$
\left|\frac C S\right|^2=\frac1{|h|}.
$$

Consequently the canonically normalized moving-cusp column obeys

$$
\int_0^1\operatorname{Im}\!\left(\frac h{t-m}\right)|Y_m|^2\,dt
=\frac{\varepsilon}{2\pi|h|}
\operatorname{Re}(A+D+2\varepsilon).
\tag{17}
$$

The amplitude condition supplies this scale factor; it does not cancel the unknown finite parts.

## Short-pair trace

There is also an exact transfer constraint. In the basis \((f_0,f_1)\), the positive endpoint monodromies at the target are

$$
M_0=\begin{pmatrix}1&\varepsilon\\0&1\end{pmatrix},\qquad
M_1=\begin{pmatrix}1&0\\\varepsilon&1\end{pmatrix}.
\tag{18}
$$

Indeed, their rank-one formulas are
\(M_0=I+\sigma f_0f_0^{\mathsf T}\Omega\) and
\(M_1=I-\sigma f_1f_1^{\mathsf T}\Omega\), with
\(\Omega=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\), and \(-\sigma S=\varepsilon\). Hence

$$
\boxed{
\operatorname{tr}(M_1M_0)=3,\qquad
\operatorname{spec}(M_1M_0)
=\left\{\frac{3+\sqrt5}{2},\frac{3-\sqrt5}{2}\right\}.
}
\tag{19}
$$

This is hyperbolic short-pair monodromy. It supplies no unit-modulus Floquet vector for the direct short pair.

## Remaining gap

The direct zero determinant has an endpoint-regular Dirichlet solution and a boundary-free energy identity. Equations (15)–(17) show exactly what changes for the nonzero target: the analytic-at-\(m\) solution has nonzero endpoint flux, and its finite boundary contribution is
\(\varepsilon\operatorname{Re}(A+D+2\varepsilon)/(2\pi)\).

Vanishing of that contribution would require the additional statement

$$
\operatorname{Re}(A+D+2\varepsilon)=0.
\tag{20}
$$

No proof of (20), or a useful sign bound replacing it, follows from the present derivation. A global exclusion by this fixed-interval route therefore still needs control of the actual finite parts \(A,D\), or a different exact boundary realization. The reflected lower-half-plane class has the coefficient-conjugate formulation. No nonzero-target exclusion is asserted here.
