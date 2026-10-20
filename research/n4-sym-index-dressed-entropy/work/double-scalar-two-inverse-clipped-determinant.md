# Two-inverse clipped determinant

Date: 2026-10-20. The actual two-root, two-inverse normal form has an exact tensor first-divided-difference expansion. It retains both original-root and inverse-auxiliary Vandermonde zeros. Nevertheless, a common transverse angular cut produces a genuine logarithmic mass: the one-inverse uniform bounded-variation estimate cannot simply be iterated. The one-root, two-inverse block behaves differently: its repeated-root derivative terms cancel to a bounded node product. The conclusions concern fixed-real-Fourier local currents with a common radial guard, not the completed physical sector. The deduction awaits independent review.

The one-inverse transverse-cut result is [double-scalar-partial-inverse-cut.md](double-scalar-partial-inverse-cut.md). The present calculation exhibits the new interaction when two inverse variables are clipped.

## Full local kernel

Let \(x_1=x,x_2=y\) be real logarithmic coordinates of two original roots. After translating the inverse logarithm coordinates by their common scalar mean, their two inverse colours give nodes \(x_i+a,x_i-a\). Factoring the actual full \(Q\) interactions gives the local meromorphic form

$$
\boxed{
\Omega=
\frac{
(x-y)^2(q_1-q_2)^2
H(q_1,q_2;x,y)}
{
\prod_{\alpha=1}^{2}
\bigl((q_\alpha-x)^2-a^2\bigr)
\bigl((q_\alpha-y)^2-a^2\bigr)
}\,dq_1\,dq_2.
}
\tag{1}
$$

The factors \((x-y)^2\) and \((q_1-q_2)^2\) come respectively from the original-root and inverse–inverse \(Q\) interactions. Their holomorphic conversion factors, the logarithmic measures, every remaining interaction and the full coupled physical source remain in \(H\). No factorization of \(H\) across inverse variables is assumed.

This exact factorization requires a single logarithm chart and clearance from the other scalar pole images. In particular, inverse auxiliary-to-auxiliary pole images must be outside the local inverse cloud. These are the same phase-patch guards needed to treat the corresponding full \(Q\) factors as holomorphic units.

Let \(n\) be the common angular clipping function and define

$$
G(q_1,q_2;x,y)
=n(\operatorname{Re}q_1)n(\operatorname{Re}q_2)
H(q_1,q_2;x,y).
\tag{2}
$$

The clipped functional \(\mathcal T_a[H]\) is the sum of the two-variable residues of (1), with the weights in (2) and the inverse normalization \(1/2!\). The inherited source is symmetric in the two identical inverse labels; otherwise the same functional uses its symmetrization.

## Exact tensor identity

Set

$$
C^\pm_{\alpha i}=\frac{1}{q_\alpha-x_i\mp a}.
\tag{3}
$$

The square Cauchy determinant identity gives the exact sign

$$
\boxed{
\det C^+\det C^-
=
\frac{(x-y)^2(q_1-q_2)^2}
{\prod_{\alpha,i}\bigl((q_\alpha-x_i)^2-a^2\bigr)}.
}
\tag{4}
$$

For a function of one inverse variable, write

$$
D_{A,B}^{(q)}f=\frac{f(q=A)-f(q=B)}{A-B}.
\tag{5}
$$

Expanding the two determinants and performing the two residue sums gives, for the symmetric coupled source,

$$
\boxed{
\begin{aligned}
\mathcal T_a[H]
={}&
D_{x+a,x-a}^{(q_1)}
D_{y+a,y-a}^{(q_2)}G\\
&-
D_{x+a,y-a}^{(q_1)}
D_{y+a,x-a}^{(q_2)}G.
\end{aligned}
}
\tag{6}
$$

The omitted two permutation terms are equal to these two after exchanging the inverse labels; the factor \(1/2!\) cancels their multiplicity. Equation (6) retains \(H\) inside the tensor divided differences. Replacing it by a product of one-variable functions is not needed.

For \(H=1\), equation (6) becomes the ordinary determinant

$$
\mathcal T_a[1]=
\det\!\begin{pmatrix}
\dfrac{n(\operatorname{Re}(x+a))-n(\operatorname{Re}(x-a))}{2a}
&
\dfrac{n(\operatorname{Re}(x+a))-n(\operatorname{Re}(y-a))}{x-y+2a}\\[3mm]
\dfrac{n(\operatorname{Re}(y+a))-n(\operatorname{Re}(x-a))}{y-x+2a}
&
\dfrac{n(\operatorname{Re}(y+a))-n(\operatorname{Re}(y-a))}{2a}
\end{pmatrix}.
\tag{7}
$$

In contrast to the one-inverse identity, the cross term in (6) contains a product of two first divided differences supported across the same angular cut. Their boundary support does not supply two independent integration gains.

