# Finite fermionic displacement of the signed residual

Date: 2026-10-28. Tenth analytic batch. Status: an exact finite-wall compression of the completed residual and an evaluated obstruction to the associated positive Gaussian-field estimate. The original localized residual has no improved rate bound from this mechanism. The full entry, ninth continuation, finite singlet theorem, and saved current estimates were read. No numerical scan, independent review, new cutoff, shared-report edit, or commit was performed.

## Result

The finite fermionic current admits the exact identity

\[
\boxed{
T_N(x;a,b)=Z_N^{\rm sc}(x)e^{\mathcal Q(a,b)}
-\operatorname{Tr}_{\Pi_N\mathscr F}
\left[x^{\mathcal E}\Pi_Ne^{\widehat B}
(1-\Pi_N)e^{\widehat A}\Pi_Ne^{-A_{x,N}}\right].}
\tag{1}
\]

Here \(\Pi_N\) retains the actual rank-\(N\) occupation wall, \(\mathcal Q(a,b)=\sum_m a_mb_m/m\), and the definitions below retain every physical source mode. Equation (1) completes the current ordering before any absolute value and introduces no factor \((1-x^m)^{-1}\).

After the original auxiliary Gaussian integration, the first term of (1), including the SU factor, has zero original four-charge local and complete Gaussian rate. The second term therefore carries the original rates. At the target \(\alpha_\star=(1,544/3375,544/3375,0)\), its exact physical-grade projection agrees with the smaller completed residual \(P_N+Q_N\) of [finite-singlet-asymptotic.md](finite-singlet-asymptotic.md), up to the already controlled error of rate at most \(7/15\). No overlap of independently selected sectors is asserted.

A two-pair current displacement gives a genuine all-field upper inequality. Optimizing every independent covariance-preserving rescaling of the auxiliary field gives the exact modal budget

\[
\boxed{
\mathcal B_m(X)
=\frac{|h_m|}{|1-x^m|}
+\operatorname{Re}\frac{h_m}{1-\overline{x}^{\,m}}
=\frac{|g_m|+\operatorname{Re}g_m}{|1-x^m|^2},
\qquad g_m=(1-x^m)h_m.}
\tag{2}
\]

This is the optimum within the specified two-pair displacement and diagonal field rescaling; it is not an optimum over all signed estimates.

The resulting Gaussian-field majorant is integrable exactly when every \(\mathcal B_m<1\). However, if a physical mode has positive real Haar energy,

\[
\lambda_m:=\operatorname{Re}(f_m-1)>0,
\]

then

\[
\boxed{
\mathcal B_m
\ge1+\frac{1-|x|^{2m}+2\lambda_m}{|1-x^m|^2}>1.}
\tag{3}
\]

In particular, the proposed majorant diverges already in that one Gaussian variable at every finite rank. The original signed integral remains convergent. This rules out the stated displacement followed by its positive norm estimate on the retained unstable region; it does not rule out further signed cancellation inside (1).

## Original current and rank wall

Use the complete physical source

\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad q=xuv/p.
\tag{4}
\]

Write

\[
E(X)=\operatorname{PE}[-f]
=(1-x)e^{-G},\qquad G=\sum_{m\ge1}g_m/m.
\]

On \(\mathscr H_N=\bigwedge^N\ell^2(\mathbb Z_{\ge0})\), put

\[
\mathcal E_N=d\Gamma_N(D)-\frac{N(N-1)}2,
\qquad De_j=je_j,
\]
\[
A_N(a)=d\Gamma_N\!\left(\sum_{m\ge1}\frac{a_m}{m}S^m\right),
\qquad
B_N(b)=d\Gamma_N\!\left(\sum_{m\ge1}\frac{b_m}{m}(S^*)^m\right),
\qquad A_{x,N}=A_N((x^ma_m)_m).
\tag{5}
\]

The exact conditional trace is

\[
T_N(x;a,b)
=\operatorname{Tr}_{\mathscr H_N}
\left[x^{\mathcal E_N}e^{B_N(b)}e^{A_N(a)-A_{x,N}}\right].
\tag{6}
\]

For independent standard complex Gaussians \(Z_m\), choose

