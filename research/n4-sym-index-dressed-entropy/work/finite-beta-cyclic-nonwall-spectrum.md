# Uniform physical spectrum at a nonwall cyclic cusp

Date: 2026-10-22. Every nonwall cyclic quotient has nonzero transverse Fourier coefficients at the actual balanced regulator, uniformly over the slope and every nonzero character, for all sufficiently large ranks. The physical determinant product has the same quadratic modular-height term as the exact zero-regulator product, with a uniform \(O(k\log k)\) remainder.

The proof treats arbitrary growing reduced cusp labels. Its small-nome estimate is uniform down to the character endpoint: after the simple spectral pole is cleared, both the leading factor and its remainder have the same fifth-order zero. Consequently a logarithmic-height transition between two incompatible error estimates is not needed. The bounded-height region is supplied by [the physical compact-modulus theorem](finite-beta-cyclic-thick-spectrum.md).

The wall class, in which the reduced flavor has zero radial coordinate modulo five, is outside this theorem. The result concerns the restricted transverse determinant; it does not estimate the complete first normal class or compact proper trace. The new deductions await independent review.

## Statement

Keep \(\tau=-1/10+i/(2\sqrt{15})\), \(y=\operatorname{Im}\tau\), \(\beta=2\pi y\), and

$$
H_s=\left\langle e^{2\pi i(\tau+s)/k}\right\rangle,
\qquad N=3k,\qquad \delta_k=\frac{\beta}{9k^2}.
\tag{1}
$$

Choose a reduced quotient modulus \(Z\), with short original period \(\omega=w/k\), and write

$$
w=m\tau+r,\qquad r\equiv ms\pmod k,\qquad
\mathfrak h=\operatorname{Im}Z=\frac{ky}{|w|^2}.
\tag{2}
$$

The bottom row of the reduction matrix is primitive, as specified in [the exact torsion-spectrum theorem](finite-beta-cyclic-torsion-spectrum.md). Assume

$$
m\not\equiv0\pmod5.
\tag{3}
$$

Let \(c_{k,n}(\delta)\) be the coefficient of \((\lambda+1)^2/\lambda\) in the full three-by-three Fourier determinant, and let \(C_{\perp,k}(\delta)=\prod_{n=1}^{k-1}c_{k,n}(\delta)\). There are absolute positive constants \(c,C,k_0\) such that

$$
\boxed{
c\le\left|\frac{c_{k,n}(\delta_k)}{c_{k,n}(0)}\right|\le C,
\qquad k\ge k_0,\quad 1\le n<k,
}
\tag{4}
$$

uniformly over all nonwall slopes. In particular all these actual coefficients are nonzero. Also

$$
\boxed{
\log|C_{\perp,k}(\delta_k)|
=-\frac{\pi y\kappa_m}{|m\tau+r|^2}k^2+O(k\log k),
\quad
\kappa_m=
\begin{cases}
2/5,&m\equiv\pm1\pmod5,\\
0,&m\equiv\pm2\pmod5.
\end{cases}
}
\tag{5}
$$

The remainder is uniform in \(k,s,m,r\) for the chosen reduction. More specifically,

$$
\log|C_{\perp,k}(\delta_k)|
-\log|C_{\perp,k}(0)|=O(k).
\tag{6}
$$

Thus every fixed nonwall cusp has the physical determinant rate already suggested by the zero-regulator formula. The same assertion, with its uniform error, remains valid when both \(|w|\) and \(\mathfrak h\) grow.

## Exact reduced character

Use unitary character coordinates

$$
\chi(1)=e^{2\pi iu},\qquad \chi(Z)=e^{2\pi iv},\qquad
\xi=uZ-v,\qquad t=e^{2\pi i\xi},\qquad P=e^{2\pi iZ}.
\tag{7}
$$

Choose \(0\le u<1\). At a nontrivial character, \(t\notin P^{\mathbb Z}\). The exact character reduction in the compact-modulus theorem gives

$$
A=A_0e^\eta,\qquad b=b_0e^{u\eta},\qquad
A_0^5=P^\nu,\qquad b_0^5=t^\nu,
$$
$$
\eta=-\frac{\beta}{18kw},\qquad
\nu\equiv2m\pmod5,\qquad 1\le\nu\le4.
\tag{8}
$$

