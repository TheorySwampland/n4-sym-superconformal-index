# Complete binary-radius source current

Date: 2026-10-28. Eighth analytic batch. Status: an exact full-source block-center period and a finite, completed scalar-contact sum at every nonreal scalar parameter in the stated annulus. A full-source rank-two contact amplitude is evaluated and is never zero. No new all-rank signed pressure estimate or quadratic-rate obstruction is proved.

The unit entry, current report, and [previous binary-radius calculation](modular-signed-pressure.md) were reread. The Markdown style skill is used. The formulas below are direct deductions from the original pair integrand; no saddle approximation, root-of-unity substitution, or numerical calculation is used.

## Exact source and block factor

Keep the physical relation and the complete source

\[
q=xuv/p,\qquad
|u|=|v|=|p|=t<1,\qquad t<|x|<1,
\]
\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}.
\tag{1}
\]

Define

\[
P_x(w)=\frac{(1-w)(1-w^{-1})}
{(1-xw)(1-xw^{-1})},
\qquad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{2}
\]

The source bound \(|g_m|\le 12t^m/(1-t^m)^2\) suffices for every series below. The scalar factor in (2) is retained meromorphically.

Let \(N=k+l\), with \(k,l\ge1\), and let \(a\in\mathbb T^k\), \(b\in\mathbb T^l\) be the two internal block configurations. Put

\[
A_m^{\rm block}=p_m(a),\qquad B_m^{\rm block}=p_m(b),
\]
\[
L_m=p_m(a)p_{-m}(b),\qquad
R_m=p_{-m}(a)p_m(b)=\overline{L_m}.
\tag{3}
\]

The letters \(A_m^{\rm block},B_m^{\rm block}\) will only be used in the quadratic-form calculation at the end. Define the full within-block factors by

\[
W_s(z)=
\prod_{i<j}P_x(z_i/z_j)
\exp\!\left[\sum_{m\ge1}\frac{g_m}{m}
p_m(z)p_{-m}(z)\right].
\tag{4}
\]

These retain all spectator interactions and every regular-source self-contraction. The unique SU subtraction is the overall factor \(e^{-G}\), not one subtraction per block.

For a relative block-center variable \(\zeta\), the complete cross factor is

\[
K_{a,b}(\zeta)=
\prod_{i=1}^k\prod_{j=1}^l
P_x(\zeta a_i/b_j)
\exp\!\left[
\sum_{m\ge1}\frac{g_m}{m}
\{\zeta^mL_m+\zeta^{-m}R_m\}\right].
\tag{5}
\]

Write its original and separated center periods as

\[
J_1(a,b)=\oint_{|\zeta|=1}K_{a,b}(\zeta)
\frac{d\zeta}{2\pi i\zeta},
\qquad
J_c(a,b)=\oint_{|\zeta|=c}K_{a,b}(\zeta)
\frac{d\zeta}{2\pi i\zeta},
\quad t<c<|x|.
\tag{6}
\]

Then the exact original and binary-radius gauge integrals are

\[
\boxed{
\begin{aligned}
I_N&=\frac{(1-x)^{-(N-1)}e^{-G}}{N!}
\int_{\mathbb T^k\times\mathbb T^l}
W_k(a)W_l(b)J_1(a,b)\,d\mu(a)\,d\mu(b),\\
I_N^{(k,c)}&=\frac{(1-x)^{-(N-1)}e^{-G}}{N!}
\int_{\mathbb T^k\times\mathbb T^l}
W_k(a)W_l(b)J_c(a,b)\,d\mu(a)\,d\mu(b).
\end{aligned}}
\tag{7}
\]

To insert the extra normalized center integral, rotate the entire first block by \(\zeta\); its internal weight is invariant. This introduces a redundant circle of integral one. As in the previous binary-radius proof, common rescaling gives the determinant-one complex gauge cycle without changing any ratio. There is no extra physical U(1) factor in (7).

## Evaluated center period

Set

\[
\Delta_m=x^m+x^{-m}-2,\qquad
\alpha_m=\Delta_m+g_m.
\tag{8}
\]

For \(t<|\zeta|<|x|\), the scalar identity

\[
P_x(w)=x^{-1}\frac{(1-w)^2}{(1-xw)(1-w/x)}
\]

gives the absolutely convergent full-source expansion

\[
\boxed{
K_{a,b}(\zeta)=x^{-kl}
\exp\!\left[
\sum_{m\ge1}\frac{
\alpha_m L_m\zeta^m+g_mR_m\zeta^{-m}}{m}
\right].}
\tag{9}
\]

For an arbitrary sequence \(v=(v_m)_{m\ge1}\), define its complete coefficient \(H_d(v)\) by

\[
\exp\!\left[\sum_{m\ge1}\frac{v_m z^m}{m}\right]
=\sum_{d\ge0}H_d(v)z^d.
\tag{10}
\]