\[
a_m=\sqrt{mh_m}\,Z_m,\qquad
b_m=\sqrt{mh_m}\,\overline{Z_m}.
\tag{7}
\]

The saved fixed-rank fermionic identity gives

\[
\boxed{I_N(X)=E(X)\,\mathbb E_ZT_N(x;a,b).}
\tag{8}
\]

Canonical rank extraction has already been performed in (6). There is no grand-rank Gaussian interchange. The excitation trace of the scalar reference is exactly

\[
Z_N^{\rm sc}(x)
=\operatorname{Tr}_{\mathscr H_N}x^{\mathcal E_N}
=\prod_{j=1}^N(1-x^j)^{-1}.
\tag{9}
\]

The occupation basis identifies \(\mathscr H_N\) with the Schur subspace of the Hall Fock space \(\mathscr F\) spanned by diagrams with at most \(N\) rows. Denote this orthogonal projection by \(\Pi_N\), and let \(\mathcal E\) be ordinary degree on \(\mathscr F\). The unrestricted currents are

\[
\widehat A=\sum_{m\ge1}\frac{a_m}{m}p_m,
\qquad
\widehat B=\sum_{m\ge1}b_m\partial_{p_m},
\qquad
[\widehat B,\widehat A]=\mathcal Q(a,b)\mathbf1.
\tag{10}
\]

Their compressions are (5). Removing a rim hook cannot increase the number of rows, while adding one cannot return from more than \(N\) rows to at most \(N\). Thus

\[
(1-\Pi_N)\widehat B\Pi_N=0,
\qquad
\Pi_N\widehat A(1-\Pi_N)=0.
\tag{11}
\]

The occupation diagram in this realization is a canonical scalar-reference label. It is not identified term by term with the full-source Frobenius diagram in the earlier finite singlet carrier. The equality (8) is the completed interface between the two constructions.

## Exact crossing identity

Equations (10)–(11) give

\[
\begin{aligned}
\Pi_Ne^{\widehat B}e^{\widehat A}\Pi_N
&=e^{B_N}e^{A_N}
+\Pi_Ne^{\widehat B}(1-\Pi_N)e^{\widehat A}\Pi_N,\\
\Pi_Ne^{\widehat A}e^{\widehat B}\Pi_N
&=e^{A_N}e^{B_N}.
\end{aligned}
\]

The central normal-ordering identity on the unrestricted Hall space therefore proves

\[
\boxed{
e^{B_N}e^{A_N}
=e^{\mathcal Q(a,b)}e^{A_N}e^{B_N}
-W_N(a,b),}
\tag{12}
\]
\[
W_N(a,b)
=\Pi_Ne^{\widehat B}(1-\Pi_N)e^{\widehat A}\Pi_N.
\]

The expression for \(W_N\) is first read through its finite-energy matrix elements. Equivalently, (12) defines its bounded extension on \(\mathscr H_N\). For finite fields, absolute Schur Cauchy bounds justify the crossing matrix elements; the geometric physical source then supplies the convergent full-mode limit. No estimate for \(W_N\) is inferred by replacing its middle projection by the identity.

The exact thermal intertwining is

\[
x^{\mathcal E_N}e^{A_N}=e^{A_{x,N}}x^{\mathcal E_N}.
\tag{13}
\]

Multiply (12) by \(x^{\mathcal E_N}\) on the left and \(e^{-A_{x,N}}\) on the right, then take the trace. In the first term, (13) and cyclicity remove the two opposite creation exponentials. The remaining lowering exponential has diagonal entries one. Hence

\[
\operatorname{Tr}
\left[x^{\mathcal E_N}e^{A_N}e^{B_N}e^{-A_{x,N}}\right]
=Z_N^{\rm sc}(x),
\]

which proves (1).

If \(b_m=\overline{a_m}\), the crossing operator before the last thermal factor is positive:

\[
W_N(a,\overline a)
=\bigl((1-\Pi_N)e^{\widehat A}\Pi_N\bigr)^*
\bigl((1-\Pi_N)e^{\widehat A}\Pi_N\bigr)\ge0.
\tag{14}
\]