The roots in (8) retain the flavor lift and character phase. They are not arbitrary principal powers. The uniform bound \(|\eta|\le C/k\) follows from the positive shortest-vector length of the fixed original lattice.

Replacing the flavor by its inverse, followed by a quotient period shift, sends

$$
(A,b)\longmapsto(P/A,t/b).
\tag{9}
$$

It changes \(\nu\) to \(5-\nu\), \(\eta\) to \(-\eta\), and the coefficient by a sign: the logarithmic pair kernel changes sign, while \((\lambda+1)^2/\lambda\) is invariant under \(\lambda\mapsto\lambda^{-1}\). It is therefore enough to treat \(\nu=1,2\).

For \(\nu=1\), set \(T=A_0\), \(x=b_0\). For \(\nu=2\), the phase-compatible definitions are

$$
T=A_0^3/P,\qquad x=b_0^3/t.
\tag{10}
$$

In either case,

$$
T^5=P,\qquad x^5=t,\qquad Y=T/x,\qquad
A=T^\nu e^\eta,\qquad b=x^\nu e^{u\eta}.
\tag{11}
$$

Thus \(|x|=|P|^{u/5}\), \(|Y|=|P|^{(1-u)/5}\). The exact symmetry \((b,t)\mapsto(A/b,P/t)\) permits restriction to \(0\le u\le1/2\). In that range \(|Y|\le|P|^{1/10}\).

## Endpoint factor

Define

$$
\mathfrak a_1(x,z)=
\frac{(1-xe^z)^4(1-xe^{-4z})}{1-x^5},
\qquad
\mathfrak a_2(x,z)=
\frac{(1-xe^{-2z})^3(1-xe^{3z})^2}{1-x^5}.
\tag{12}
$$

For all sufficiently large fixed \(\mathfrak h_*\), all \(\mathfrak h\ge\mathfrak h_*\), and sufficiently small \(|\eta|\), the normalized coefficient \(\mathscr C\) of the compact-modulus theorem satisfies, uniformly in the nontrivial unitary character,

$$
\boxed{
\mathscr C=
\mathfrak a_1(x,u\eta)\mathfrak a_1(Y,(1-u)\eta)
\left[1+O(|P|^{1/20})\right],\qquad \nu=1,
}
\tag{13}
$$

$$
\boxed{
\mathscr C=
T e^{-2\eta}
\mathfrak a_2(x,u\eta)\mathfrak a_2(Y,(1-u)\eta)
\left[1+O(|P|^{1/20})\right],\qquad \nu=2.
}
\tag{14}
$$

The physical coefficient is \(c_{k,n}=\omega^{-3}\mathscr C\). The error constants are independent of \(k,w,\arg P\), and the character. In particular, (13)–(14) are relative estimates at the endpoint, rather than absolute entry estimates divided by an uncontrolled small determinant.

The remainder of the note proves this uniformity. At zero regulator, both endpoint factors in (12) reduce to \((1-x)^5/(1-x^5)\). Their different regulator exponents are essential.

## Exact coefficient and pole cancellation

Use the all-flavor coefficient from the compact-modulus theorem:

$$
v_j=b^j\mathcal K_P(A^j,t)-b^{-j}\mathcal K_P(A^{-j},t),
\qquad 1\le j\le4,
$$
$$
\mathcal K_P(z,t)=
\frac{(P;P)_\infty^2\theta(zt;P)}{\theta(z;P)\theta(t;P)}.
\tag{15}
$$

With \(\ell_P(z)=z\partial_z\log\theta(z;P)\), put

$$
d_0=1+2\ell_P(A^2)-4\ell_P(A),\qquad
d_1=\ell_P(A^3)+\ell_P(A)-2\ell_P(A^2),
$$
$$
d_2=\ell_P(A^4)+2\ell_P(A)-2\ell_P(A^3)-\frac12,
$$
$$
U=d_0+v_2-2v_1,\qquad
E=2d_1+v_3-2v_2+v_1,\qquad
V=2d_2+v_4-2v_3+2v_1.
$$
$$
S=E^2-2U^2-UV,\qquad
c_t=-\frac{\theta(A^4;P)\theta(A;P)^2}
{(P;P)_\infty^2\theta(A^3;P)^2},\qquad
\mathscr C=S/c_t.
\tag{16}
$$

The inversion identity for \(\mathcal K\) also gives the symmetric form

