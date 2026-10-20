# Fork weighted positive current

Date: 2026-10-20. This note computes the positive relative current after two inverse auxiliaries form a fork at one original root. It treats one and two positive auxiliaries, an arbitrary coupled source, nonconstant angular winding, and then one additional original root. The three outgoing residues cancel the regular positive contour only after every angular cut face is included. Restoring the second original root leaves explicit forward residues with singular cross-core factors. Thus this reassembly is an exact relation for the actual rational kernel; it does not turn the physical core into a holomorphic source or prove its norm estimate. The deduction awaits independent review.

## Physical block

Use

$$
Q(Z)=
\frac{(1-Z)(1-Z^{-1})(1-tuZ)(1-tu/Z)}
{(1-tZ)(1-uZ)(1-t/Z)(1-u/Z)},
\qquad
R_s=\operatorname*{Res}_{Z=s}Q(Z)\frac{dZ}{Z}.
\tag{1}
$$

An inverse residue has coefficient \(-R_s\). Capture the inverse pair at \(q_1=v/t,\ q_2=v/u\). The inverse \(1/2!\) normalization gives

$$
P_f=R_tR_uQ(t/u)
=-\frac{(t-1)^2(u-1)^2(tu^2-1)(t^2u-1)}
{(t-u^2)(t^2-u)(tu-1)^2}.
\tag{2}
$$

The full interaction of one positive auxiliary with this fork is

$$
\begin{aligned}
S(Z)&=Q(Z)Q(tZ)Q(uZ)\\
&=
\frac{(tu-Z)(tZ-1)(uZ-1)(tu^2Z-1)(t^2uZ-1)}
{(tZ-u)(t^2Z-1)(t-uZ)(u^2Z-1)(tuZ-1)}.
\end{aligned}
\tag{3}
$$

The positive outgoing pool has the three distinct generic nodes

$$
p_{20}=v/t^2,\qquad p_{11}=v/(tu),\qquad p_{02}=v/u^2.
\tag{4}
$$

Write \(p_j=v\zeta_j\) and

$$
r_j=\operatorname*{Res}_{Z=\zeta_j}S(Z)\frac{dZ}{Z}.
\tag{5}
$$

Explicitly,

$$
\begin{aligned}
r_{20}&=
\frac{(t-1)(t-u^2)(t^2-u)(u-1)(t^3u-1)}
{(t-u)^2(t+u)(t^3-u)(tu-1)},\\
r_{11}&=
\frac{(t-1)(u-1)(tu-1)(tu+1)}
{(t+1)(t-u)^2(u+1)},\\
r_{02}&=
-\frac{(t-1)(t-u^2)(t^2-u)(u-1)(tu^3-1)}
{(t-u)^2(t+u)(t-u^3)(tu-1)}.
\end{aligned}
\tag{6}
$$

The apparent root-forward poles at \(tv\) and \(uv\) cancel in (3). The mixed outgoing node \(p_{11}\) survives: its two scalar poles meet only one wheel zero. No outgoing node may be removed before the three-node current is assembled.

For the isolated root, the complete positive \(m\)-form, including its coupled source, is

$$
\Omega_m^{(v)}
=P_f
\left(\prod_{\alpha=1}^m S(x_\alpha/v)\right)
\left(\prod_{\alpha<\beta}Q(x_\alpha/x_\beta)\right)
F_m(v;v/t,v/u;x_1,\ldots,x_m)
\prod_{\alpha=1}^m\frac{dx_\alpha}{2\pi i x_\alpha}.
\tag{7}
$$

The source may couple all displayed slots and original-root parameters. It is symmetric in the positive labels and is not replaced by its value at a common root or by a product of one-variable sources.

## Actual phase component

Work first at generic finite regulators, with \(t,u\) near the cubic phase \(p=e^{2\pi i/3}\) and the original roots in the original phase component. The positive component \(D_+\) contains the nodes in (4), which are near \(pv\). The two extra poles of (3), at \(x/v=t/u,u/t\), are in the original component. They are therefore outside this positive component.

For two positive variables in this component, the divisors

$$
x_1=t x_2,\quad x_1=u x_2,\quad
x_1=x_2/t,\quad x_1=x_2/u
\tag{8}
$$

