# Canonical gravity branch and its exact chiral wall

Batch 58, baseline `4d1f018`. The actual positive-pressure maximum of the original gravitational comparison has a unique equal-electric core for every \(0<c<c_*\), where \(\beta(c)=(c,c,c,c/17)\). Its formal chemical potentials cross the boundary of the basic parallelogram holomorphic chamber at the exact scale

\[
\boxed{c_{\mathrm w}=\frac{68\pi\sqrt{17}}{1361}
=0.6471800494873129858\ldots.}
\tag{1}
\]

The chamber holds for \(0<c<c_{\mathrm w}\) and fails for \(c_{\mathrm w}<c<c_*\), in the specified conjugate additive lift. The wall core is exactly \((8,8,8,256,128/17)\). At its chemical point,

\[
\boxed{x_1=x_2=x_3=-p^{17},\qquad q_{\mathrm{nome}}=-p^{50}.}
\tag{2}
\]

This is a statement about the fixed gravitational variational problem and the holomorphic domain of one formal matrix-model presentation. It does not establish saddle incidence, evaluate the original index, exclude other additive lifts, or establish an entropy mismatch. The [entry](../ENTRY.md) was read in full. No old computation or independent review was run.

## Chemical differential on the original sheet

Use \(Q\) for the common electric charge, to distinguish it from the nome \(q_{\mathrm{nome}}\), and set

\[
u=\frac1{17},\qquad v=\frac{50}{17},\qquad
\delta=v-u=\frac{49}{17},\qquad H=3Q+\frac12,
\qquad s=\sqrt A,\quad D=A+H^2.
\tag{3}
\]

The [formal entropy-function construction](plateau-potential.md) assigns the original regular sheet the potentials

\[
T=\frac{2\pi i}{3/(Q+is)+1/(J_1-is)+1/(J_2-is)},
\qquad
\mu=\frac{T}{Q+is},\qquad
\omega_a=-\frac{T}{J_a-is}.
\tag{4}
\]

They obey \(3\mu-\omega_1-\omega_2=2\pi i\). Differentiating the stationary entropy function along the regular sheet gives
\(d(2\pi s)=\operatorname{Re}(\sum_i\mu_i\,dq_i+\sum_a\omega_a\,dj_a)\).
This is an algebraic differential identity for the specified entropy, not an index asymptotic.

At a canonical stationary core the real parts equal the prescribed physical weights, without a residual normal ambiguity. To see this, write the sheet equation as \(F=P-HA=0\) and let \(t=(1,1,1,-1,-1)/2\) be the original index-line direction. Direct differentiation gives

\[
\partial_t A=H,\qquad \partial_t P=A/2,
\qquad \partial_t F=-(A+H^2)=-D<0.
\tag{5}
\]

The difference between the real chemical differential and the canonical differential annihilates every sheet tangent, so it is proportional to \(dF\). Both differentials annihilate \(t\), because their electric weights sum to their spin weights. Equation (5) makes that proportionality constant zero. Hence

\[
\operatorname{Re}\mu=c,\qquad
\operatorname{Re}\omega_1=cu,\qquad
\operatorname{Re}\omega_2=cv.
\tag{6}
\]

The global positive-pressure [electric symmetrization](gravitational-electric-symmetrization-57.md) ensures that every positive global maximum has common electric charge \(Q>0\). Its angular domain is interior, so the stationary argument applies.

For equal electric charges, factorization of the sheet polynomial simplifies (4). Put

\[
K=HQ^2-(Q+1/2)A.
\tag{7}
\]

Then the complete chemical map is

\[
\boxed{
\begin{aligned}
\mu&=\frac{\pi K}{sD}
+i\pi\frac{5Q^2+Q+A}{D},\\
\omega_1&=\frac{\pi(HJ_2-A)}{2sD}
-i\pi\frac{J_2+H}{2D},\\
\omega_2&=\frac{\pi(HJ_1-A)}{2sD}
-i\pi\frac{J_1+H}{2D}.
\end{aligned}}
\tag{8}
\]

For example, \(\prod_i(q_i-\Lambda)+\tfrac12\prod_a(j_a+\Lambda)=(H-\Lambda)(A+\Lambda^2)\), differentiated at \(\Lambda=-is\), gives \(T=-\pi i(Q+is)^3/[s(s-iH)]\); expanding this expression proves (8).

## A single physical canonical curve

Equations (6) and (8) are equivalent to

\[
\boxed{
J_1=\frac{A+2vK}{H},\qquad
J_2=\frac{A+2uK}{H},\qquad
c=\frac{\pi K}{\sqrt A(A+H^2)}.
}
\tag{9}
\]