$$
v_j=b^j\mathcal K_P(A^j,t)
+(A/b)^j\mathcal K_P(A^j,P/t).
\tag{17}
$$

This proves the symmetry used after (11).

There are two exact cancellations near \(t=b=1\). Write \(z=\log t\), \(B=\log b\). The expansion

$$
\mathcal K_P(A^j,e^z)
=-z^{-1}+\frac12-\ell_P(A^j)+O(z)
\tag{18}
$$

shows that each of \(U,E,V\) starts in total degree two in \((B,z)\), allowing the term \(B^3/z\). The terms linear in \(B/z\) and the constant terms cancel identically for every flavor, and inversion makes the remaining expression even under \((B,z)\mapsto(-B,-z)\).

The quadratic spectral pole of \(S\) cancels identically as well. If \(L_j=b^j-b^{-j}\), its coefficient is

$$
(-L_3+2L_2-L_1)^2
-2(-L_2+2L_1)^2
-(-L_2+2L_1)(-L_4+2L_3-2L_1)=0.
\tag{19}
$$

Consequently \(zS\) is holomorphic near \((B,z)=(0,0)\), and

$$
\boxed{zS\in(B,z)^5.}
\tag{20}
$$

This is an ideal-membership statement, not only an estimate on one path. Indeed every term of \(S\) has total degree at least four; (19) removes its only possible order-two denominator, so multiplication by \(z\) gives a holomorphic series with no term below total degree five. The coefficients vary holomorphically in any flavor/nome chart where the displayed theta denominators are units.

## The radial-one analytic chart

For \(\nu=1\), use independent variables \(x,Y,h,j_0\) with

$$
P=(xY)^5,\qquad A=xYhj_0,\qquad b=xh,\qquad t=x^5.
\tag{21}
$$

The physical specialization is \(h=e^{u\eta}\), \(j_0=e^{(1-u)\eta}\). For \(|x|<1+\epsilon_0\), \(|Y|<\epsilon_0\), and \(h,j_0\) close to one, \(c_t\) is an analytic unit with limit \(-1\) at \(Y=0\). After multiplication by \(1-x^5\), \(\mathscr C\) is holomorphic on this fixed domain.

These assertions follow directly from the theta products. For \(1\le j\le4\), both \(A^j\) and \(P/A^j\) have positive powers of \(xY\). In \(b^j\theta(A^jt;P)\), the only initially negative power of \(x\) comes from \(1-P/(A^jt)\); multiplication by \(b^j\) cancels it. Every later product layer has nonnegative powers. The same argument applies to the second term of (17). The only spectral denominators are \(1-x^5\) and \(1-Y^5\), the latter a unit here. Identity (19) reduces the possible double pole to a simple pole. Normal convergence on a slightly larger domain gives uniform analytic bounds.

At \(Y=0\),

$$
v_j=\frac{b^j-tb^{-j}}{1-t},\qquad
(d_0,d_1,d_2)=(1,0,-1/2).
$$

Substitution and factorization give exactly

$$
\left.\mathscr C\right|_{Y=0}
=\frac{(1-b)^4(1-t/b^4)}{1-t}
=\mathfrak a_1(x,\log h).
\tag{22}
$$

Thus the difference between \(\mathscr C\) and
\(\mathfrak a_1(x,\log h)\mathfrak a_1(Y,\log j_0)\), after clearing \(1-x^5\), is divisible by \(Y\).

Near \((x,h)=(1,1)\), the coordinates \((B,z)=(\log x+\log h,5\log x)\) are nonsingular. Equation (20) says that the same cleared difference belongs to \((x-1,h-1)^5\). Since \(Y\) is an independent variable, division by \(Y\) preserves this ideal membership. Therefore the difference is bounded by

$$
C|Y|\bigl(|x-1|+|h-1|\bigr)^5.
\tag{23}
$$

At the other four roots of \(x^5=1\), the cleared axis numerator is a unit. Away from these five points, ordinary analytic bounds apply. These finitely many regions cover \(|x|\le1\).

## The radial-two analytic chart

For \(\nu=2\), introduce independent variables \(X,Y_2,H_1,H_2\):

$$
P=(H_1H_2)^2(XY_2)^{10},\qquad
A=H_1H_2(XY_2)^4,\qquad
b=H_1X^4,\qquad t=H_1^2X^{10}.
\tag{24}
$$