lie in the other phase components. This geometric separation, rather than an assertion that the physical pair kernel is holomorphic everywhere, permits the two positive contour contractions below. The full \(Q(x_1/x_2)\) remains in every bulk, residue and face term.

The formulas apply to a component with a common radial boundary and with no listed node on that boundary. Angular clipping inside this component is arbitrary and is handled explicitly. If a larger deformation includes one of (8), its residue current must be included. For example, at \(x_1=s x_2\), the logarithmic residue of the two-positive density is

$$
P_f R_s
S(x_2/v)S(sx_2/v)
F_2(v;v/t,v/u;sx_2,x_2)
\frac{dx_2}{2\pi i x_2},
\tag{9}
$$

and the inverse image has \(-R_s\) with \(sx_2\) replaced by \(x_2/s\). With a second original root \(w\), equation (9) also contains \(B(v/w)Q(x_2/w)Q(sx_2/w)\), where \(B\) is defined below. Further source poles likewise contribute their own residues. None is absorbed into an allegedly holomorphic physical remainder.

## Angular winding and face identity

Choose a logarithmic lift \(x=e^{2\pi i z}\), \(z=a+ib\), of the positive component. For definiteness take its lift to be a rectangle

$$
D=(A_-,A_+)\times(B_-,B_+),
\tag{10}
$$

with positively oriented boundary \(\Gamma\). Let \(n(a)\) be a piecewise constant angular winding. All four outer faces of \(\Gamma\) retain their weights. Define the weighted contour operator \(G_n\), outgoing residue operator \(O_n\), and interior angular-face operator \(V_n\) by

$$
\begin{aligned}
G_n\omega&=\int_{\partial D} n(a)\,\omega,\\
O_n\omega&=\sum_{j\in\{20,11,02\}}
n(a_j)\operatorname{Res}^{\log}_{x=p_j}\omega,\\
V_n\omega&=
\sum_{c\in\operatorname{Jump}(n)}
\Delta n(c)\int_{B_-}^{B_+}\omega(c+ib).
\end{aligned}
\tag{11}
$$

The last line integrates upward along each vertical cut. Here \(\operatorname{Res}^{\log}\) means the residue returned by a positively oriented period with measure \(dx/(2\pi i x)\). A common side prescription is used when a node approaches a cut. A general BV winding replaces the last sum by its Stieltjes integral against \(dn(c)\).

Splitting \(D\) into strips of constant winding gives the exact weighted residue identity

$$
\boxed{G_n\omega-O_n\omega-V_n\omega=0}
\tag{12}
$$

when the only poles in \(D\) are (4). Equivalently, the interior-cut contribution in Stokes' formula is

$$
\int_D dn\wedge\omega=V_n\omega.
\tag{13}
$$

Thus the bare weighted difference \(G_n-O_n\) is generally nonzero. Its defect is precisely the current on the angular cuts. No differentiation of the source or of the original Fourier phase is used in (12).

Let \(\theta_v,\theta_t,\theta_u\) be compatible lifted arguments divided by \(2\pi\), so that they use the coordinate \(a\) in (10). The three outgoing weights are distinct:

$$
\begin{aligned}
n_{20}&=n(\theta_v-2\theta_t),\\
n_{11}&=n(\theta_v-\theta_t-\theta_u),\\
n_{02}&=n(\theta_v-2\theta_u).
\end{aligned}
\tag{14}
$$

Every angular jump \(c\) therefore has the three outgoing crossing faces

$$
\theta_v=c+2\theta_t,\qquad
\theta_v=c+\theta_t+\theta_u,\qquad
\theta_v=c+2\theta_u.
\tag{15}
$$

The corresponding weights must not be replaced by one common number. When a pole crosses an interior cut, its contribution to \(O_n\) jumps by \(\Delta n(c)\) times its complete residue. The cut integral in \(V_n\) has the opposite jump. This is the explicit cancellation at each of the three faces, including the mixed-node face.

## Isolated-root cancellation

For one positive auxiliary, (12) applied to (7) gives

$$
\begin{aligned}
G_n\Omega_1^{(v)}
&=
P_f\sum_j n_jr_j
F_1(v;v/t,v/u;p_j)
+V_n\Omega_1^{(v)},\\
(G_n-O_n-V_n)\Omega_1^{(v)}&=0.
\end{aligned}
\tag{16}
$$

