# A macroscopic neutral endpoint below gravity

Date: 2026-10-28. Twelfth analytic batch, baseline \(\texttt{0d46575}\). Status: a complete, substantially enlarged initial segment of the actual retained neutral-insertion band has an original four-charge coefficient-window ceiling of half the fixed gravitational entropy. Its upper degree is proportional to the fixed filter strength \(\Lambda N^2\), rather than the previous \(BN^2/100\). The exact higher neutral band remains. A separate joint-charge calculation explains why a simple isolated-mode Gaussian pole does not reach either target before leaving the positive full-support density region. No full-index entropy or residual-band rate is established. New derivations await independent review.

The unit entry and eleventh continuation were read in full. The [eleventh neutral-band theorem](../work/filter-partition-pressure.md) and the [global first-mode phase formula](../work/scalar-global-period.md) are inputs; their unchanged proofs are not reviewed. The Markdown style skill is used. No numerical scan, report edit, or commit is performed.

## Result

Let

\[
\alpha_B=(1,B,B,0),\qquad
B\in\left\{\frac{1035}{21296},\frac{544}{3375}\right\},
\qquad A_B=1+2B,
\]
\[
S_{1035/21296}=\frac{\pi\sqrt{2115}}{968},
\qquad
S_{544/3375}=\frac{8\pi\sqrt2}{75}.
\tag{1}
\]

Keep exactly the filter and neutral marker from the eleventh theorem:

\[
a_m=\Lambda\mathfrak q^m,\qquad
\mathfrak q=e^{-1/(20M)},\qquad
Q_N(U)=\sum_{m\ge1}\frac{a_m}{m}|p_m(U)|^2,
\]
\[
H_N(\zeta;X)
=\int_{SU(N)}e^{S_N(X,U)}
e^{-(1-\zeta)Q_N(U)}dU
=\sum_{k\ge0}\zeta^k H_{N,k}(X).
\tag{2}
\]

Here \(S_N=\sum_m f_m(p_mp_{-m}-1)/m\) is the entire physical source, with \(q=xuv/p\). In particular,

\[
H_{N,k}(X)=
\int_{SU(N)}e^{S_N(X,U)}
e^{-Q_N(U)}\frac{Q_N(U)^k}{k!}\,dU.
\tag{3}
\]

No insertion degree in this record is a physical charge.

The already fixed choices satisfy

\[
\frac{A_B}{10M}<\frac B{100},
\qquad
\Lambda\ge2C_M,
\qquad
C_M=\frac{10}{(1-e^{-3/(20M)})^2}.
\tag{4}
\]

Define the new endpoint

\[
\boxed{
\kappa_B^\star
=\frac{3\Lambda S_B^3}{2560A_B^2},
\qquad
K_N^\star=\lfloor\kappa_B^\star N^2\rfloor.}
\tag{5}
\]

The complete actual packet

\[
L_N^\star(X)=\sum_{k=0}^{K_N^\star}H_{N,k}(X)
\tag{6}
\]

has the original-window bound

\[
\boxed{
s_+(L^\star;\alpha_B)\le\frac{S_B}{2}<S_B.}
\tag{7}
\]

The same bound applies to the entire newly removed segment

\[
\sum_{\lfloor(B/100)N^2\rfloor<k\le K_N^\star}H_{N,k}(X).
\tag{8}
\]

The endpoint lies strictly inside the old retained band. More quantitatively,

\[
\boxed{
\kappa_B^\star>\frac{2500}{3}B
>\frac B{100},
\qquad
\kappa_B^\star<\frac{a_1}{4}
<-\Lambda\log(1-\mathfrak q)<\Theta.}
\tag{9}
\]

Thus the new statement controls a nonempty macroscopic part of the actual band, with all its original gauge configurations and signs. It is not another auxiliary high-rate packet.

Let

\[
\mathcal R_N^\star(X)
=\sum_{K_N^\star<k\le\lceil\Theta N^2\rceil}H_{N,k}(X),
\tag{10}
\]

where the previously chosen high cutoff has the arbitrarily negative coefficient-error bound. The original lower and upper local rates transfer above \(S_B/2\):

\[
\boxed{
\max\{s_\pm(c;\alpha_B),S_B/2\}
=\max\{s_\pm(\mathcal R^\star;\alpha_B),S_B/2\}.}
\tag{11}
\]

In particular, the original equality at either target is equivalent to the equality for this smaller exact band. Its signed rate remains unknown.

## Full marker disk on a variable physical torus

For a fixed \(\delta>0\), use the complete physical four-torus

\[
|x|=|u|=|v|=e^{-\delta},
\qquad
|p|=|q|=e^{-3\delta/2}.
\tag{12}
\]

The four independent phases remain unrestricted, and physical balance is imposed before evaluating \(f_m\). The exact numerator is

\[
f=\frac{x+u+v-xu-xv-uv-p-q+2xuv}{(1-p)(1-q)}.
\]

Consequently,

\[
|f_m(X)|\le C_\delta e^{-m\delta},
\qquad
C_\delta=\frac{10}{(1-e^{-3\delta/2})^2}.
\tag{13}
\]

