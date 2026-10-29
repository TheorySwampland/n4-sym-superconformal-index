# Complete scalar-pole amplitude from the reflected source

Date: 2026-10-28. Thirteenth analytic batch, after commit `5ef911a`. Status: an evaluated complete signed scalar-pole family with an exponentially small complete outer current. The original four-charge scalar-packet rate remains unresolved. The full entry, twelfth continuation, and scalar-pole carrier were read. No numerical scan, independent review, source cutoff, shared-report edit, or commit was performed.

## Result

The entire retained scalar determinant-pole packet has zero signed quadratic pressure on the physical family

\[
\boxed{
x=r_N=e^{-\delta_N},\qquad
u=t e^{i\theta},\quad v=t e^{-i\theta},\quad
p=t,\quad q=r_Nt,
\qquad 0<t\le\frac14,\quad\theta\in\mathbb R,}
\tag{1}
\]

where \(\delta_N=1/\log(N+e)\). Every source mode, gauge configuration, repeated scalar pole, and the full SU factor remains. The statement holds through every integer rank and uniformly over the whole conjugate-flavor circle and the indicated transverse radii.

Write the established exact current identity as

\[
I_N=S_N^{\rm sc}+O_N,
\]

with the scalar packet and outer current defined in [singlet-boundary-asymptotic.md](singlet-boundary-asymptotic.md). The new complete outer estimate is

\[
\boxed{
|O_N(X)|\le 2e^{336}(2r_N)^{-N^2}}
\tag{2}
\]

for all sufficiently large ranks, uniformly on (1). No Gaussian charge penalty is used in this pointwise estimate.

The original index on the same family is positive and obeys

\[
\boxed{
1\le I_N(X)
\le\frac1{(r_N;r_N)_\infty(t;t)_\infty}.}
\tag{3}
\]

Consequently the whole signed scalar packet satisfies the relative comparison

\[
\boxed{
\frac{S_N^{\rm sc}(X)}{I_N(X)}
=1+O\!\left((2r_N)^{-N^2}\right),}
\tag{4}
\]

with a uniform constant, and is eventually nonzero. In particular,

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log|S_N^{\rm sc}(X)|=0,
\qquad
\limsup_{N\to\infty}\frac1{N^2}\log|O_N(X)|
\le-\log2.}
\tag{5}
\]

The mechanism is an exact resummation of the frozen derivative background and the reflected finite determinant into one complete gauge source. Its real part stays below the Haar threshold on the entire outer auxiliary circle. The source is combined before the estimate; separate absolute bounds on those factors would lose this conclusion.

The family (1) fixes the scalar phase and constrains the transverse phases. It is not a four-dimensional physical phase region, and (5) is not an estimate of the original four-charge coefficient norm. The remaining scalar-pole current away from this family retains its unknown signed rate.

## Retained current and reflected gauge source

Use the complete source