There is no surviving root-forward residue.

For two positives, the common source and the pair interaction are symmetric. The exact normalized relative-current expansion is

$$
\boxed{
\left[
\frac12G_nG_n-G_nO_n+\frac12O_nO_n
-G_nV_n+O_nV_n+\frac12V_nV_n
\right]\Omega_2^{(v)}=0.
}
\tag{17}
$$

Operators in different slots are understood, and the symmetry has combined the two orders of each mixed term. The terms involving one \(V_n\) retain every angular side face; \(V_nV_n/2\) retains their intersections. Equivalently, the uncompleted expression satisfies

$$
\left[\frac12G_nG_n-G_nO_n+\frac12O_nO_n\right]
\Omega_2^{(v)}
=\frac12V_nV_n\Omega_2^{(v)}.
\tag{18}
$$

The outgoing pair term in (17) is explicitly

$$
\frac12O_nO_n\Omega_2^{(v)}
=P_f\sum_{i<j}
n_i n_jr_i r_jQ(\zeta_i/\zeta_j)
F_2(v;v/t,v/u;p_i,p_j).
\tag{19}
$$

Repeated nodes vanish by the double zero of \(Q(x_1/x_2)\). All three unordered pairs occur. The one-outgoing/one-face term keeps

$$
P_f\sum_j n_jr_j
\sum_c\Delta n(c)
\int_{V_c}
S(x/v)Q(p_j/x)
F_2(v;v/t,v/u;p_j,x)\frac{dx}{2\pi i x},
\tag{20}
$$

and the two-face term keeps the full \(S(x_1/v)S(x_2/v)Q(x_1/x_2)F_2\). Equations (17)–(20) therefore hold for a nonconstant coupled source. They are not identities obtained by factoring or freezing it.

These formulas are first stated at distinct nodes and away from cuts. At colour collision or a cut collision, one retains the complete prescribed current before taking a limit. The separate singular residues in (6), multiplied by discontinuous weights, do not have an independent analytic continuation that could replace this procedure.

## Second original root

Restore an actual original root \(w\), write \(U=v/w\), and retain its complete interaction with the inverse fork:

$$
\begin{aligned}
B(U)&=Q(U)Q(U/t)Q(U/u)\\
&=
\frac{(t-U)(u-U)(tu^2-U)(t^2u-U)(Utu-1)}
{(t^2-U)(u^2-U)(tu-U)(Ut-u)(t-Uu)}.
\end{aligned}
\tag{21}
$$

The physical \(m\)-form is now

$$
\begin{aligned}
\Omega_m^{(v,w)}
={}&P_fB(U)
\prod_{\alpha=1}^m
\left[S(x_\alpha/v)Q(x_\alpha/w)\right]
\prod_{\alpha<\beta}Q(x_\alpha/x_\beta)\\
&\quad{}\times
F_m(v,w;v/t,v/u;x_1,\ldots,x_m)
\prod_{\alpha=1}^m\frac{dx_\alpha}{2\pi i x_\alpha}.
\end{aligned}
\tag{22}
$$

In particular, the factor \(Q(x/w)\) is not part of a holomorphic positive-interior source. It has the forward poles

$$
x=tw,\qquad x=uw.
\tag{23}
$$

The outgoing coefficient at \(p_j\) is now \(r_jQ(U\zeta_j)\). This factor and the source at that node remain in every outgoing and mixed-face term.

Let \(P_n\) denote the sum of the residues at (23), with weights

$$
\eta_t=n(\theta_w+\theta_t),\qquad
\eta_u=n(\theta_w+\theta_u).
\tag{24}
$$

The exact one-variable identity becomes

$$
\boxed{G_n-O_n-V_n=P_n.}
\tag{25}
$$

For one positive auxiliary, the resulting physical current is

$$
\boxed{
(G_n-O_n-V_n)\Omega_1^{(v,w)}
=P_f B(U)\sum_{s=t,u}
\eta_s R_s S(s/U)
F_1(v,w;v/t,v/u;sw).
}
\tag{26}
$$

For two positives, the complete left side of (17), with \(\Omega_2^{(v,w)}\), equals

