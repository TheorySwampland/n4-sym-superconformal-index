# Finite-rank Baxter inverse and signed pressure

Date: 2026-10-28. Ninth analytic batch. Status: complete finite-variable inverse, ordered residue assembly, corrected all-size packet contour, and an actual-kernel norm obstruction, awaiting independent review. The required signed pressure bound remains unresolved.

The Baxter inverse can be constructed at the physical rank before any continuation over long shapes. It has an explicit convergent Noumi difference representation, a source-twisted trace-class kernel at every fixed rank, and a complete ordered sum of its corner residues. The original SU subtraction remains exact. The former accumulation of long-shape poles is absent from this finite-rank construction.

These results do not evaluate the signed trace below the small-charge allowance. The actual inverse kernel already has trace-norm rate at least \(1/30>0.027\) on a physical family where its signed trace has zero pressure. Its ordinary anisotropic realization has a larger norm floor. Thus a bound on that norm cannot supply the desired ceiling. The complete residue sum retains a finite-length endpoint and coupled source currents at every corner; its determinant-shift correction does not vanish. No additional row or hook cutoff is introduced.

## Physical finite space

The [unit entry](../ENTRY.md) and [current report](../output/report.md) were reread in full. The full derivations are in [baxter-finite-inverse.md](baxter-finite-inverse.md), [baxter-residue-assembly.md](baxter-residue-assembly.md), and [baxter-actual-norm.md](baxter-actual-norm.md). The original independent variables, charges, and SU normalization are unchanged.

Use

\[
q=xuv/p,\qquad
f_m=b_m+A_mH_m,
\]
\[
b_m=\frac{x^m-p^m}{1-p^m},\qquad
A_m=\frac{1-x^m}{1-p^m},\qquad
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m}.
\tag{1}
\]

Let \(\pi_N\) evaluate stable symmetric functions on \(N\) variables, and let \(\iota_N\) be the Macdonald section

\[
\iota_NP_\lambda^{(N)}=P_\lambda,
\qquad \ell(\lambda)\le N.
\]

The source on the finite space is exactly

\[
\boxed{T_H^{[N]}=\pi_NT_H\iota_N.}
\tag{2}
\]

For generic physical source, \(T_H\) does not preserve the evaluation ideal \(\ker\pi_N\). Thus (2) cannot be replaced by an arbitrary finite-variable presentation of \(p_m\mapsto H_mp_m\). The section and its possible return from longer shapes are part of the observable.

The exact nonzero rank multiplier is

\[
d_{N,\lambda}
=\prod_{i=1}^N
\frac{(x^{N-i+1};p)_{\lambda_i}}
{(px^{N-i};p)_{\lambda_i}},
\qquad \ell(\lambda)\le N.
\tag{3}
\]

Only these shapes are included before an inverse is taken.

## Actual finite inverse

Let \(\mathscr D_N(s)\) be the finite Macdonald difference generator and \(\mathscr N_N(\zeta)\) Noumi's operator. Their common eigenvalues, with \(a_i=p^{\lambda_i}x^{N-i}\), are

\[
\mathscr D_N(s):\ \prod_{i=1}^N(1-sa_i),
\qquad
\mathscr N_N(\zeta):\
\prod_{i=1}^N\frac{(\zeta xa_i;p)_\infty}{(\zeta a_i;p)_\infty}.
\]

The [finite inverse proof](baxter-finite-inverse.md) establishes convergence of the actual shift series at \(\zeta=p\). Define

\[
\mathscr B_N=\mathscr D_N(x)\mathscr N_N(p),
\qquad
B_{N,\lambda}
=\prod_{i=1}^N
\frac{(x^{N-i+1}p^{\lambda_i};p)_\infty}
{(x^{N-i}p^{\lambda_i+1};p)_\infty}.
\tag{4}
\]

Then the original rank operator satisfies the exact finite-variable identities