Exact relative-center integration now yields

\[
\boxed{
J_c(a,b)=x^{-kl}
\sum_{d\ge0}
H_d\bigl((\alpha_mL_m)_{m\ge1}\bigr)
H_d\bigl((g_mR_m)_{m\ge1}\bigr).}
\tag{11}
\]

There is no complex conjugation in the general formula. It includes all scalar cross powers, all regular modes, and every regular-source insertion order. It is independent of \(c\) throughout \(t<c<|x|\).

For completeness, choose \(t<c_-<c_+<|x|\). Cauchy estimates on the two exponentials in (9) give bounds of the form

\[
|H_d(\alpha L)|\le M_+c_+^{-d},\qquad
|H_d(gR)|\le M_-c_-^d.
\]

The constants are finite and uniform over the compact internal block tori at each fixed rank. Thus the summand in (11) has a geometric majorant \(M_+M_-(c_-/c_+)^d\). This proves both the completed summation and its interchange with the remaining block integrals in (7).

When \(g_m=0\), only \(d=0\) remains. Equation (7) then reduces exactly to the scalar identity (21) of [the preceding calculation](modular-signed-pressure.md). At nonzero source, the terms \(d\ge1\) are precisely the cross-source contractions missing from that scalar factorization.

## Complete scalar-contact sum

For fixed internal configurations, the only poles of (5) in \(c<|\zeta|<1\) are

\[
\zeta_{ij}=x\frac{b_j}{a_i},
\qquad 1\le i\le k,\quad1\le j\le l.
\tag{12}
\]

The regular exponential is analytic throughout the larger annulus \(t<|\zeta|<1/t\). The opposite scalar poles have radius \(|x|^{-1}>1\). Consequently every scalar contact crossed by this simultaneous block move is included in (12).

If the \(kl\) values (12) are distinct, define

\[
\begin{aligned}
\mathscr R_{ij}(a,b)
={}&-\frac{1-x}{x(1+x)}
\prod_{(h,n)\ne(i,j)}
P_x\!\left(x\frac{a_hb_j}{a_ib_n}\right)\\
&\times\exp\!\left[
\sum_{m\ge1}\frac{g_m}{m}
\{\zeta_{ij}^{m}L_m+\zeta_{ij}^{-m}R_m\}
\right].
\end{aligned}
\tag{13}
\]

The scalar coefficient is the exact oriented residue

\[
\operatorname*{Res}_{w=x}P_x(w)\frac{dw}{w}
=-\frac{1-x}{x(1+x)}.
\tag{14}
\]

All other scalar factors, every source mode, and every spectator in the other cross pairs remain in (13). The inward contact completion is

\[
\boxed{
J_1(a,b)=J_c(a,b)+\mathscr R(a,b),
\qquad
\mathscr R(a,b)=\sum_{i,j}\mathscr R_{ij}(a,b).}
\tag{15}
\]

Substituting (15) into (7) gives the complete global difference \(I_N-I_N^{(k,c)}\). In particular, (15) is not a statement that the scalar crossings vanish.

The grouped function \(\mathscr R\) has a unique regular continuation when several values (12) coincide. Indeed, it is the difference of the two circle integrals in (6), whose contours stay a fixed distance from all poles. Individual summands in (13) can diverge on such a collision and must not be integrated or bounded separately there. The continued sum includes the resulting multiple-pole residues.

There is also a finite divided-difference form that makes this grouping explicit. Enumerate the \(M=kl\) ratios \(r_\nu=b_j/a_i\), set \(z_\nu=xr_\nu\), and define

\[
S(\zeta)=
\frac{\prod_{\nu=1}^{M}(1-\zeta/r_\nu)^2}
{\prod_{\nu=1}^{M}(1-x\zeta/r_\nu)},
\]
\[
E(\zeta)=\exp\!\left[
\sum_{m\ge1}\frac{g_m}{m}
\{\zeta^mL_m+\zeta^{-m}R_m\}\right].
\]

For distinct nodes, use \([z_1,\ldots,z_M]F=\sum_\nu F(z_\nu)/\prod_{\mu\ne\nu}(z_\nu-z_\mu)\). Then

\[
\boxed{
\mathscr R(a,b)=(-1)^M\!\left(\prod_{\nu=1}^{M}r_\nu\right)
[z_1,\ldots,z_M]\left(\frac{S(\zeta)E(\zeta)}{\zeta}\right).}
\tag{16}
\]

At repeated nodes this means the confluent divided difference. Its existence follows either by the finite residue identity or by (15); no analyticity at the excluded origin is required. Equations (11), (15), and (16) are one complete conditional current with all scalar pole sums retained.

## A nonzero full-source contact amplitude