$$
\begin{aligned}
\frac12P_nP_n\Omega_2^{(v,w)}
&=
P_fR_tR_uQ(t/u)\,
B(U)\eta_t\eta_u S(t/U)S(u/U)\\
&\qquad{}\times
F_2(v,w;v/t,v/u;tw,uw)\\
&=
\boxed{
P_f^2 B(U)\eta_t\eta_u S(t/U)S(u/U)
F_2(v,w;v/t,v/u;tw,uw).
}
\end{aligned}
\tag{27}
$$

The positive \(1/2!\) combines the two orders of the distinct pair. Repeated forward nodes vanish. For different positive windings \(n_1,n_2\), replace \(\eta_t\eta_u\) by \((\eta_{1,t}\eta_{2,u}+\eta_{1,u}\eta_{2,t})/2\), and retain the corresponding ordered face expansion.

## Residual cross-core divisor

The exact factors in (26) and (27) can be simplified without discarding any interaction. Define

$$
H_t(U)=B(U)S(t/U),\qquad
H_{tu}(U)=B(U)S(t/U)S(u/U).
\tag{28}
$$

Direct rational cancellation gives

$$
\boxed{
H_t(U)=
-\frac{(t-U)(t^2u^2-U)(t^3u-U)(Uu-1)(Utu-1)}
{(t^3-U)(u^2-U)(Ut-u)(t-Uu)(t^2-Uu)}.
}
\tag{29}
$$

The \(u\)-residue uses the expression obtained by interchanging \(t,u\). For the forward pair,

$$
\boxed{
H_{tu}(U)=
-\frac{
(tu-U)(tu^3-U)(t^2u^2-U)^2(t^3u-U)
(Ut-1)(Uu-1)(Utu-1)}
{
(t^3-U)(u^3-U)(tu^2-U)(t^2u-U)
(Ut-u)(Ut-u^2)(t-Uu)(t^2-Uu)
}.
}
\tag{30}
$$

These expressions exhibit the remaining physical singularities. The one-positive \(t\)-residue has poles at

$$
U=t^3,\quad u^2,\quad u/t,\quad t/u,\quad t^2/u.
\tag{31}
$$

In the original phase component, the cubic return \(U=t^3\) and the colour-ratio divisors \(U=t/u,u/t\) remain. The \(u\)-residue has the exchanged list.

For two positives, the original-component divisors include

$$
\boxed{
U=t^3,\quad u^3,\quad tu^2,\quad t^2u,\quad t/u,\quad u/t.
}
\tag{32}
$$

There are also the off-component divisors \(U=t^2/u,u^2/t\). All poles in (31)–(32) are generically uncanceled by the displayed numerators. At equal colours \(t=u=p\), with a nonzero finite regulator and generic \(p\), the coefficient \(P_f^2H_{tu}\) has a double pole at \(U=1\) and a fourth-order pole at \(U=p^3\). The full source does not generically remove them.

The inverse pair was assigned specifically to the anchor \(v\). Other inverse-anchor assignments can participate in cancellations of the core poles. Equations (26)–(32) make no claim about that further sum. Positive-contour reassembly by itself leaves these singular factors, so it cannot justify a Cauchy estimate that treats the remaining physical core as holomorphic.

## Original trace and scope

If \(v=e^{2\pi i a}\) and \(w=e^{2\pi i b}\) are the marked original roots on their real integration paths, the original Fourier factor is

$$
e^{-i\ell(a+b)}
\tag{33}
$$

times the factors from other original roots, if present. For the isolated block it is \(e^{-i\ell a}\). Neither inverse nor positive captured slots are added to this trace. The source in every bulk, outgoing, forward and face term keeps its complete original argument list, with the relevant auxiliary values inserted.

The identities can therefore be multiplied by this same real Fourier factor and integrated over the original-root variables, with the original endpoint prescriptions. They are identities at fixed Fourier parameter. They do not impose a new trace on the captured slots and do not replace the real-trace calculation by evaluating a complex saddle.

The established result is the exact weighted relative-current cancellation for the isolated fork and the explicit residual forward current after one original root is restored. All three outgoing crossing faces, the angular outer faces, and the two-positive face intersections are retained. The surviving cross-core divisors in (32), their full inverse-anchor completion, and the eventual real-current norm remain separate tasks.