\[
\boxed{
C_N^{-1}=\frac{\mathscr B_N}{B_{N,\varnothing}},
\qquad C_N=B_{N,\varnothing}\mathscr B_N^{-1}.}
\tag{5}
\]

The vacuum factor telescopes to

\[
B_{N,\varnothing}
=\frac{(x;x)_N(px^N;p)_\infty}{(p;p)_\infty}
=\bigl(Z_N^{\mathrm{ref},U}\bigr)^{-1}.
\tag{6}
\]

It therefore cancels the complete U-reference partition in the physical index, giving

\[
\boxed{
I_N=\exp\left[-\sum_{m\ge1}\frac{f_m}{m}\right]
\operatorname{Tr}_{\Lambda_N}
\left(\mathscr B_N^{-1}T_H^{[N]}\right).}
\tag{7}
\]

This is the actual finite-rank inverse insertion. The complete SU subtraction is the exponential in (7).

For \(|p|=P<1\), \(|x|=r=e^{-\delta}<1\), both spectra obey

\[
\boxed{
\sup_{\ell(\lambda)\le N}
\max\{\log|B_{N,\lambda}|,\log|B_{N,\lambda}^{-1}|\}
\le K_P(1+\delta^{-1}),}
\tag{8}
\]

where, for example,

\[
K_P=\frac1{(1-P)^2}
+\frac{P(2-P)}{(1-P)^2}+\frac{\pi^2}{6}
\]

is valid. The reciprocal bound keeps the complete zero-\(p\) factor through \((r;r)_N^{-1}\le e^{\pi^2/(6\delta)}\); every remaining factor has a positive power of \(p\). Thus at \(\delta_N\asymp1/\log N\), forward and inverse spectra are polynomial in \(N\), uniformly in every degree and all phases. They are not singular-value bounds for the product in (7).

## Complete source kernel

Put

\[
c_0=\frac{(p;p)_\infty}{(x;p)_\infty},
\qquad
\Delta_{p,x}(Z)=\prod_{i\ne j}
\frac{(z_i/z_j;p)_\infty}{(xz_i/z_j;p)_\infty}.
\]

The finite Cauchy transform for \(\mathscr B_N^{-1}\), followed by the source (2), has the explicit kernel

\[
\boxed{
\mathcal K_{N,H}(Z,W)
=c_0^N\exp\left[
\sum_{m\ge1}\frac{A_mH_m}{m}
p_m(Z)p_m(W^{-1})\right],}
\tag{9}
\]

with integration measure \(\Delta_{p,x}(W)d^\times W/N!\). Stable Cauchy first evaluates the source before the finite-variable specialization; the shapes longer than \(N\) vanish on the other kernel argument. This proves (9) without assuming that the source preserves the evaluation ideal.

For every fixed strict physical point, the source coefficients in (9) decay geometrically in \(m\). Its output is analytic in a polydisc strictly larger than the unit torus. Expanding the output in monomials gives a summable rank-one decomposition at fixed \(N\), so the kernel, including its measure, defines an ordinary \(L^2(\mathbb T^N)\) trace-class operator. This remains true when an individual \(|H_m|\) exceeds one.

Its trace is exactly

\[
\operatorname{Tr}\mathcal K_{N,H}
=\frac{c_0^N}{N!}\int_{\mathbb T^N}
\Delta_{p,x}(Z)
\exp\left[\sum_{m\ge1}\frac{A_mH_m}{m}|p_m(Z)|^2\right]
d^\times Z.
\tag{10}
\]

The identity

\[
c_0^N\Delta_{p,x}(Z)
=\prod_{i\ne j}(1-z_i/z_j)
\exp\left[\sum_{m\ge1}\frac{b_m}{m}|p_m(Z)|^2\right]
\]

returns (7) to the original SU integral with every mode retained. Taking a modulus of the diagonal in (10) returns the original gauge-integrand modulus estimator; it does not exploit a new signed cancellation.