Neither \(x^{\mathcal E_N}\) at complex \(x\) nor \(e^{-A_{x,N}}\) preserves that positivity. The physical complex covariance in (7) need not satisfy \(b=\overline a\), either. Thus (14) is not a sign assertion for the completed boundary term in (1).

## Complete coefficient interface

On the physical torus with transverse radius at most \(1/4\), the saved full-source estimate gives a uniform positive lower bound on \(\operatorname{Re}(1-h_m)\), and \(\sum_m|h_m|<\infty\). Therefore

\[
\mathbb E_Ze^{\mathcal Q(a,b)}
=\prod_{m\ge1}(1-h_m)^{-1}.
\]

The complete auxiliary scalar term in (1) is

\[
\begin{aligned}
\mathcal S_N^{\rm can}(X)
&=E(X)Z_N^{\rm sc}(x)\prod_{m\ge1}(1-h_m)^{-1}\\
&=E(X)\frac1{(x;x)_N}
\frac{(p;p)_\infty(q;q)_\infty}
{(u;u)_\infty(v;v)_\infty}.
\end{aligned}
\tag{15}
\]

Let \(\mathcal V_N(X)\) be \(E(X)\) times the Gaussian expectation of the crossing trace in (1). Its expectation is convergent on that torus: by (1), it is the difference of the integrable central exponential and the original fixed-rank conditional trace. The exact physical equality is

\[
\boxed{I_N=\mathcal S_N^{\rm can}-\mathcal V_N.}
\tag{16}
\]

This also holds coefficientwise at the original expansion germ. Every derivative mode, the dependent fugacity, and the SU subtraction remain.

There is a direct rank-uniform coefficient bound for (15). For the original grading \(j(a)=2(a_1+a_2+a_3)+3a_4\), let \(\|\cdot\|_\beta\) be the absolute coefficient norm with weight \(e^{-\beta j(a)}\). At every fixed \(\beta>0\),

\[
\boxed{
\sup_N\|\mathcal S_N^{\rm can}\|_\beta
\le\|E\|_\beta
\prod_{m\ge1}
\frac{(1+e^{-3\beta m})^2}{(1-e^{-2\beta m})^3}
<\infty.}
\tag{17}
\]

The full source has \(\|E\|_\beta<\infty\); this is the existing absolute grading estimate. The other factors in (17) follow directly from (15), using the exact physical grades of \(x,u,v,p,q\). No scalar degree is deleted.

If \(s_N(a)\) denotes the coefficient array of (15), four-charge square completion gives, for \(\mathbf j=(2,2,2,3)\),

\[
\limsup_N\frac1{N^2}
\log\left(1+\|s_N\|_{\kappa,\alpha}\right)
\le\max\left\{0,\beta j(\alpha)+\frac{21\beta^2}{4\kappa}\right\}.
\]

Sending the fixed \(\beta\) to zero after the rank limit proves zero complete Gaussian rate at every fixed \(\kappa>0\), uniformly for \(\kappa\ge\kappa_0>0\) and compact charge centers. The same coefficient bound proves zero local rate. This uses the original Gaussian norm, not a Gaussian field norm.

To state the direct interface with the previous packet, put

\[
n=N^2,\qquad b=544/3375,\qquad
D_N=n+2\lfloor bn\rfloor,
\qquad J_N=2D_N.
\]

Let \(v_N\) be the coefficient array of \(\mathcal V_N\), and let \(\mathsf P_{J_N}\) project onto exact physical grade \(J_N\). The saved carrier relation and (16) give

\[
\boxed{
P_N+Q_N
=\mathsf P_{J_N}v_N
+\mathsf P_{J_N}(e_N-s_N).}
\tag{18}
\]

The same \(P_N,Q_N,e_N\) as in the finite singlet theorem are used here. Grade projection is contractive in the original four-charge Gaussian norm. Hence the last term has upper rate at most \(7/15\) for \(\kappa\ge4096\), at the actual center \(\alpha_\star\). Equation (18) transfers the already completed residual to one crossing trace; it supplies no improved upper bound for that trace.

## Two finite-current norm facts

Let \(C_N=d\Gamma_N(C)\), where