Take \(\delta\ge1/(10M)\). Then \(e^{-\delta}<\mathfrak q\), \(C_\delta\le C_M\), and

\[
\beta_\delta:=\frac{C_\delta}{\Lambda}\le\frac12,
\qquad
|f_m(X)|\le\beta_\delta a_m.
\tag{14}
\]

The marker radius

\[
R_\delta=1-\beta_\delta
\tag{15}
\]

therefore obeys \(1/2\le R_\delta<1\). On its whole closed disk,

\[
\operatorname{Re}\{f_m-(1-\zeta)a_m\}
\le|f_m|-(1-|\zeta|)a_m\le0.
\]

Using normalized Haar measure and retaining the exact SU subtraction gives, for every rank,

\[
\boxed{
\sup_{\substack{X\ {\rm on}\ (12)\\|\zeta|\le R_\delta}}
|H_N(\zeta;X)|
\le C_{0,\delta},
\qquad
C_{0,\delta}
=\exp\left(\sum_{m\ge1}
\frac{C_\delta e^{-m\delta}}m\right).}
\tag{16}
\]

The constant is finite and independent of \(N\). This is a bound on the complete signed gauge integral over the complete marker disk, with no saddle or mode truncation.

## Original coefficient bound for a complete degree segment

Cauchy's formula on \(|\zeta|=R_\delta\) yields

\[
|H_{N,k}(X)|\le C_{0,\delta}R_\delta^{-k}.
\]

For any fixed \(\kappa\ge0\), the entire degree packet through
\(\lfloor\kappa N^2\rfloor\) consequently obeys

\[
\left|\sum_{0\le k\le\lfloor\kappa N^2\rfloor}
H_{N,k}(X)\right|
\le C_{0,\delta}(\lfloor\kappa N^2\rfloor+1)
e^{\kappa N^2\ell_\delta},
\qquad
\ell_\delta=-\log(1-\beta_\delta).
\tag{17}
\]

The same estimate holds for any complete subinterval of this range. The triangle inequality is applied to actual marker coefficients; no positivity of their physical-charge coefficients is assumed.

On (12), the original four-charge Cauchy factor for
\(a/N^2\in W_{N,\epsilon}(\alpha_B)\) has exponent at most

\[
N^2\left(A_B\delta+\frac92\delta\epsilon\right).
\tag{18}
\]

There are \(O_\epsilon(N^8)\) lattice points. Thus

\[
\boxed{
s_+\left(\sum_{k\le\kappa N^2}H_{N,k};\alpha_B\right)
\le A_B\delta+\kappa\ell_\delta.}
\tag{19}
\]

This keeps the specified order of limits: all integer ranks at a fixed charge window, followed by \(\epsilon\downarrow0\). Every absolute value is taken after the signed physical coefficient is formed.

## Analytic optimization and the explicit endpoint

For \(0<\delta\le1/3\), the elementary estimate
\(1-e^{-t}\ge t-t^2/2\), applied at \(t=3\delta/2\le1/2\), gives

\[
1-e^{-3\delta/2}\ge\frac98\delta,
\qquad
C_\delta\le\frac{640}{81\delta^2}.
\tag{20}
\]

Because \(\beta_\delta\le1/2\),

\[
\ell_\delta\le2\beta_\delta
\le\frac{1280}{81\Lambda\delta^2}.
\tag{21}
\]

Equations (19)–(21) supply the analytic envelope

\[
s_+\left(\sum_{k\le\kappa N^2}H_{N,k};\alpha_B\right)
\le A_B\delta+\frac{1280\kappa}{81\Lambda\delta^2}.
\tag{22}
\]

Whenever

\[
\delta_{\rm opt}
=\left(\frac{2560\kappa}{81A_B\Lambda}\right)^{1/3}
\in[1/(10M),1/3],
\]

this yields the explicit cubic-root bound

\[
\boxed{
s_+\left(\sum_{k\le\kappa N^2}H_{N,k};\alpha_B\right)
\le
\left(\frac{320A_B^2\kappa}{3\Lambda}\right)^{1/3}.}
\tag{23}
\]

No numerical minimization is used.

At the endpoint (5),

\[
\delta_{\rm opt}=\delta_B^\star:=\frac{S_B}{3A_B}.
\tag{24}
\]

The elementary bounds \(2B<S_B<1/2\) hold at both targets. They imply
\(\delta_B^\star<1/3\). They also give, using (4),

\[
\delta_B^\star
>\frac{B}{100A_B}
>\frac1{10M}.
\]

Thus this optimized torus is admissible for the same fixed filter. Its external Cauchy cost is \(S_B/3\), while its neutral-marker cost in (21) is at most \(S_B/6\). This proves (7) and (8).

For completeness, \(2B<S_B<1/2\) follows without numerical approximation from
\(\pi>3\), \(\sqrt2>7/5\), \(\sqrt{2115}>45\),
\(\pi<22/7\), \(\sqrt2<10/7\), and \(\sqrt{2115}<46\).

## Size and location of the new endpoint

