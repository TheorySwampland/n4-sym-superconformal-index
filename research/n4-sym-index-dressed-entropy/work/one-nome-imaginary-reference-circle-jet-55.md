# Complete circle jet at the imaginary reference

Date: 2026-10-27. Batch 55. This note gives the retained circle function and uniform angular jet for \(A=I-H(it)+6uu^*\), keeping every output harmonic. It matches [the physical-data helper](one_nome_reference_physical_data_55.py). It is an analytic interface, not a numerical support certificate. The [reference-data note](one-nome-imaginary-reference-data-55.md), [full gap certificate](one-nome-uniform-middle-rank-one-gap-55.md), and [conditioned coarea interface](one-nome-conditioned-center-support-interface-55.md) supply the surrounding statements.

## Normalization

For \(d=it\), \(t\in[t_-,t_+]\subset[0,1)\), define

\[
 M_d(w)=\frac{w+d}{1+dw},\quad
 C_{m\ell}=[w^\ell]M_d(w)^m,\quad v_{m\ell}=\sqrt\ell\,C_{m\ell},
 \qquad
 F^\#(w)=\overline{F(\bar w)},\quad \mathscr RF=(F+F^\#)/2.
 \tag{1}
\]

The helper's nonvector_coefficient array stores \(v_{m\ell}\), including \(\sqrt\ell\). Its sources obey \(f_m=-p^m/(1-p^m)+g_m\). With \(h_x(w)=\sum_{k\ge1}\bar x_kw^k/\sqrt k\), the complete linear function is

\[
 h_\tau=\mathscr RL,\qquad
 L(w)=-\log(1+dw)
 +\sum_{m\ge1}\frac{f_md^m}{m}\bigl(M_d(w)^m-d^m\bigr).
 \tag{2}
\]

The logarithm is the analytic branch vanishing at \(w=0\), fixed by \(|dw|<1\). For \(a=p^n\), put

\[
 \delta_a=\frac{d(1-a)}{1-ad^2},\quad
 \epsilon_a=\frac{a(1-d^2)^2}{(1-ad^2)^2},\quad
 T_a(w)=-\delta_a+\frac{\epsilon_aw}{1+\delta_aw}
       =M_{-d}\bigl(aM_d(w)\bigr).
 \tag{3}
\]

The complete column is

\[
 \boxed{\displaystyle
 H_\ell(w)=\mathscr R\left\{
 -\sum_{n\ge1}\frac{T_{p^n}(w)^\ell-T_{p^n}(0)^\ell}{\sqrt\ell}
 +\sum_{m\ge1}\frac{g_mv_{m\ell}}m\bigl(M_d(w)^m-d^m\bigr)
 \right\}
 =\sum_{k\ge1}\frac{H_{k\ell}}{\sqrt k}w^k.
 }
 \tag{4}
\]

Indeed, the Dirichlet composition matrix of \(T_a\) has entry \(\sqrt{k/\ell}[w^k]T_a(w)^\ell\). Expanding this power gives the helper's symmetric matrix \(V\operatorname{diag}(\epsilon_a^j/j)V^{\mathsf T}\), with \(V_{kj}=\sqrt k\binom{k-1}{j-1}(-\delta_a)^{k-j}\). This confirms the vector minus sign and divisor \(\sqrt\ell\).

For a fixed finite trial \(y\), supported through mode \(J\), and auxiliary vertex \(\zeta\), the exact residual is

\[
 \boxed{\displaystyle
 \mathcal F_y=h_{b-Ay}
 =h_\tau+\sum_{\ell=1}^J\bar y_\ell
       \left(H_\ell-\frac{w^\ell}{\sqrt\ell}\right)
 +\left(\sqrt6\,\bar\zeta-6\sum_{\ell=1}^J u_\ell\bar y_\ell\right)h_u,
 \qquad g_y=2\operatorname{Re}\mathcal F_y.
 }
 \tag{5}
\]