\[
C=\sum_{m\ge1}\frac{c_m}{m}S^m,
\qquad Q(c)=\sum_{m\ge1}\frac{|c_m|^2}{m}.
\]

Two different orderings have the bounds

\[
\boxed{
\|e^{C_N}e^{-C_N^*}\|\le e^{Q(c)/2},
\qquad
\|e^{-C_N^*}e^{C_N}\|\le1.}
\tag{19}
\]

For the first, lowering invariance in (11) identifies the product with the compression of its unrestricted Hall counterpart. The latter is

\[
e^{\widehat C}e^{-\widehat C^*}
=e^{Q(c)/2}e^{\widehat C-\widehat C^*}.
\]

The second factor is a Weyl unitary. Orthogonal compression proves the first inequality in (19).

For the second, put \(c(z)=\sum_m c_mz^m/m\). On one-particle Hardy space,

\[
e^{-C^*}e^C=T\!\left(e^{c(z)-\overline{c(z)}}\right).
\]

The symbol has modulus one, so this Toeplitz operator is a contraction. Taking its \(N\)-th exterior power proves the second inequality. Both facts hold at arbitrary field size. Finite mode polynomials prove the statements first, and the summable physical fields give their operator-norm limit.

The reverse-order contraction is not the full-Hall factor \(e^{-Q(c)/2}\) times a unitary. Replacing its norm bound one by that smaller scalar would require additional control of the finite wall and thermal trace.

## Exact two-pair displacement

Fix a strict scalar point \(0<|x|<1\), and write \(z_m=x^m\). Define two creation coefficient sequences

\[
c_{1,m}=-a_m-\frac{\overline{b_m}}{1-z_m},
\qquad
c_{2,m}=a_m+\frac{z_m\overline{b_m}}{1-z_m},
\qquad v_m=z_mc_{1,m}.
\tag{20}
\]

Let \(C_{1,N},C_{2,N},V_N\) denote their creation currents. These choices satisfy

\[
C_{1,N}+C_{2,N}=-B_N^*,
\qquad
C_{2,N}=A_N-A_{x,N}-V_N.
\]

Thermal intertwining gives

\[
e^{V_N}x^{\mathcal E_N}
=x^{\mathcal E_N}e^{C_{1,N}}.
\]

Conjugating the trace in (6) by \(e^{V_N}\), and splitting its commuting lowering currents, therefore gives the exact equality

\[
\boxed{
T_N
=\operatorname{Tr}_{\mathscr H_N}
\left[
x^{\mathcal E_N}
e^{C_{1,N}}e^{-C_{1,N}^*}
e^{-C_{2,N}^*}e^{C_{2,N}}
\right].}
\tag{21}
\]

At each fixed strict tuple, every current in (20) is bounded on \(\mathscr H_N\); \(|1-x^m|\ge1-|x|\) suffices for the full-mode convergence. Thus the similarity and trace cyclicity used in (21) are legitimate. No bound on the condition number of the similarity is introduced.

Applying (19), followed by the scalar trace norm, proves the all-field estimate

\[
\boxed{
|T_N(x;a,b)|
\le Z_N^{\rm sc}(|x|)
\exp\left[\frac12\sum_{m\ge1}
\frac{|a_m+\overline{b_m}/(1-x^m)|^2}{m}\right].}
\tag{22}
\]

This proof keeps the finite particle wall. It neither takes absolute hook coefficients nor replaces the trace by a grand-canonical Gaussian determinant.

## Optimized full-mode field budget

The covariance in (7) permits the independent rescalings

\[
a_m=s_m\sqrt{mh_m}\,Z_m,
\qquad
b_m=s_m^{-1}\sqrt{mh_m}\,\overline{Z_m},
\qquad s_m\ne0.
\tag{23}
\]

They preserve the physical Gaussian identity because \(a_mb_m=mh_m|Z_m|^2\). At fixed strict \(x\), the minimizing sequence below is bounded above and away from zero, so it preserves the full-source summability and fixed-rank completion.

Write \(|s_m|=\rho_m\). The coefficient of \(|Z_m|^2\) in the exponent of (22) is

\[
\frac12\left[
\rho_m^2|h_m|
+\rho_m^{-2}\frac{|h_m|}{|1-z_m|^2}
+2\operatorname{Re}\frac{h_m}{1-\overline z_m}
\right].
\tag{24}
\]

