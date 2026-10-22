# Physical gamma density under the Volterra flow

Date: 2026-10-22. This note computes the exact Lie derivative of the full physical gamma numerator and its ordinary canonical density under the pole flow in [Zabrodin, §6](https://arxiv.org/html/math/9910097#S6). A collision gives a nonzero local derivative for that untransformed density. The actual complementary target map removes one collision factor before the finite square trace, and therefore cancels the leading pole in this calculation. The remaining finite relative Lie derivative is explicit below, but its vanishing for the complete physical class is not established.

The ordinary one-normal residue used below is not the complete pair-quotient or Koszul source class. All statements about it retain that qualification. These new deductions await independent review.

## Exact numerator derivative

Fix \(p=e^{2\pi i\tau}\), \(a=e^{2\pi i\eta}\), and use the complete pair source

$$
W(x)=
\frac{\Gamma(a^2x;p,p)\Gamma(a^2/x;p,p)
\Gamma((p/a)x;p,p)^2\Gamma((p/a)/x;p,p)^2}
{\Gamma(x;p,p)\Gamma(1/x;p,p)}.
\tag{1}
$$

Put \(h(d)=\log W(e^{2\pi id})\) locally, and define

$$
\begin{aligned}
\phi(d)&=
\frac{\theta_1(d+2\eta)\theta_1(d-\eta)}
{\theta_1(d+\eta)\theta_1(d)},
&\kappa&=\frac{\theta_1(2\eta)}{\theta_1'(0)},\\
F(d)&=\partial_d\log\phi(d),
&R(d)&=\frac{\phi(d)}{\phi(-d)},\\
D(d)&=\partial_d\log R(d)=F(d)+F(-d).
\end{aligned}
\tag{2}
$$

Here \(F(-d)\) denotes evaluation at \(-d\); its argument has not been differentiated. Thus \(D\) is even. With \(E(d)=\theta_1'(d)/\theta_1(d)\),

$$
F(d)=E(d+2\eta)+E(d-\eta)-E(d+\eta)-E(d).
\tag{3}
$$

Consider the vector field

$$
V=\sum_i v_i\partial_{u_i},
\qquad
v_i=\kappa\prod_{j\ne i}\phi(u_i-u_j),
\qquad
\mathcal P(u)=\prod_{i<j}W(e^{2\pi i(u_i-u_j)}).
\tag{4}
$$

Away from its divisors, its exact numerator derivative and ambient divergence are

$$
\boxed{
V\log\mathcal P
=\sum_{i<j}(v_i-v_j)h'(u_i-u_j),
}
\tag{5}
$$

$$
\boxed{
\operatorname{div}V
=\sum_{i<j}
\left[v_iF(u_i-u_j)+v_jF(u_j-u_i)\right].
}
\tag{6}
$$

Consequently the coefficient of the Lie derivative of the untransformed canonical numerator \(\mathcal P\,du_1\wedge\cdots\wedge du_N\) is the sum of (5) and (6). Translation may be removed by a fixed linear coordinate transformation: the coefficients are translation invariant, so the translation derivative adds zero to the divergence.

No gamma factor has been replaced by a theta approximation. For an entirely explicit version of (5), write \(\Lambda(z)=z\partial_z\log\Gamma(z;p,p)\) and \(x=e^{2\pi id}\). Then

$$
\begin{aligned}
h'(d)=2\pi i\big[&\Lambda(a^2x)-\Lambda(a^2/x)
+2\Lambda(px/a)-2\Lambda(p/(ax))\\
&-\Lambda(x)+\Lambda(1/x)\big].
\end{aligned}
\tag{7}
$$

## Period compatibility

The gamma shift equation \(\Gamma(pz;p,p)=\theta(z;p)\Gamma(z;p,p)\), with theta inversion and quasiperiodicity, gives

$$
\frac{W(px)}{W(x)}
=-\frac{a^2}{x}
\frac{\theta(a^2x;p)}{\theta(a^2/x;p)}
\left[\frac{\theta(x/a;p)}{\theta(ax;p)}\right]^2
=R(d).
\tag{8}
$$

Thus \(h'(d+\tau)-h'(d)=D(d)\). Let

$$
Q_i=\prod_{j\ne i}R(u_i-u_j).
\tag{9}
$$

If the specified flow is tangent to \(Q_i=1\), then the change of (5) under the period shift \(u_i\mapsto u_i+\tau\) is

$$
\sum_{j\ne i}D(u_i-u_j)(v_i-v_j)
=V\log Q_i=0.
\tag{10}
$$

This is compatibility of the numerator derivative with the physical period descent. It is not an equation saying that (5) itself vanishes. Tangency is a separate input; (10) does not prove it.

A natural local theta density illustrates the same distinction. Set

$$
\mathcal T=\prod_{i<j}
\big[\phi(u_i-u_j)\phi(u_j-u_i)\big]^{-1/2}
\tag{11}
$$

on a chart with fixed square roots. Direct substitution into (6) gives

$$
\frac{\operatorname{div}(\mathcal T V)}{\mathcal T}
=\frac12\sum_{i<j}(v_i+v_j)D(u_i-u_j).
\tag{12}
$$

The tangency equation in (10) involves velocity differences, whereas (12) involves their sums. It therefore does not supply a cancellation of (12).

## Collision of the ordinary density

Use the degree-three fiber branch at rank three. Set

$$
d_1=u_1-u_2,
\qquad d_2=u_2-u_3,
\qquad d_3=u_3-u_1,
\qquad R(d_1)=R(d_2)=R(d_3)=\lambda.
\tag{13}
$$

The zero-sum lifts satisfy \(d_1+d_2+d_3=0\). Assume the ordinary collision fiber at \(\lambda=-1\) is

$$
(d_1,d_2,d_3)=(0,q,-q),
\qquad D(0)\ne0,
\tag{14}
$$

and that the flavor divisor is distinct. These assumptions imply that \(\phi(q)\) is finite and nonzero. Differentiating the zero-sum fiber identity gives

$$
\frac1{D(d_1)}+\frac1{D(d_2)}+\frac1{D(d_3)}=0,
\qquad D(q)=-2D(0)\ne0.
\tag{15}
$$

An explicit nondegeneracy test is

$$
D(0)=2\big[E(2\eta)-2E(\eta)\big]
=\frac{\wp''(\eta)}{\wp'(\eta)}.
\tag{16}
$$

The last equality follows from the Weierstrass zeta duplication formula; the linear theta-to-zeta term cancels. This note does not assert a new rank-uniform nonvanishing bound for (16).

Write \(s=d_1\). From (2),

$$
\phi(s)=-\frac{\kappa}{s}+O(1).
\tag{17}
$$

The collision velocities therefore have the expansions

$$
v_1=\frac{A}{s}+O(1),
\qquad
v_2=-\frac{A}{s}+O(1),
\qquad
\dot s=\frac{2A}{s}+O(1),
\qquad
A=-\kappa^2\phi(q)\ne0.
\tag{18}
$$

The physical vector factor has a double zero, while the other pair factors are regular and nonzero in this lift. Hence

$$
\mathcal P=P_0s^2(1+O(s)),\qquad P_0\ne0.
\tag{19}
$$

Equations (5) and (6) now give

$$
V\log\mathcal P=\frac{4A}{s^2}+O(s^{-1}),
\qquad
\operatorname{div}V=-\frac{2A}{s^2}+O(s^{-1}),
\tag{20}
$$

so the raw canonical density has nonzero relative Lie coefficient \(2A/s^2+O(s^{-1})\).

The same conclusion holds for an ordinary one-normal residue with a regular normal frame. Indeed, take

$$
B_1=\log R(s)-\log R(-s-d_2).
\tag{21}
$$

Then \(\partial_{d_2}B_1=D(d_3)\ne0\) at (14), and, up to the fixed orientation,

$$
\mu_{\rm ord}
=\operatorname{Res}_{B_1=0}
\frac{\mathcal P\,ds\wedge dd_2}{B_1}
=\pm\frac{\mathcal P}{D(d_3)}\,ds
=c s^2(1+O(s))\,ds,
\qquad c\ne0.
\tag{22}
$$

Its Lie derivative has the same nonzero leading relative coefficient as (20). Nevertheless,

$$
\iota_V\mu_{\rm ord}=2Ac\,s+O(s^2)
\tag{23}
$$

is holomorphic at the collision, and

$$
\mathcal L_V\mu_{\rm ord}=d(\iota_V\mu_{\rm ord}).
\tag{24}
$$

Thus this local variation is exact and its contraction has no pole at the vector collision. No corresponding statement at the chiral fiber or on the full compact proper boundary follows from (23).

As a second check on scalar conservation, the [established full gamma norm](finite-beta-continuous-branch-grouping.md) is \(\mathcal P|_C=K(\lambda+1)^2/\lambda\). Along any tangent flow,

$$
V\log\mathcal P
=\frac{\lambda-1}{\lambda(\lambda+1)}\dot\lambda,
\qquad
\dot\lambda
=\frac{\kappa R'(d_1)}{\lambda}
\phi(d_1)\big[\phi(d_3)-\phi(d_2)\big].
\tag{25}
$$

The nonzero pole in (18), together with \(R'(0)=-D(0)\ne0\), shows that this flow is nontrivial on the fiber parameter under (14). In particular, the complete gamma scalar is not a conserved scalar on this ordinary branch.

## Compensation by the physical quotient

The singular target division must be included before making an inference about the physical class. In the pair chart \(u_\pm=b\pm\chi\), \(x=\chi^2\), the exact local target and source have the form

$$
G=(h(b,x),\chi L(b,x)),
\qquad
\Omega_G=\chi^2 U(b,x)\,db\wedge d\chi.
\tag{26}
$$

The [complementary Koszul map and finite square trace](finite-beta-packet-full-class-transport.md) use

$$
\Omega_F=\chi U(b,x)\,db\wedge d\chi,
\qquad
F=(h,L),
\qquad
\overline\Omega=U(b,x)\,db\wedge dx.
\tag{27}
$$

The factor \(\chi^{-1}\) in the first step is exactly the factor excluded by the regular-frame qualification in (22). Therefore (20)--(22) cannot rule out conservation of the complete transported class.

There is a precise local cancellation. After a regular normal elimination, write the even density coefficient as \(u(x)\), and write the odd pole velocity as

$$
\dot\chi=\frac{\mathfrak a(x)}{\chi},
\qquad
\dot x=2\mathfrak a(x),
\qquad
\mathfrak a(0)=-\frac{\kappa^2\phi(q)}2\ne0.
\tag{28}
$$

For the raw one-form \(\chi^2u(x)d\chi\), the relative Lie coefficient is

$$
\frac{\mathfrak a(x)}{\chi^2}+2\mathfrak a'(x)+2\mathfrak a(x)\partial_x\log u(x).
\tag{29}
$$

Dividing the source by \(\chi\) subtracts exactly \(V\log\chi=\mathfrak a(x)/\chi^2\). The finite square trace has the same remaining coefficient:

$$
\boxed{
\frac{\mathcal L_{\overline V}(u(x)dx)}{u(x)dx}
=2\mathfrak a'(x)+2\mathfrak a(x)\partial_x\log u(x)
=\frac{2\partial_x[\mathfrak a(x)u(x)]}{u(x)}.
}
\tag{30}
$$

It is finite at \(x=0\). Its vanishing is the additional identity \(\partial_x[\mathfrak a(x)u(x)]=0\), which does not follow from the order of the gamma zero or from tangency alone. If further target components transform under the vector field, their determinant-line contribution must also be retained. Equations (29)--(30) isolate the finite term that remains after the leading collision compensation; they do not evaluate the full target contribution or prove nonconservation of the full physical quotient class.

The established output is the exact untruncated numerator derivative, its period compatibility conditional on tangency, the raw collision calculation, and the cancellation mechanism supplied by the actual singular target division. The companion [full-class transport calculation](finite-beta-volterra-full-class-transport.md) gives the exact relative Lie formula with its target trace and period homotopy retained. A conserved global physical density is not established.