## Exact logarithmic example

Take a common angular half-line cut

$$
n(s)=1_{\{s>0\}},
\qquad a=i\varepsilon,\qquad \varepsilon>0,
\tag{8}
$$

and \(H=1\). Both colour layers remain inside a common radial strip; the clipping depends only on their real coordinate. The two diagonal entries of (7) vanish. The off-diagonal product gives

$$
\boxed{
\mathcal T_{i\varepsilon}[1](x,y)
=-\frac{(n(x)-n(y))^2}
{(x-y)^2+4\varepsilon^2}
=-\frac{1_{\{xy<0\}}}
{(x-y)^2+4\varepsilon^2}.
}
\tag{9}
$$

The sign is negative. Both Vandermonde factors in (1) have already been included.

For \(I=[-L,L]\),

$$
\begin{aligned}
\int_{I^2}\left|\mathcal T_{i\varepsilon}[1]\right|dx\,dy
&=
2\int_0^L\int_0^L
\frac{ds\,dt}{(s+t)^2+4\varepsilon^2}\\
&=2\log\frac{L}{\varepsilon}+O(1)
\qquad(\varepsilon\downarrow0).
\end{aligned}
\tag{10}
$$

Indeed, for \(0<r=s+t<L\), the length of the square slice is \(r\), and

$$
2\int_0^L\frac{r\,dr}{r^2+4\varepsilon^2}
=\log\frac{L^2+4\varepsilon^2}{4\varepsilon^2}.
\tag{11}
$$

The part with \(L<r<2L\) stays bounded. Because (9) has one sign, its signed integral is the negative of (10); there is no unrecorded cancellation of this logarithm within the displayed determinant.

For a real colour separation \(a>0\), the chamber

$$
x<-a<a<y
\tag{12}
$$

has the exact value

$$
\boxed{
\mathcal T_a[1](x,y)
=-\frac{1}{(x-y)^2-4a^2}.
}
\tag{13}
$$

Writing \(x=-a-s\), \(y=a+t\) gives denominator \((s+t)(s+t+4a)\). The same square-slice integration proves a logarithmic lower bound as \(a\downarrow0\). Thus the obstruction is not specific to an imaginary colour path.

A bounded interval cut, or \(n=1_R-1_{R+h}\), has the same local example at any isolated angular jump. Near that face, a jump of size \(J\) multiplies the leading coefficient by \(J^2\). No radial mismatch is involved.

## Coupled physical source

The logarithm is stable under a coupled holomorphic amplitude. For the imaginary separation in (8), if \(x>0>y\), only the two inverse nodes attached to the selected original root \(x\) contribute. Equation (6) gives exactly

$$
\boxed{
\mathcal T_{i\varepsilon}[H](x,y)
=
-\frac{H(x+i\varepsilon,x-i\varepsilon;x,y)}
{(x-y)^2+4\varepsilon^2}.
}
\tag{14}
$$

For \(y>0>x\), replace the selected root \(x\) in the two inverse arguments by \(y\). The source still contains both original roots and all other original slots; both inverse auxiliaries happen to be evaluated at the two colours of the selected original root.

Suppose \(H\) is holomorphic on a common local tube, has bounded first derivatives in these variables and bounded mixed inverse derivative, and has

$$
H_0=H(0,0;0,0)\ne0.
\tag{15}
$$

The opposite-side source differs from \(H_0\) by \(O(|x|+|y|+\varepsilon)\). Dividing that error by the denominator in (14) gives a uniformly integrable error. On the same positive side, where all four nodes are selected, the two holomorphic tensor divided differences in (6) are bounded by the mixed inverse derivative of \(H\); on the same negative side the functional vanishes. Consequently

$$
\int_{I^2}\mathcal T_{i\varepsilon}[H]\,dx\,dy
=-2H_0\log\frac{L}{\varepsilon}+O(1)
\tag{16}
$$

on a fixed sufficiently small square, with the harmless finite terms depending on the stated source bounds. In particular, a nonzero physical source value at the common cut gives the same logarithmic local term. Equation (16) is conditional on that value; it does not assert that a particular fully assembled sector has \(H_0\ne0\).

The original-root Fourier character remains \(e^{-i\ell(x+y+\cdots)}\). At fixed real \(\ell\), it does not change the local logarithmic mechanism. No auxiliary trace is introduced, and no direct real-trace reconstruction is inferred.

## One-root contrast

For one original root \(x\) and two inverse variables, the corresponding actual local form is

$$
\frac{(q_1-q_2)^2H(q_1,q_2;x)}
{\bigl((q_1-x)^2-a^2\bigr)
\bigl((q_2-x)^2-a^2\bigr)}
\,dq_1\,dq_2.
\tag{17}
$$