In particular \(K>0\), both spins are positive, and \(J_1>J_2\). The identity \(u+v=3\) makes \(J_1+J_2=6Q^2-2A\) automatic. Define

\[
h(Q)=\frac{2Q+1}{6Q+1},\qquad
A_{\max}(Q)=\frac{Q^2}{h(Q)}.
\tag{10}
\]

The remaining sheet equation is exactly

\[
\boxed{
f_Q(A):=
\delta^2[Q^2-h(Q)A]^2
-\{A^2-(6Q^2+6Q+1)A+9Q^4+2Q^3\}=0,
\quad 0<A<A_{\max}(Q).
}
\tag{11}
\]

Every \(Q>0\) has precisely one solution in this interval. Indeed,

\[
f_Q(0)=-\frac{200}{289}Q^4-2Q^3<0,
\qquad
f_Q(A_{\max})=\frac{Q^2(4Q+1)^3}{(2Q+1)^2}>0.
\tag{12}
\]

The derivative in \(A\) is affine. Its value at zero is
\((800Q^3+7336Q^2+3468Q+289)/[289(6Q+1)]>0\), while its value at \(A_{\max}\) is \(6Q^2+6Q+1-2A_{\max}>0\). Thus \(\partial_Af_Q>0\) throughout the physical interval.

Write \(f_Q(A)=aA^2+bA+d\), where

\[
\begin{aligned}
a&=-\frac{8(Q-8)(100Q+33)}{289(6Q+1)^2},\\
b&=\frac{800Q^3+7336Q^2+3468Q+289}{289(6Q+1)},\\
d&=-\frac{2Q^3(100Q+289)}{289}.
\end{aligned}
\tag{13}
\]

The physical root has the globally regular expression

\[
\boxed{
A(Q)=\frac{-2d}{b+\sqrt{b^2-4ad}},
\qquad
b^2-4ad=
\frac{(4Q+1)^3(4Q+17)(200Q+17)}{289(6Q+1)^2}>0.
}
\tag{14}
\]

In particular this expression is regular at \(Q=8\), where the quadratic coefficient vanishes. Equations (9), (11), and the positive physical interval also prove the converse: every \(Q>0\) produces a regular core stationary at the positive scale \(c(Q)\) in (9).

## Global selection of the positive-pressure branch

The scale \(c(Q)\) increases once and then decreases once. The only computational input for this global statement is the new [exact elimination and outward scalar certificate](gravitational-canonical-chiral-wall-certificate-58.py), with [saved output](gravitational-canonical-chiral-wall-certificate-58.json). Here is its complete reduction.

Let \(\mathscr F=289(6Q+1)^2f_Q(A)\), and use partial derivatives with \(A\) fixed. On the physical curve,