Since \(1-e^{-3/(20M)}<3/(20M)\), the fixed-strength condition (4) implies

\[
\Lambda>\frac{8000}{9}M^2.
\tag{25}
\]

The other condition in (4) says \(M>10A_B/B\). Therefore

\[
\kappa_B^\star
>\frac{25}{24}\frac{M^2S_B^3}{A_B^2}
>\frac{625}{6}\frac{S_B^3}{B^2}
>\frac{2500}{3}B,
\tag{26}
\]

where the last step uses \(S_B>2B\). This proves the lower assertion in (9).

Also, \(\mathfrak q>1/2\), \(S_B<1/2\), and \(A_B>1\), so

\[
\frac{\kappa_B^\star}{a_1}
=\frac{3S_B^3}{2560A_B^2\mathfrak q}
<\frac3{10240}<\frac14.
\tag{27}
\]

Finally
\(-\Lambda\log(1-\mathfrak q)>\Lambda\mathfrak q=a_1\);
the old high cutoff exceeds this bound. Thus the new endpoint lies strictly below \(\Theta\). The entire segment (8) was genuinely inside the old retained band.

The sharper inequality (27) is also compatible with the actual positive-physical macroscopic-moment endpoint studied by the companion route: if its coefficient is \(a_1+c_1>a_1\), then
\(\kappa_B^\star<(a_1+c_1)/4\).
This observation identifies a common degree range; it does not replace the original four-phase estimate above by a single physical phase.

## The isolated Gaussian pole reaches a density boundary

This section records a limitation of the simplest proposed joint saddle. It is separate from the complete coefficient bound (7).

Suppose a single first-mode pole of the rank-independent Gaussian product were valid and dominant:

\[
\zeta_1(X)=1+\frac{1-f_1(X)}{a_1},
\qquad
\mathcal F_\kappa(X)=-\kappa\log\zeta_1(X).
\tag{28}
\]

Its leading joint charge equation is

\[
\alpha_B
=\frac{\kappa}{a_1+1-f_1(X)}D f_1(X).
\tag{29}
\]

This equation alone does not establish the asymptotic: the exact finite-rank function has no pole at \(\zeta_1\), and its complete cancelling return must still be estimated.

Consider a branch with \(a_1\to\infty\), \(\kappa/a_1\to w>0\), whose external saddle approaches the global first-mode phase maximum on \(|x|=1\). The existing exact phase parametrization, with \(y=\lambda^2\in(0,1/3)\), gives

\[
D_xf_1=\frac{(1+y)^3}{(1-3y)^3},
\qquad
D_uf_1=D_vf_1
=\frac{8y(1-y^2)}{(1-3y)^3},
\qquad D_pf_1=0.
\tag{30}
\]

The target equations then require

\[
B=\frac{8y(1-y)}{(1+y)^2},
\qquad
w=\frac{(1-3y)^3}{(1+y)^3}.
\tag{31}
\]

The first function in (31) is strictly increasing on \(0<y<1/3\). At \(y=1/44\), it equals \(344/2025\), larger than both target values. Hence

\[
y<\frac1{44},
\qquad
\boxed{
w>\left(\frac{41}{45}\right)^3>\frac34.}
\tag{32}
\]

A positive density with only the first moment occupied has the form

\[
\rho(\theta)=1+2\operatorname{Re}(z e^{-i\theta}),
\]

and requires \(|z|^2\le1/4\). The Gaussian radial saddle behind (28) has
\(|z|^2=\kappa/(a_1+1-f_1)=w+o(1)\).
Thus a target-matching branch of this stated type has crossed the density boundary by a fixed margin; it cannot be justified by a small-center or positive full-support Gaussian formula.

The same calculation applies to an isolated mode \(m\) after replacing
\(\kappa/a_1\) by \(m\kappa/a_m\) and the external point by \(X^m\).
It does not exclude simultaneous mode-pole collisions, a different external phase branch, or a completed gapped-density saddle. Those possibilities remain part of the actual retained band. No inference of a full-index rate is made from the pole equation.

## Exact remaining current

The original source is decomposed only by the existing neutral marker. The new error is the complete signed packet through \(K_N^\star\), bounded by (7), together with the already controlled high tail. The remaining current is exactly

\[
\boxed{
\mathcal R_N^\star(X)=
\int_{SU(N)}e^{S_N(X,U)}e^{-Q_N(U)}
\sum_{\lfloor\kappa_B^\star N^2\rfloor<k
\le\lceil\Theta N^2\rceil}
\frac{Q_N(U)^k}{k!}\,dU.}
\tag{33}
\]

Its unitary multiplier is nonnegative and at most one; its physical coefficients remain signed. Equation (11) follows from the two window triangle inequalities because the deleted error has rate at most \(S_B/2<S_B\). It is an equality-test equivalence above the discarded ceiling, not equality of arbitrary rates below that ceiling.

Every original mode, the SU subtraction, four independent external phases, and all integer ranks remain. No gauge or scalar contour has moved, so no contact is suppressed. The signed rate of (33), and the universal entropy equality, remain unresolved.