A repeated selection of one simple node vanishes by the inverse–inverse double zero. The two distinct selections \(x+a,x-a\) give, after \(1/2!\),

$$
\boxed{
\mathcal U_a[H](x)=
-n(\operatorname{Re}(x+a))
n(\operatorname{Re}(x-a))
H(x+a,x-a;x).
}
\tag{18}
$$

Indeed, the two scalar residues multiply to \(-1/(4a^2)\), while the inverse Vandermonde is \((2a)^2\). For a bounded source,

$$
\int_I|\mathcal U_a[H](x)|\,dx
\le L\|n\|_\infty^2\sup|H|.
\tag{19}
$$

No product of boundary delta functions remains. Thus repeated-root derivative expressions arising from a termwise expansion must cancel in this one-root block. The genuine logarithm in (9) is instead an interaction of two original roots straddling the same cut.

## Coupled bounded-variation upper bound

For the same normal colour separation \(a=i\varepsilon\), the logarithmic loss also has a direct upper bound for a general common angular \(BV\) function. Let \(\lambda_I=|I|\), \(N=\|n\|_\infty\), \(V=\operatorname{TV}(n)\), and assume the pointwise bounds

$$
M_0=\sup|H|,
\qquad
M_1=\max_{j=1,2}\sup|\partial_{q_j}H|,
\qquad
M_{11}=\sup|\partial_{q_1}\partial_{q_2}H|
\tag{20}
$$

on the common convex inverse tube, uniformly in the real roots. These are coupled source supremum bounds, not consequences of a root \(L^1\) estimate.

Write \(d=x-y\), \(n_x=n(x)\), \(n_y=n(y)\),

$$
H_x=H(x+a,x-a;x,y),
\qquad
H_y=H(y+a,y-a;x,y).
\tag{21}
$$

Expanding only the clipping weights in (6) gives the exact decomposition

$$
\boxed{
\begin{aligned}
\mathcal T_{i\varepsilon}[H]
={}&n_xn_y\left[
D_{x+a,x-a}^{(q_1)}D_{y+a,y-a}^{(q_2)}H
-
D_{x+a,y-a}^{(q_1)}D_{y+a,x-a}^{(q_2)}H
\right]\\
&-
\frac{(n_x-n_y)^2H_x
n_y(n_x-n_y)(H_x-H_y)}
{d^2+4\varepsilon^2}.
\end{aligned}
}
\tag{22}
$$

The first line is bounded by \(2N^2M_{11}\). Symmetry of the inverse source permits the common ordering in (21), and \(|H_x-H_y|\le2M_1|d|\). Finally,

$$
\int_{\mathbb R}|n(s+d)-n(s)|\,ds\le V|d|,
\qquad
|n_x-n_y|^2\le2N|n_x-n_y|.
\tag{23}
$$

For fixed \(d\), the allowed root-centre interval is a subset of the real line. Thus the first numerator in the second line of (22) has centre integral at most \(2NV M_0|d|\). The second has centre integral at most \(2NV M_1d^2\). Finally,

$$
\int_{-\lambda_I}^{\lambda_I}
\frac{|d|}{d^2+4\varepsilon^2}\,dd
=\log\!\left(1+\frac{\lambda_I^2}{4\varepsilon^2}\right),
\qquad
\int_{-\lambda_I}^{\lambda_I}
\frac{d^2}{d^2+4\varepsilon^2}\,dd
\le2\lambda_I.
$$

Adding the first line of (22), whose area is \(\lambda_I^2\), proves

$$
\boxed{
\|\mathcal T_{i\varepsilon}[H]\|_{L^1(I^2)}
\le
2NV M_0\log\!\left(1+\frac{\lambda_I^2}{4\varepsilon^2}\right)
4\lambda_I NV M_1
2\lambda_I^2N^2M_{11}.
}
\tag{24}
$$

This retains every angular face of \(n=1_R-1_{R+h}\), for which \(N\le1\) and \(V\le4\). It requires the common radial guard and the stated normal colour path. It proves that the new loss in this concrete block is logarithmic; it does not establish a corresponding uniform estimate over all complex colour paths or over a many-inverse current.

## Consequence and limit

The exact determinant reduces the two-inverse problem to tensor first divided differences, but this reduction does not make their transverse-cut estimates independent. The common-cut cross term is critical in two real root dimensions and has the explicit logarithmic mass (10). A proposed regulator-uniform bound obtained by iterating the one-inverse bounded-variation estimate is therefore false for this full local kernel and a bounded analytic source.

This is not a disproof of a larger logarithmic-loss bound, nor of a cancellation in the completed physical current. A logarithm can fit a broader entropy budget. Any further estimate must retain the coupled tensor terms, actual cut incidence, full source, radial guards and outgoing-square components rather than treating each inverse clipping as an independent one-inverse operation.