At the physical specialization,

$$
X=e^{-u\eta}\sqrt x,\qquad
Y_2=e^{-(1-u)\eta}\sqrt Y,\qquad
H_1=e^{5u\eta},\qquad H_2=e^{5(1-u)\eta}.
\tag{25}
$$

Choose the square roots compatibly; the final coefficient is independent of their signs. The simple-pole coefficient factors exactly as

$$
c_t=(XY_2)^{-2}\widetilde c_t,
$$
$$
\widetilde c_t=
\frac{\theta((H_1H_2)^2(XY_2)^6;P)
\theta(H_1H_2(XY_2)^4;P)^2}
{(P;P)_\infty^2\theta(H_1H_2(XY_2)^2;P)^2}.
\tag{26}
$$

Thus \(\widetilde c_t\) is an analytic unit with axis value one. Define \(Q=\mathscr C/(X^2Y_2^2)=S/\widetilde c_t\).

For \(j=1,2,3,4\), let

$$
(r_j,e_j)=(4,1),(8,2),(2,1),(6,2),\qquad
Z_j=(H_1H_2)^{e_j}(XY_2)^{r_j}.
$$

One theta-period reduction of the third and fourth flavor powers gives

$$
v_j=H_1^{e_j}X^{r_j}\mathcal K_P(Z_j,t)
+H_2^{e_j}Y_2^{r_j}\mathcal K_P(Z_j,P/t).
\tag{27}
$$

As in the preceding chart, the first backward theta factor is the only one with an initially negative power, and its prefactor cancels that power. Since \(2\le r_j\le8\), all later layers have nonnegative powers. Consequently \((1-H_1^2X^{10})Q\) is holomorphic on a fixed domain

$$
|X|<1+\epsilon_0,\qquad |Y_2|<\epsilon_0,
\qquad |H_1-1|,|H_2-1|<\epsilon_0.
\tag{28}
$$

The second spectral factor \(1-H_2^2Y_2^{10}\) is a unit. All other flavor and product denominators are units. Identity (19) again clears the possible double spectral pole.

At \(Y_2=0\), the constants are \((d_0,d_1,d_2)=(1,-1,1/2)\), while

$$
v_j=\frac{H_1^{e_j}X^{r_j}-H_1^{2-e_j}X^{10-r_j}}
{1-H_1^2X^{10}}.
$$

The exact axis identity is

$$
\boxed{
Q(X,0,H_1,H_2)=
\frac{(1-X^2)^3(1-H_1X^2)^2}{1-H_1^2X^{10}}
=:\mathfrak a(X,H_1).
}
\tag{29}
$$

Therefore \((1-H_1^2X^{10})[Q-\mathfrak a(X,H_1)\mathfrak a(Y_2,H_2)]\) is divisible by \(Y_2\). At \((X,H_1)=(\pm1,1)\), the logarithmic coordinates are

$$
z=10\log(\pm X)+2\log H_1,\qquad
B=4\log(\pm X)+\log H_1.
$$

Their Jacobian is nonzero. Equation (20) and (26) imply that the cleared difference belongs to \((X\mp1,H_1-1)^5\), including after division by \(Y_2\). Hence its bound is

$$
C|Y_2|\bigl(|X\mp1|+|H_1-1|\bigr)^5.
\tag{30}
$$

At the other eight roots among the ten spectral-pole locations, the cleared axis numerator is nonzero. Together with the regular complement, these neighborhoods cover \(|X|\le1\).

The rational identities (19), (22), and (29) are reproduced by [finite_beta_cyclic_nonwall_identity.py](finite_beta_cyclic_nonwall_identity.py).

## Uniform division on the physical path

It remains to compare (23) and (30) with their actual leading zeros. Put \(q_0=2\pi\mathfrak h/5\). For \(0\le u\le1\),

$$
|x|=e^{-q_0u},\qquad
|1-x|\ge1-e^{-q_0u}.
\tag{31}
$$

For any fixed coefficient \(c_0\in\{1,-4,-2,3\}\), sufficiently small \(|\eta|\), and \(\mathfrak h\ge\mathfrak h_*\),

$$
\left|\frac{x(e^{c_0u\eta}-1)}{1-x}\right|
\le C|\eta|.
\tag{32}
$$