At \(N=2\), \(k=l=1\), the sole internal ratio is absorbed by the center circle and there is no remaining spectator integral. Equations (7) and (13) give the exact evaluation

\[
\boxed{
I_2-I_2^{(1,c)}
=-\frac{1}{2x(1+x)}
\exp\!\left[
\sum_{m\ge1}\frac{g_m}{m}
\{1+x^m+x^{-m}\}\right],
\qquad t<c<|x|<1.}
\tag{17}
\]

The exponent converges absolutely because \(t<|x|\). Therefore this completed full-source contact amplitude is never zero in the stated domain. The term one inside the braces includes the original SU subtraction together with the two block self-contractions.

This applies, in particular, on the genuinely nonreal physical family

\[
x=r\frac{3+4i}{5},\qquad
u=v=it,\quad p=t,\quad q=-xt,
\qquad t\in\{2/9,1/4\},\quad t<r<1.
\tag{18}
\]

As \(r\uparrow1\), (17) has a finite nonzero limit. This is the same phase family on which the original gauge-modulus functional is unstable in the preceding note. Equation (17) shows directly, with the full physical source, that a finite radial move there cannot be treated as contact-free. It is a rank-two evaluation and does not establish an all-rank quadratic pressure obstruction.

## A positive center period and its spectator cost

A useful exact specialization tests what (11) does and does not imply. Let

\[
x=re^{i\theta},\qquad
u=p=t,\qquad v=te^{-i\theta},\qquad
q=rt,\qquad Q=xv=rt.
\tag{19}
\]

The physical letter is the full Schur specialization

\[
f_m=\frac{x^m+v^m-2Q^m}{1-Q^m},
\]
\[
\alpha_m=
\frac{(1-x^m)^2}{x^m(1-Q^m)},
\qquad
g_m=Q^m\alpha_m.
\tag{20}
\]

For fixed internal blocks and \(c\in(t,1)\), the separated period has a regular limit as \(r\uparrow1\). Put \(\xi=e^{i\theta}\). In that limit,

\[
\alpha_m^*=
\frac{\xi^m+\xi^{-m}-2}{1-t^m}\le0,
\qquad g_m^*=t^m\alpha_m^*.
\]

Since the coefficients in (10) are real polynomials in their arguments, (11) becomes

\[
\boxed{
\lim_{r\uparrow1}\xi^{kl}J_c(a,b)
=\sum_{d\ge0}t^d
\left|H_d\bigl((\alpha_m^*L_m)_{m\ge1}\bigr)\right|^2
\ge1.}
\tag{21}
\]

Equivalently, choosing the allowed center radius \(\sqrt t\) makes the limiting exponent in (9) real. This is a completed all-mode center period, not a one-mode approximation.

Its positivity alone is not a pressure obstruction: the spectator factors in (4) must still be retained. The corresponding real quadratic form, including both block self-energies and the separated cross interaction at center phase \(\psi\), is

\[
\begin{aligned}
\Phi={}&\sum_{m\ge1}\frac{\alpha_m^*}{2m}
\Bigl\{
(1+t^m)(|A_m^{\rm block}|^2+|B_m^{\rm block}|^2)
 +4t^{m/2}\operatorname{Re}
(e^{im\psi}A_m^{\rm block}\overline{B_m^{\rm block}})
\Bigr\}\\
={}&\sum_{m\ge1}\frac{\alpha_m^*}{2m}
\Bigl\{
|e^{im\psi}A_m^{\rm block}+t^{m/2}B_m^{\rm block}|^2
 +|t^{m/2}e^{im\psi}A_m^{\rm block}+B_m^{\rm block}|^2
\Bigr\}\le0.
\end{aligned}
\tag{22}
\]

This identity applies whenever the displayed quadratic series is defined, in particular for finite Fourier profiles. It uses \(\operatorname{Re}(f_m-1)=(1+t^m)\alpha_m^*/2\). Thus a large positive cross factor in (21) cannot by itself supply a positive full quadratic action on this slice. No boundary continuation of the original gauge cycle is asserted in (21)–(22); the regular separated center period and its quadratic diagnostic are the quantities calculated.

## Remaining signed estimate

The exact full-source extension has two useful consequences. First, every radius \(c\in(t,|x|)\) gives the same signed separated integral and the same completed contact sum. Changing the finite radius inside that chamber cannot optimize either signed object. Second, the original global current is explicitly the block integral of the complete combination (11) plus (16), with the spectator source and SU factor fixed by (7).

The missing step is an all-rank estimate of that complete combination, or a controlled cancellation after the remaining block integrations and the original electric coefficient extraction. The rank-two evaluation (17), the conditional positivity (21), and a favorable local saddle of (11) do not supply such an estimate. No new scalar-phase supremum bound, entropy equality region, or interior counterexample is inferred.