\[
f_m=x^m+g_m,
\qquad
g_m=(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\]
\[
A=p+q-pq,\qquad
L=(1-p)(1-q)f,
\qquad
E=\operatorname{PE}[-f].
\tag{6}
\]

The finite alphabet obeys \(f=Af+L\). The background is frozen at its physical endpoint:

\[
\mathscr H_N(U,X)=\operatorname{PE}[Af\,U\otimes U^{-1}].
\]

Only \(L\) carries the auxiliary marker \(\lambda\). With \(W=U\otimes U^{-1}\), the finite factor is

\[
R_N(\lambda;U,X)
=\operatorname{PE}[\lambda L\,W],
\]

understood as the exact finite determinant ratio in the scalar-pole carrier. Its complete outer current is

\[
O_N(X)=\frac{E}{2\pi i}
\oint_{|\lambda|=2}\frac{d\lambda}{\lambda-1}
\int_{U(N)}\mathscr H_N(U,X)R_N(\lambda;U,X)\,dU.
\tag{7}
\]

The earlier exact scalar-determinant inversion applies on this circle when \(|x|>3/4\). Combining its inverse scalar factor with every remaining factor gives the following complete source identity:

\[
\boxed{
\mathscr H_NR_N(\lambda)
=(-\lambda x)^{-N^2}
\exp\left[\sum_{m\ge1}\frac{F_m^{\rm out}(\lambda;X)}m
|\operatorname{Tr}U^m|^2\right],}
\tag{8}
\]
\[
\boxed{
F_m^{\rm out}
=(\lambda x)^{-m}+A_mf_m+\lambda^m(L_m-x^m)
=(\lambda x)^{-m}+(1-\lambda^m)A_mf_m+\lambda^mg_m,}
\tag{9}
\]

where \(A_m=p^m+q^m-p^mq^m\). The last equality uses
\(L_m-x^m=g_m-A_mf_m\).

Formula (8) is an identity on the actual outer mixed chamber, with the scalar determinant already inverted there. The sign and power \((-\lambda x)^{-N^2}\) are exact because the adjoint eigenvalue multiset is reciprocal and has determinant one. No physical source is replaced by its value at the scalar boundary in (8)–(9).

This supplies a useful complete comparison criterion. If the full reflected modes on an auxiliary circle \(|\lambda|=R\) satisfy

\[
[\operatorname{Re}F_m^{\rm out}]_+\le v_m<1,
\qquad\sum_mv_m<\infty,
\]

uniformly over that circle and the stated physical family, the finite-rank Schur inequality gives

\[
|O_N(X)|
\le\frac{R}{R-1}|E(X)|(R|x|)^{-N^2}
\prod_{m\ge1}(1-v_m)^{-1}.
\tag{10}
\]

The criterion is applied below to the entire circle, with every mode controlled. It is not an estimate of a selected residue or a selected gauge set.

## Physical conjugate-flavor source

For (1), write

\[
R=r^m,\qquad s=t^m,\qquad c_m=\cos(m\theta).
\]

The physical quotient is real and positive:

\[
K_m=1-h_m
=\frac{1-2s c_m+s^2}{(1-s)(1-Rs)}>0,
\qquad
f_m=1-(1-R)K_m.
\tag{11}
\]

Also

\[
A_m=s+Rs-Rs^2,
\qquad
A_m^0:=\lim_{r\uparrow1}A_m=2s-s^2.
\tag{12}
\]

For \(r\ge3/4\) and \(t\le1/4\), one has \(R\ge3s\). Using the largest possible numerator in \(K_m\) gives

\[
f_m\ge
\frac{R(1+s+2s^2)-s(3+s)}{(1-s)(1-Rs)}>0.
\tag{13}
\]

At \(R=3s\), its numerator is \(2s^2+6s^3>0\); the expression increases with \(R\). Equation (11) also gives \(f_m<1\). Thus every physical source mode is real and lies strictly between zero and one on this whole family.

The uniform complete estimates needed for the reflected comparison are

\[
K_m\le\left(\frac{1+s}{1-s}\right)^2<3,
\qquad |h_m|\le8s,
\qquad |g_m|\le8(1-R)s.
\tag{14}
\]

They hold for every \(m\), without restricting the flavor angle.

## Entire outer circle at the scalar boundary

For each fixed mode, the reflected source tends, as \(r\uparrow1\), to

\[
F_m^0(\lambda)=\lambda^{-m}+(1-\lambda^m)A_m^0.
\tag{15}
\]

This expression keeps the relative sign between the frozen background and the finite determinant. Let \(|\lambda|=2\), and put \(\alpha_m=2^{-m}\). Since \(A_m^0\ge0\),

\[
\sup_{|\lambda|=2}\operatorname{Re}F_m^0
=A_m^0+\left|\alpha_m-\frac{A_m^0}{\alpha_m}\right|.
\tag{16}
\]

The physical radius bound gives

\[
0\le A_m^0\le2\alpha_m^2-\alpha_m^4,
\qquad 0<\alpha_m\le1/2.
\]

If \(A_m^0\le\alpha_m^2\), the right side of (16) is at most \(\alpha_m\le1/2\). Otherwise it is at most

\[
\alpha_m+2\alpha_m^2-\alpha_m^3-\alpha_m^4
\le\frac{13}{16}.
\]

The last polynomial increases on \([0,1/2]\): its derivative is
\(1-3\alpha^2+4\alpha(1-\alpha^2)>0\).
Therefore the entire infinite family has the strict common bound

\[
\boxed{
\sup_{m\ge1,\,|\lambda|=2,\,0<t\le1/4}
\operatorname{Re}F_m^0(\lambda)\le\frac{13}{16}.}
\tag{17}
\]

This is not obtained by taking the separate moduli of \(A_m^0\) and \(-\lambda^mA_m^0\).

## Uniform strict-radius completion

The scalar-boundary calculation can be transferred to the actual strict source uniformly in all modes. Put \(\epsilon=1-r\). Equations (11)–(14) imply

\[
|A_mf_m-A_m^0|\le7m\epsilon s,
\qquad |g_m|\le8m\epsilon s.
\]

For \(r\ge3/4\), the inverse scalar term satisfies

\[
2^{-m}|r^{-m}-1|
\le\frac43m\epsilon(2/3)^m.
\]

Consequently the complete difference in (9) is bounded by

\[
|F_m^{\rm out}-F_m^0|
\le\epsilon m\left[
\frac43(2/3)^m+7(1/4)^m+15(1/2)^m\right].
\tag{18}
\]

Summing the positive expression on the right over every mode bounds its supremum by

\[
\frac{370}{9}\epsilon.
\]

For \(r\ge999/1000\), equations (17)–(18) therefore give

\[
\boxed{
\operatorname{Re}F_m^{\rm out}
\le\frac{13}{16}+\frac{37}{900}<\frac78,
\qquad m\ge1,\quad |\lambda|=2.}
\tag{19}
\]

The full source also has a uniform geometric envelope. Using
\(|A_m|\le2s\), \(|f_m|\le3\), and \(|g_m|\le8s\) in (9), one obtains

\[
\boxed{|F_m^{\rm out}|\le21(2/3)^m.}
\tag{20}
\]

In particular, if \(v_m=[\operatorname{Re}F_m^{\rm out}]_+\), then

\[
v_m\le7/8,\qquad
\sum_mv_m\le42,\qquad
\prod_m(1-v_m)^{-1}\le e^{336}.
\tag{21}
\]

These estimates hold on the whole auxiliary circle and for the complete physical source. They supply both the strict positivity margin and the infinite-mode summability required in (10).

The positive Schur inequality used there is finite-rank: for \(0\le v_m<1\),

\[
\int_{U(N)}\exp\left[\sum_m\frac{v_m}{m}
|\operatorname{Tr}U^m|^2\right]dU
\le\prod_m(1-v_m)^{-1}.
\]

It follows from the exact Frobenius expansion because each allowed-diagram cycle weight is at most its unrestricted weight one. Hence no large-rank limit or isolated saddle is needed for this step.

On (1), \(E=e^{-\sum_m f_m/m}\) is positive and at most one. Applying (10) with \(R=2\) and (21) proves (2). The repeated scalar poles were never separated: (7) is their complete complementary contour, and its exact subtraction defines the full packet.

## Nonzero original comparison and packet pressure

The original real-source integral is

\[
I_N=e^{-\sum_mf_m/m}
\int_{U(N)}\exp\left[\sum_m\frac{f_m}{m}
|\operatorname{Tr}U^m|^2\right]dU.
\]

Since \(f_m>0\), Jensen's inequality and the exact Haar moment
\(\int|\operatorname{Tr}U^m|^2dU=\min\{m,N\}\) give

\[
\boxed{
I_N\ge
\exp\left[\sum_m\frac{f_m}{m}
(\min\{m,N\}-1)\right]\ge1.}
\tag{22}
\]

The Haar moment also follows directly by counting the hook diagrams with nonzero character on an \(m\)-cycle. All mode sums are convergent at each strict radius.

For the upper bound, the same finite-rank Schur comparison applies to \(0<f_m<1\). From (11),

\[
K_m\ge\frac{1-s}{1-Rs}\ge1-s,
\qquad
1-f_m\ge(1-r^m)(1-t^m).
\]

Therefore

\[
I_N\le\prod_m(1-f_m)^{-1}
\le\frac1{(r;r)_\infty(t;t)_\infty},
\]

which proves (3). Writing \(r=e^{-\delta}\), the complete scalar partition estimate is

\[
\log(r;r)_\infty^{-1}
=\sum_{k\ge1}\frac1{k(e^{\delta k}-1)}
\le\frac{\pi^2}{6\delta}.
\tag{23}
\]

Thus \(\log I_N=O(\log N)\) for the slow regulator, uniformly over (1). Combining the exact relation \(S_N^{\rm sc}=I_N-O_N\) with (2) and the lower bound one proves (4). It also gives eventual nonvanishing and both limits in (5).

This evaluates the actual complete scalar-pole family through all ranks. Its error is the entire original outer current, with every auxiliary angle and every gauge configuration retained. No fieldwise or sourcewise residue estimate is substituted for that completed error.

## Scope of the evaluated family

The family (1) lies on a real-source slice: \(x,p,q\) are positive and the two remaining flavor variables are conjugate. Its first mode is below the Haar threshold, as are all higher modes. The new conclusion is the full signed scalar-packet pressure and exponentially accurate comparison, obtained from the complete reflected-source cancellation on the outer auxiliary circle.

No complex-band extension or positive-width scalar phase arc is asserted. A small perturbation of the reflected-source bounds alone would control its outer current, but would not by itself provide a nonzero original amplitude or an original four-charge coefficient estimate. Those additional steps are not assumed.

The original coefficient theorem still requires the coherent scalar-pole current over the full physical phase torus. The target's original four-charge Gaussian norm has not been bounded more sharply, and the universal entropy proposition remains unresolved. The next missing estimate is the signed scalar-packet amplitude outside the evaluated real-source family, not its repeated-pole prescription or its outer complement on (1).