## Rank-first meromorphic continuation

For the residue construction use \(|u|=|v|=1/4\), \(|p|=P=4/5\), so \(|q|\le5/64\). Introduce only a spectral deformation of the already finite-rank multiplier:

\[
\mathcal T_N(z)=\sum_{\ell(\lambda)\le N}d_{z;N,\lambda}a_\lambda,
\qquad a_\lambda=[P_\lambda]T_HP_\lambda,
\]
\[
d_{z;N,\lambda}
=\prod_{(i,j)\in\lambda}
\frac{1-zp^{j-1}x^{N-i+1}}{1-zp^jx^{N-i}}.
\tag{11}
\]

The physical point is \(z=1\), equivalently the old content parameter \(y=x^N\). The complete finite-rank shape convergence proves normal meromorphicity of (11). Its poles are contained in the locally finite set

\[
z_{i,k}=x^{i-N}p^{-k},
\qquad1\le i\le N,\quad k\ge1.
\tag{12}
\]

In particular, every degree has the common analytic disk \(|z|<1/P\). A convenient legal slow radius making every pole modulus distinct is

\[
|x|=P^{1/L_N},\qquad
L_N=\lceil\log(N+e)\rceil+\sqrt2.
\tag{13}
\]

It has zero scalar Cauchy cost, and no equality \(P^s|x|^t=1\) occurs for nonzero integer \((s,t)\). More general parameters can be recovered by grouping colliding poles before meromorphic continuation.

At \(z_{i,k}\), the denominator cell \((i,k)\) is canceled by the numerator cell \((i+1,k+1)\) when both occur. A residue can therefore receive only shapes with

\[
\lambda_i\ge k\ge\lambda_{i+1}.
\]

Write such a shape uniquely as

\[
\lambda=(k+\alpha_1,\ldots,k+\alpha_i,\beta),
\qquad\ell(\alpha)\le i,\quad\beta_1\le k,\quad
\ell(\beta)\le N-i.
\tag{14}
\]

Let \(\mathfrak r_{i,k}\) be the residue at \(w=p^{-k}\) of the complete rectangle factor

\[
\prod_{h=0}^{i-1}
\frac{(wx^{h+1};p)_k}{(wpx^h;p)_k}
=\frac{(wx;x)_i(wx^ip;p)_{k-1}}
{(wp;p)_k(wp^kx;x)_{i-1}}.
\]

The exact complete corner residue is