To obtain a uniform constant, split \(q_0u\le1\) and \(q_0u\ge1\); in the first region \(u/(1-|x|)\le C/q_0\), and in the second the denominator is bounded below. Thus every numerator factor in (12) is comparable to \(1-x\). It is nonzero: when \(u>0\), its perturbed argument has modulus below one; when \(u=0\), the perturbation vanishes and a zero would be the trivial character.

In the radial-one endpoint region, \(|h-1|\le C|\eta||1-x|\), so (23) divided by the leading numerator is \(O(|Y|)\). In the radial-two endpoint region, (25), (32) give

$$
|X\mp1|+|H_1-1|\le C|1-x|,
$$

and both \(1-X^2\) and \(1-H_1X^2\) are comparable to \(1-x\). Thus (30) divided by the leading numerator is \(O(|Y_2|)\). At every other spectral-pole or regular region the axis numerator is a unit and gives the same bound directly.

For \(u\le1/2\),

$$
|Y|\le|P|^{1/10},\qquad
|Y_2|\le e^{|\eta|}|P|^{1/20}.
\tag{33}
$$

The small-axis factor is uniformly bounded above and away from zero. Finally \(X^2Y_2^2=Te^{-2\eta}\). Equations (23), (30), and (33) therefore prove the relative estimates (13)–(14), including all endpoint characters and all complex phases.

## Physical product and scope

Comparison of the endpoint factors with their zero-regulator values is uniform:

$$
\log\frac{\mathfrak a_\nu(x,u\eta)}{\mathfrak a_\nu(x,0)}
=O(|\eta|^2),\qquad \nu=1,2.
\tag{34}
$$

Here the logarithm is continued from \(\eta=0\). The first derivative vanishes because the weighted exponent sums in (12) are \(4-4=0\) and \(-6+6=0\). The second derivative is bounded using (32). The same estimate applies to the \(Y\) endpoint.

Choose the fixed height \(\mathfrak h_*\) large enough that the remainders in (13)–(14) have modulus below \(1/4\). Comparing with their \(\eta=0\) counterparts gives a uniform upper and lower bound for the coefficient ratio, and

$$
\left|\log\left|\frac{c_{k,n}(\delta_k)}{c_{k,n}(0)}\right|\right|
\le C\bigl(|\eta|+|P|^{1/20}\bigr),
\qquad \mathfrak h\ge\mathfrak h_*.
\tag{35}
$$

For \(\mathfrak h\le\mathfrak h_*\), the compact-modulus theorem gives the stronger uniform ratio \(1+O(k^{-3/2})\). These two regions overlap at a fixed height and cover every nonwall slope. Since \(|\eta|\le C/k\), summing (35) and the compact-region estimate proves (4) and (6). The exact zero-regulator modular-height formula then proves (5).

There is also a useful individual bound. Let \(q_m=1\) for \(m\equiv\pm1\pmod5\), and \(q_m=0\) for \(m\equiv\pm2\pmod5\). The character separation in the compact-modulus theorem remains valid at every height: \(\operatorname{dist}(\xi_n,\mathbb Z+Z\mathbb Z)\ge c/|w|\). For \(u\le1/2\), the \(Y\) endpoint in (13)–(14) is a unit. The other endpoint is either bounded, has a fourth-order zero near the trivial spectral lift, or has a simple pole near one of its other lifts. Equations (31)–(32) retain these bounds under the regulator. Hence, after including the physical factor \(\omega^{-3}\),

$$
\boxed{
c\,k^3|w|^{-7}e^{-2\pi q_m\mathfrak h/5}
\le |c_{k,n}(\delta_k)|
\le C\,k^3|w|^{-2}e^{-2\pi q_m\mathfrak h/5}.
}
\tag{36}
$$

The bounded-height region obeys the same inequality after enlarging the constants. Since \(\mathfrak h=O(k)\), (36) supplies an exponential-in-\(k\), rather than quadratic-exponential, bound for the inverse of an individual fixed-size block once its entries have their physical polynomial bound. It is not a replacement for the full determinant product in (5).

No cusp-dependent phase margin is used in this argument. The endpoint factors are individually nonzero by (31)–(32), and the remaining relative error is uniformly small. The wall class has a different rational divisor, including regulator-lifted zero factors and an edge two-term cancellation; it is not covered by (12). Its growing-label estimate remains separate.