Here \(u\) is the exact real rational direction. Apply \(\mathscr R\) to each physical column before contracting with \(\bar y_\ell\). Equivalently, contract the same weights \(\bar y_\ell\) separately against the original and coefficient-conjugate columns, then average. Conjugating the already contracted function also conjugates the trial and is incorrect for complex \(y\).

## Factored evaluation

Retain sources \(m\le L\) and vector factors \(n\le K\). For \(z=c+v\), use

\[
 R_1(z,c)=1,\qquad R_{\ell+1}(z,c)=zR_\ell(z,c)+c^\ell,
 \qquad z^\ell-c^\ell=vR_\ell(z,c).
 \tag{6}
\]

The source and vector differences respectively use

\[
 (c,v,z)=
 \left(d,\frac{(1-d^2)w}{1+dw},M_d(w)\right),
 \qquad
 \left(-\delta_a,
 \frac{a(1-d^2)^2w}{(1-ad^2)^2(1+\delta_aw)},T_a(w)\right).
 \tag{7}
\]

The second expression preserves the factor \(a=p^n\) in every value and derivative. It avoids the interval inflation from subtracting the separately enclosed powers \(T_a^\ell\) and \(T_a(0)^\ell\).

For height intervals, preserve the phase-amplitude form \(v_{m\ell}(it)=\sqrt\ell\,i^{m-\ell}\mathsf P_{m\ell}(t)\). The positive recurrence in the reference-data note gives the exact amplitude enclosure between its endpoint values. Likewise \(d^m=i^mt^m\) has a fixed phase and monotone amplitude. For the current height range, \(|\delta_a|\le2t_+/(1-t_+^2)\le49/100\), so all retained circle denominators in (7) stay away from zero.

## Angular jet

Use normalized jets \(Z_j=(1/j!)\partial_\theta^jZ\). At an arc center \(\theta_0\), the exact input jet is \(W_j=e^{i\theta_0}i^j/j!\). Height and physical parameters are angular constants. Products use truncated convolution, while reciprocals and logarithms use

\[
 Q_0=Z_0^{-1},\quad
 Q_j=-Z_0^{-1}\sum_{r=1}^jZ_rQ_{j-r},\qquad
 (\log Z)_j=\frac1j\sum_{r=1}^jrZ_rQ_{j-r}\quad(j\ge1).
 \tag{8}
\]

The implemented support_basis interface instead returns actual derivatives of orders \(0,1,2\), matching the existing circle certifier's Taylor convention. Its second derivative is \(2Z_2\); the circle bound therefore retains its factor \(1/2\). Equations (8)--(9) use normalized jets internally and do not change that API convention.

Apply (6)--(8) to both physical branches of (1). The coefficient-conjugate branch conjugates all physical parameters and coefficients, including \(d\mapsto-d\), at the same angular input jet. Simply conjugating the first branch's jet at \(\theta_0\) is incorrect: coefficient conjugation also reflects the evaluation point.

For a remainder of order \(D\), evaluate that jet on the full arc \(\Theta=[\theta_0-\eta,\theta_0+\eta]\), with \(W_j=e^{i\Theta}i^j/j!\), to enclose the normalized derivative uniformly in angle and height. If \(q\) is the retained real source including the supplied centering multiplier, \(q_j(\theta_0)\in[a_j-e_j,a_j+e_j]\), and \(M_D\ge\sup_\Theta|q_D|\), then

\[
 \sup_\Theta q\le
 \max_{|s|\le\eta}\sum_{j=0}^{D-1}a_js^j
 +\sum_{j=0}^{D-1}e_j\eta^j+M_D\eta^D.
 \tag{9}
\]

For \(D=3\), the polynomial maximum needs only the endpoints and an eligible quadratic stationary point. Add the complete physical value error below once. No derivative bound for omitted physical sources or factors is needed.

## Complete value error