\[
\frac{c'}c=\frac{\mathscr N}{2AKD\,\partial_A\mathscr F},
\]
\[
\begin{split}
\mathscr N={}&2AD\,\mathscr F_AK_Q
-2AK\,\mathscr F_AD_Q\\
&-\mathscr F_Q(2ADK_A-KD-2AK).
\end{split}
\tag{15}
\]

Every denominator factor is positive. Exact polynomial elimination gives

\[
\operatorname{Res}_A(\mathscr F,4\mathscr N)
=16\,17^4Q^4(4Q+1)^8(6Q+1)^6 R(Q),
\tag{16}
\]

where

\[
\begin{split}
R(Q)={}&230400000000Q^8-2202624000000Q^7
-16419102720000Q^6\\
&-14818398720000Q^5-4272557120000Q^4
+1708133344000Q^3\\
&+1058378112000Q^2+168411744400Q+13590620641.
\end{split}
\tag{17}
\]

The certificate verifies (16) as an exact polynomial identity. Exact Sturm counts show that \(R\) has exactly two positive roots, one in each of

\[
(0.41144,0.41145),\qquad
(14.70814046,14.70814048).
\tag{18}
\]

Outward evaluation of the physical root (14) gives \(c'(2/5)>0\), \(c'(1/2)<0\), and \(c'<-0.01425\) on the entire second interval. Thus the second resultant root belongs to another algebraic sheet and cannot be a physical turning point. Continuity and (16) prove that the physical scale has exactly one critical point \(Q_{\mathrm m}\in(0.41144,0.41145)\), with

\[
c'(Q)>0\quad(0<Q<Q_{\mathrm m}),
\qquad c'(Q)<0\quad(Q>Q_{\mathrm m}).
\tag{19}
\]

This uses an exact root count and a whole-interval exclusion, rather than a sampled scan of the canonical curve.

Let \(C(Q)=3Q+uJ_1(Q)+vJ_2(Q)>0\) and
\(P(Q)=2\pi\sqrt{A(Q)}-c(Q)C(Q)\).
The chemical differential gives \(d(2\pi\sqrt A)/dQ=c(Q)C'(Q)\), so

\[
\boxed{P'(Q)=-c'(Q)C(Q).}
\tag{20}
\]

Expansion of the explicit algebraic root (14) gives

\[
\begin{aligned}
A(Q)&=2Q^3+O(Q^4),&
c(Q)&=\sqrt2\pi Q^{1/2}+O(Q^{3/2}),\\
P(Q)&=-\sqrt2\pi Q^{3/2}+O(Q^{5/2})
&& (Q\downarrow0),
\end{aligned}
\]
\[
\begin{aligned}
A(Q)&=3Q^2-\frac{51\sqrt2}{5}Q^{3/2}+O(Q),\\
c(Q)&=\frac{17\pi\sqrt6}{60}Q^{-1/2}+O(Q^{-1}),&
P(Q)&=\frac{2\pi}{\sqrt3}Q+O(Q^{1/2})
\quad(Q\to\infty).
\end{aligned}
\tag{21}
\]

Hence \(P\) is negative on the entire increasing-scale branch, and is strictly increasing from a negative value to positive infinity on the decreasing-scale branch. It has exactly one zero there. The established sharp [gravitational threshold](one-nome-gravitational-threshold-56.md) identifies the scale of this zero as \(c_*\).

For every \(0<c<c_*\), the earlier global scalar reduction guarantees an attained positive core maximum. Such a maximum must be stationary. Equations (19)–(21) leave precisely one positive-pressure stationary core at that scale: the large-\(Q\) solution of \(c(Q)=c\). Therefore this is the unique actual maximizing core, and its common charge decreases strictly as \(c\) increases. This also identifies any certified positive canonical stationary point at \(c=1\) with the full maximum; no uniqueness assumption from a numerical optimizer is needed.

## Additive chemical phase and the basic chamber

Use the conjugate additive lift

\[
\Delta=\frac{i\bar\mu}{2\pi},\qquad
\sigma=\frac{i\bar\omega_1}{2\pi},\qquad
\tau=\frac{i\bar\omega_2}{2\pi}.
\tag{22}
\]

The physical fugacities are \(x_i=e^{2\pi i\Delta}\), \(p=e^{2\pi i\sigma}\), and \(q_{\mathrm{nome}}=e^{2\pi i\tau}\). On the canonical curve, (8) becomes

\[
\boxed{
\begin{aligned}
\Delta&=\frac{5Q^2+Q+A}{2D}+\frac{ic}{2\pi},\\
\sigma&=-\frac{J_2+H}{4D}+\frac{icu}{2\pi},\\
\tau&=-\frac{J_1+H}{4D}+\frac{icv}{2\pi},
\qquad 3\Delta-\sigma-\tau=1.
\end{aligned}}
\tag{23}
\]

All imaginary parts are positive. The lift is precisely the equal-chiral specialization of the \(+1\) sector in [Choi–Jeong–Kim–Lee, equations (2.42)–(2.45)](https://arxiv.org/html/2111.10720). In that basic presentation, for \(\operatorname{Im}(\sigma/\tau)>0\), the four strict holomorphy conditions are

\[
\operatorname{Im}\frac{\Delta-\tau}{\sigma}<0,
\quad\operatorname{Im}\frac{1-\Delta}{\sigma}<0,
\quad\operatorname{Im}\frac{1+\sigma-\Delta}{\tau}<0,
\quad\operatorname{Im}\frac{\Delta}{\tau}<0.
\tag{24}
\]

This source condition concerns the potential on the basic parallelogram; its violation does not assert a singularity of the original unit-circle index as a function of fugacity.

Ratios in (4) cancel \(T\), giving the exact charge identities

\[
\operatorname{Im}\frac{\sigma}{\tau}
=\frac{s(J_1-J_2)}{J_1^2+A}>0,
\qquad
\operatorname{Im}\frac{\Delta}{\tau}
=-\frac{s(Q+J_2)}{Q^2+A}<0,
\]
\[
\boxed{
\operatorname{Im}\frac{\Delta-\tau}{\sigma}
=-\frac{s(Q+J_2)}{(Q^2+A)(J_2^2+A)}\,W,
\qquad W=A+Q(J_2-J_1)+J_1J_2.
}
\tag{25}
\]

The equal-chiral constraint also implies

\[
\operatorname{Im}\frac{1-\Delta}{\sigma}
=2\operatorname{Im}\frac{\Delta-\tau}{\sigma}
+\operatorname{Im}\frac{\tau}{\sigma},
\qquad
\operatorname{Im}\frac{1+\sigma-\Delta}{\tau}
=2\operatorname{Im}\frac{\Delta}{\tau}.
\tag{26}
\]

Since \(\operatorname{Im}(\tau/\sigma)<0\), all four conditions in (24) are therefore equivalent to the single strict inequality \(W>0\). At \(W=0\), the other three conditions remain strict: this is one genuine chamber wall, not an intersection of those walls.

## Exact wall on the maximizing branch

From (9), \(J_1-J_2=2\delta[Q^2-h(Q)A]\). Using the original sheet to eliminate \(J_1J_2\) gives

\[
W=2\{3Q+1+\delta Qh(Q)\}\,[A-A_{\mathrm w}(Q)],
\qquad
A_{\mathrm w}(Q)=
\frac{66Q^3(6Q+1)}{404Q^2+202Q+17}.
\tag{27}
\]

One has \(0<A_{\mathrm w}<A_{\max}\). On this wall candidate, exact substitution into the canonical equation gives

\[
\boxed{
f_Q(A_{\mathrm w})
=-\frac{4Q^3(Q-8)(4Q+1)^3(200Q+17)}
{(404Q^2+202Q+17)^2}.
}
\tag{28}
\]

Since \(f_Q\) is strictly increasing on the physical interval and \(f_Q(A(Q))=0\), equations (27)–(28) prove

\[
\boxed{\operatorname{sgn}W=\operatorname{sgn}(Q-8).}
\tag{29}
\]

At \(Q=8\), all quantities are exact:

\[
A=\frac{1024}{17},\quad
J_1=256,\quad J_2=\frac{128}{17},\quad K=1056,
\quad c=c_{\mathrm w}=\frac{68\pi\sqrt{17}}{1361}.
\tag{30}
\]

The pressure at this point is positive, so it lies on the unique global positive-pressure branch. Combining (19), (29), and (30) proves the promised complete chamber classification:

\[
\boxed{
\begin{array}{c|c|c}
0<c<c_{\mathrm w}&Q(c)>8&\text{all four basic conditions hold},\\
c=c_{\mathrm w}&Q(c)=8&\text{the first condition is an equality},\\
c_{\mathrm w}<c<c_*&Q(c)<8&\text{the first condition fails}.
\end{array}}
\tag{31}
\]

In particular the actual gravity maximum at \(c=1\) is outside this basic holomorphic chamber. The local derivative is nonzero: the new certificate gives \(c'(8)=-0.029016269079288\ldots<0\), so the branch crosses the wall rather than touching it tangentially.

## Exact fugacity at the wall

Equation (8) gives

\[
\mu=\frac\pi{1361}(68\sqrt{17}+800i),\qquad
\omega_1=\frac\pi{1361}(4\sqrt{17}-33i),\qquad
\omega_2=\frac\pi{1361}(200\sqrt{17}-289i).
\tag{32}
\]

Thus the conjugate additive parameters are

\[
\boxed{
\sigma=\frac{-33+4i\sqrt{17}}{2722},\qquad
\tau=\frac{-289+200i\sqrt{17}}{2722}=50\sigma+\frac12,
\qquad
\Delta=\frac{800+68i\sqrt{17}}{2722}=17\sigma+\frac12.
}
\tag{33}
\]

In particular \(\Delta=\tau-33\sigma\), making the first chamber equality explicit. The physical nome and chirals are

\[
\boxed{
p=\exp\left(-\frac{4\pi\sqrt{17}}{1361}
-\frac{33\pi i}{1361}\right),\qquad
q_{\mathrm{nome}}=-p^{50},\qquad x_i=-p^{17}.
}
\tag{34}
\]

They lie strictly in the original fugacity convergence chamber and obey \(x_1x_2x_3=pq_{\mathrm{nome}}\). The formal action in this additive lift is

\[
\boxed{
-\frac{\pi i\Delta^3}{\sigma\tau}
=\frac{16352\pi\sqrt{17}}{23137}
+\frac{8576\pi}{1361}i,
\qquad
\mathcal P_{\mathrm{grav}}(c_{\mathrm w})
=\frac{16352\pi\sqrt{17}}{23137}
=9.154574540844759\ldots.
}
\tag{35}
\]

The real part is the actual gravitational Legendre maximum by the branch selection already proved. The complex action is a formal chemical saddle value. The equality with any large-rank signed index pressure remains unproved, and the chamber boundary requires its own treatment before the basic parallelogram calculation could be used there.