For \(h_m\ne0\), its minimum is attained at

\[
\rho_m^2=|1-z_m|^{-1}.
\]

The elementary arithmetic-geometric mean inequality then gives exactly (2); for \(h_m=0\), the budget is zero. Every \(\mathcal B_m\) is nonnegative. At a fixed strict physical tuple, geometric source decay gives \(\sum_m\mathcal B_m<\infty\).

The complete optimized majorant in (22) is therefore

\[
Z_N^{\rm sc}(|x|)
\exp\left[\sum_{m\ge1}\mathcal B_m|Z_m|^2\right].
\tag{25}
\]

For a standard complex Gaussian, \(\mathbb Ee^{b|Z|^2}=(1-b)^{-1}\) for \(0\le b<1\), and the integral is infinite for \(b\ge1\). Thus (25) is integrable exactly when all \(\mathcal B_m<1\). In that case, (8) gives the actual finite-rank full-source bound

\[
\boxed{
|I_N(X)|
\le |E(X)|Z_N^{\rm sc}(|x|)
\prod_{m\ge1}(1-\mathcal B_m(X))^{-1}.}
\tag{26}
\]

All modes and all Gaussian field sizes are included in (26). A useful uniform pressure conclusion would additionally require a uniform summability bound and a uniform positive margin below one. Neither is claimed on a new phase region here. In particular, the denominators in (20) and (24) need separate treatment at approaching resonant modes.

## Evaluated integrability obstruction

For any strict physical mode, set \(z=x^m\), \(g=g_m\), and \(\lambda=\operatorname{Re}(f_m-1)\). Since

\[
\operatorname{Re}g=1-\operatorname{Re}z+\lambda,
\]

equation (2) and \(|g|\ge\operatorname{Re}g\) give

\[
\begin{aligned}
\mathcal B_m
&\ge\frac{2(1-\operatorname{Re}z+\lambda)}{|1-z|^2}\\
&=1+\frac{1-|z|^2+2\lambda}{|1-z|^2}.
\end{aligned}
\tag{27}
\]

This proves (3) already inside the scalar disk. At a nonresonant scalar-boundary point \(|x|=1\), it becomes

\[
\boxed{
\lambda_m>0\quad\Longrightarrow\quad
\mathcal B_m\ge1+\frac{2\lambda_m}{|1-x^m|^2}
\ge1+\frac{\lambda_m}{2}>1.}
\tag{28}
\]

A resonant boundary mode \(x^m=1\) has \(f_m-1=0\), so it cannot be the positive mode in (28). Other resonant modes still matter for any proposed full-mode estimate, and are not removed from the problem.

Thus a retained phase with even one positive real mode makes the best majorant furnished by (21)–(24) nonintegrable. Optimizing the field scale cannot fix this defect. Taking an additional positive estimate of the crossing trace in (1) through this majorant cannot control the original localized residual there.

The failure concerns the estimate, not the signed current. The exact original Gaussian completion is convergent at every fixed rank by its linear-field bound; (25) has replaced essential cancellation by a larger quadratic expression. Even in regions where (26) is finite, no new phase cover or smaller value of the complete four-charge residual norm has been established.

## Remaining signed quantity

Equation (18) preserves the actual Gaussian center, the original four charges, and the existing error threshold. The independent complete endpoint estimate in [singlet-degree-continuation.md](singlet-degree-continuation.md) gives an upper cap below \(81/100\) for \(\kappa\ge4096\); the displacement mechanism here supplies no further improvement. The gravitational target is still \(8\pi\sqrt2/75\).

The finite-wall identity (1) isolates the outstanding correlation: the crossing operator must be combined with its thermal weight, terminal creation factor, and physical Gaussian covariance before the coefficient norm is estimated. The two-pair displacement retains those objects algebraically, but its positive norm step discards the negative central contribution of the reverse-order pair. Equations (27)–(28) quantify the resulting loss on precisely the unstable modes that remain to be controlled.

No new full-index upper bound below gravity, new-density original-index lower bound, or entropy counterexample follows from this mechanism.