\[
\boxed{
\operatorname*{Res}_{z=z_{i,k}}\mathcal T_N(z)
=x^{i-N}\mathfrak r_{i,k}\,\mathscr S_{N;i,k},}
\tag{15}
\]
\[
\mathscr S_{N;i,k}
=\sum_{\alpha,\beta\text{ in }(14)}
d_{i,\alpha}(p,x)
\left(\frac xp\right)^{|\beta|}
d_{k,\beta'}(x,p)
a_{(k+\alpha,\beta)}.
\tag{16}
\]

The source in (16) remains coupled across the whole contact. The weight is exactly a super-Macdonald norm divided by its two vacuum norms, as recorded in the [residue proof](baxter-residue-assembly.md). The original finite rank imposes the additional dual restriction \(\beta'_1\le N-i\); it cannot be removed by using an unrestricted super-Cauchy identity. The complex bilinear norm formula supplies no Hermitian positivity at the physical phases.

## Complete ordered residue sum

The outer endpoint is also retained. On circles whose logarithmic radii avoid the \(N\) radial pole classes, the residue proof establishes the uniform degree bound

\[
|d_{z;N,\lambda}|
\le e^{O_P(N\log(N+1))}
\left(\frac{|x|}{P}\right)^{|\lambda|}.
\tag{17}
\]

The physical alphabet remains summable after this degree weight because \((1/4)/P<1\). Dominated convergence at fixed rank therefore gives

\[
\mathcal T_N^\infty
=\sum_{\ell(\lambda)\le N}
\left(\frac xp\right)^{|\lambda|}a_\lambda
=\operatorname{Tr}\left(\Pi_NT_{(x/p)H}\right),
\tag{18}
\]

where \(\Pi_N\) is the stable Macdonald length projection. This endpoint is not the unrestricted thermal product.

For the circles \(\rho_M\to\infty\) prescribed in the companion, the complete finite-rank residue theorem reads

\[
\boxed{
\mathcal T_N(1)=\mathcal T_N^\infty
-\lim_{M\to\infty}
\sum_{\substack{1\le i\le N,\ k\ge1\\|z_{i,k}|<\rho_M}}
\frac{x^{i-N}\mathfrak r_{i,k}}{z_{i,k}-1}
\mathscr S_{N;i,k}.}
\tag{19}
\]

The order of the residue sum is part of (19). Absolute convergence of the outer contact sum is not asserted. Multiplying the whole bracket by \(R_Ne^{-G}/D_N\) gives the original signed index. Thus (19) includes its endpoint, every contact, and the complete source before a large-rank estimate is attempted.

For a bottom contact \(i=N\), the whole current is

\[
\mathscr S_{N;N,k}
=\sum_{\ell(\mu)\le N}d_{N,\mu}a_{\mu+(k^N)}.
\tag{20}
\]

Finite-variable multiplication by \((\det Z)^k\) does not evaluate (20). Its stable lift differs by a term in \(1-\Pi_N\), and \(T_H\) can return that term to the finite section. The exact correction is displayed in the residue companion as

\[
\left\langle(\det Z)^{-k}
\left[T_H(1-\Pi_N)
\{e_N(X)^k\Pi_A(X,Z^{-1})\}\right]_{X=Z}
\right\rangle_{N,\mathrm{ref}}.
\tag{21}
\]

It is nonzero already in an exact degree-two algebraic calculation. Its degree-two contribution also does not disappear merely after summing the finite corners; a matching endpoint correction would be required. Consequently neither minimum contact degree nor \(|H_m/p^m|\le(205/236)^m\) supplies a residue contraction by itself.

## Correct complete packet contour

The properly symmetrized packet repairs one earlier representation-level obstruction. Let \(\xi\) be the Nazarov–Sklyanin vertex from the [eighth note](signed-row-vertex.md), and set

\[
\mathcal B_k=\frac1{k!(1-x)^k}
\operatorname{CT}\left[
\prod_{i\ne j}\frac{1-z_i/z_j}{1-xz_i/z_j}
:\xi(z_1)\cdots\xi(z_k):\right].
\]

The finite Hall–Littlewood norm and Euler inversion give

\[
\mathcal A^{(k)}
=\sum_{j=0}^k
\frac{(-1)^jx^{j(j-1)/2}}{(x;x)_j}\,
\mathcal B_{k-j}.
\tag{22}
\]

For one ordered pair, the ratio of its full symmetrizer to the bare vertex commutator is

\[
\frac{(1-w^{-1})(1-w/p)}
{(1-x/w)(1-xw/p)}.
\tag{23}
\]

Its zero at \(w=p\) cancels the bare derivative-nome contact pole. The complete normal kernel has only the scalar pair poles and admits a common-circle thermal integral at every fixed packet size. Thus the bare six-vertex nesting limit does not apply to one correctly symmetrized packet.

The complete thermal packet has transformed source

\[
W_m=(p^{-m}-1)\frac{H_m}{1-H_m},
\]

and is an actual Hall–Littlewood rank current with modes \(x^m+(1-x^m)W_m\). It is not independently small. Contacts between different complete packets remain in their products and inverses, so (23) does not remove the finite inverse problem in (7) or the contact sum in (19).

## Norm of the actual completed inverse

There is a quantitative obstruction to replacing the signed trace by the norm of its completed kernel. This uses the operator (9) itself, including its input measure, rather than the earlier positive alphabet comparison.

Take the balanced physical family

\[
x=-r_N,\qquad p=u=v=-\frac14,\qquad q=\frac{r_N}{4},
\qquad r_N=e^{-1/\log(N+e)}.
\tag{24}
\]

Then \(H_m=(-1)^m h_m\), with \(h_m=|H_m|>0\) for every mode. The output rotation \((\mathsf U_-F)(Z)=F(-Z)\) is unitary on ordinary \(L^2\), and the exact kernels satisfy

\[
\mathsf K_{N,H}=\mathsf U_-\mathsf K_{N,h}.
\tag{25}
\]

At these real parameters the diagonal trace of \(\mathsf K_{N,h}\) is a positive full gauge integral with modes \(F_m^+=b_m+A_mh_m\). Its first mode tends to

\[
F_1^+\longrightarrow
-\frac35+\frac85\frac{13}{12}=\frac{17}{15}.
\]

Jensen's inequality under the circle density \(1+\cos\theta\), with every other mode retained in the diagonal term, proves

\[
\boxed{
\liminf_N\frac1{N^2}\log\|\mathsf K_{N,H}\|_1
\ge\liminf_N\frac1{N^2}\log\operatorname{Tr}\mathsf K_{N,h}
\ge\frac1{30}>\frac{27}{1000}.}
\tag{26}
\]

The exact SU multiplier has subquadratic cost and does not change this floor. The same rotation and positive-trace argument applies on the invariant symmetric Hardy restriction. The actual signed trace on (24) has zero added-one pressure, by the complete negative-scalar reference estimate. Therefore (26) measures information lost by the norm, rather than positive pressure of the original index.

The specified full ordinary-\(L^2\) realization also fails at the anisotropic radii. On

\[
x=-r_N,\qquad p=-\frac45,\qquad u=v=-\frac14,
\qquad q=\frac{5r_N}{64},
\tag{27}
\]

the first source magnitude tends to \(h=41/59\) and \(A_1\to10/9\). An independent-angle Jensen estimate for the Hilbert–Schmidt norm gives

\[
\boxed{
\liminf_N\frac1{N^2}\log\|\mathsf K_{N,H}\|_1
\ge\liminf_N\frac1{N^2}\log\|\mathsf K_{N,H}\|_2
\ge\frac{10}{9}\frac{(41/59)^2}{4}
=\frac{8405}{62658}>\frac{27}{1000}.}
\tag{28}
\]

The proof keeps the full kernel and input density. One trial density has only its first Fourier moment, so the higher physical modes have zero expectation rather than being removed. The signed trace at (27) again has zero pressure: in the positive Macdonald metric at these real negative parameters, (8) and the full subunit source activity give a polynomial bound.

Equation (28) is specific to the full ordinary-\(L^2\) realization, and is not asserted after an extra input Hardy projection or in every weighted metric. Both estimates show that the corresponding ordinary trace-norm certificate cannot meet the target; neither excludes an estimate that retains the trace's degree signs or a more effective completed residue sum.

## Remaining signed estimate

The finite inverse, its completed source kernel, and its ordered residue sum are now explicit and analytically defined at the physical source. The new work removes the unsupported continuation over long shapes and keeps the determinant-return correction visible.

The required conclusion still needs an estimate of the signed trace in (7), equivalently the complete bracket in (19), below \(27/1000\) at the \(1/4\) target or below \(191/62500\) at \(2/9\). The endpoint projection, coupled corner source, and cross-packet contacts have not been bounded at those rates. The actual-kernel norm floors identify a concrete loss in replacing this signed trace by a norm. No full-pressure theorem, infinite-subsequence version, new equality region, or interior counterexample is obtained.

The previous row/channel and phase reductions remain valid. No new interpretation of their auxiliary channel as a physical flavor or an ordinary Schur hardwall is used here. No numerical rank experiment, independent review, shared-report edit, or commit was performed.