Put \(A_+=(1+t_+^2)/(1-t_+^2)\), \(B_+=(1+t_+)/(1-t_+)\), and \(P=|p|,Q=|q|,X=|\xi|\). For \(S_0(r)=r^{L+1}/(1-r)\), define positive geometric upper bounds

\[
 \begin{split}
 G_0(z)&\ge\sum_{m>L}|g_m|z^m,\qquad
 G_0(z)=
 \frac{3\{S_0(Xz)+S_0(X^2z)\}}
 {(1-P^{L+1})(1-Q^{L+1})}
 +\frac{S_0(Qz)}{1-Q^{L+1}},\\
 F_0(z)&=\frac{S_0(Pz)}{1-P^{L+1}}+G_0(z)
 \ge\sum_{m>L}|f_m|z^m.
 \end{split}
 \tag{10}
\]

Every geometric argument used must be below one. In the current height range, \(Pt_+B_+<0.35\) and \(XB_+^2<1\). The omitted linear function is bounded by

\[
 E_L=\frac{F_0(t_+B_+)+F_0(t_+^2)}{L+1}.
 \tag{11}
\]

The nonvector column remainder contracted with a finite trial obeys

\[
 E_{\rm rem,y}
 =2\frac{A_+}{B_+}\|y\|_2G_0(B_+^2).
 \tag{12}
\]

To prove (12), use \(|\sum_\ell\bar y_\ell v_{m\ell}|\le\|y\|_2mA_+B_+^{m-1}\) and \(|M_d(w)^m-d^m|\le2B_+^m\). This can improve the helper's per-column remainder aggregated with \(\|y\|_1\). Coefficient averaging adds no further factor two.

For omitted vector factors put

\[
 \alpha=P^{K+1},\quad \Omega=\frac{\alpha}{1-P},\quad
 D_*=\frac{t_+(1+\alpha)}{1-\alpha t_+^2},\quad
 C_*=\frac{(1+t_+^2)^2}{(1-\alpha t_+^2)^2},\quad
 R_*=D_*+\frac{\alpha C_*}{1-D_*}.
 \tag{13}
\]

Require \(D_*<1\). The factored difference in (6) gives the uniform bound

\[
 E_{\rm vec,y}
 =\frac{\Omega C_*}{1-D_*}
       \sum_{\ell=1}^J\sqrt\ell\,|y_\ell|R_*^{\ell-1}.
 \tag{14}
\]

For a single column, this is exactly the helper's vector_column_tail. If \(y_\ell=\nu_\ell/\sqrt\ell\), the sum is \(\sum_\ell|\nu_\ell|R_*^{\ell-1}\). If also \(|\nu_\ell|\le1\) and \(R_*<1\), it is at most \(1/(1-R_*)\); feasibility is unnecessary for the finite sum itself.

Therefore the complete real source and its retained version satisfy

\[
 \boxed{\displaystyle
 \sup_{|w|=1}|g_y-g_y^{\rm ret}|
 \le E_g=2(E_L+E_{\rm rem,y}+E_{\rm vec,y}).
 }
 \tag{15}
\]

These are uniform bounds over the height interval for every fixed finite complex trial. The polynomials \(h_y,h_u\) have no omitted output harmonic, and each retained rational factor includes all of its output harmonics.

The full rate separately receives the scalar tail \(E_S=F_0(t_+^2)/(L+1)\) and, if \(y^*Ay\) uses the retained matrix, the correction \(E_{\rm op}\|y\|_2^2\) with the helper's complete operator tail. Thus the total correction to retained scalar, quadratic value, and circle support is

\[
 E_S+E_{\rm op}\|y\|_2^2+E_g,
 \tag{16}
\]

plus finite-arithmetic errors not already enclosed by interval evaluation. Do not count a scalar or operator tail again if its complete interval was already used. The actual coarea centering multiplier remains part of the circle inequality; this note only supplies its physical source and complete error.
