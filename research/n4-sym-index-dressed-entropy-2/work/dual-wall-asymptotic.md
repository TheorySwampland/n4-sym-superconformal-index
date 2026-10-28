# Signed dual-wall asymptotic and continuation boundary

Date: 2026-10-28. Eleventh analytic batch. Status: evaluated complete signed wall-current asymptotics and quantitative failures of uniform wall continuation, awaiting independent review. The original unstable quarter-root pressure at the two small radii remains unresolved.

The whole width-minus-row current now has a matching asymptotic on a homogeneous source disk at \(t=1/4\) and \(2/9\). Its disk maximum grows as \(\exp[(\mathscr S(t)+o(1))N^2/\delta_N]\), while the physical endpoint of the reference family has zero pressure. At the opposite auxiliary marker, the complete wall current cancels the entire dual row trace with exponential relative accuracy. All square, tail, and determinant-return terms have already been assembled.

A separate physical witness uses an inherited complete pointwise amplitude at a fixed high-density onset. There the ordinary dual trace has zero pressure but the complete signed wall difference has a strictly positive evaluated rate. Its exact affine wall evolution has an exponentially narrow transition scale. These results rule out uniform continuation claims that discard the wall difference. They do not supply the missing small-radius estimate at the unstable quarter-root phase.

## Complete current and retained normalization

The [unit entry](../ENTRY.md) and [tenth continuation](../output/tenth-continuation.md) were reread in full. The complete proofs are [dual-wall-contour.md](dual-wall-contour.md) and [dual-wall-evolution.md](dual-wall-evolution.md). The finite inverse, ordinary dual reference, both walls, and their source compression are those of [baxter-return-contour.md](baxter-return-contour.md).

Keep

\[
q=xuv/p,\qquad
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m},\qquad
J_m=\left(\frac xp\right)^mH_m.
\tag{1}
\]

On the dual Macdonald space with parameters \((x,p)\), the two insertions are

\[
\mathscr W_NP_\mu
=\mathbf1_{\{\mu_1\le N\}}d_{x^{-N},\mu}(x,p)P_\mu,
\]
\[
\mathscr R_NP_\mu
=\mathbf1_{\{\ell(\mu)\le N\}}d_{p^N,\mu}(x,p)P_\mu.
\tag{2}
\]

The completed signed difference is

\[
\boxed{
\mathcal D_N=\operatorname{Tr}^{\rm comp}
\bigl((\mathscr W_N-\mathscr R_N)T_J\bigr).}
\tag{3}
\]

The first insertion is exactly the original rank trace after physical Macdonald inversion. The second is the ordinary dual rank trace. The two walls and their two different multipliers are part of (3).

With their exact reference and SU prefactors,

\[
\boxed{
I_N^{\rm o}=E_N+F_N^{\rm o}\mathcal D_N,
\qquad
E_N=\frac{F_N^{\rm o}}{F_N^{\rm d}}I_N^{\rm d}.}
\tag{4}
\]

On the physical family \(q=rp\), \(|x|=r\), \(|u|=|v|=|p|=t<1\), the ordinary dual-index coercivity proof has constants finite for every fixed \(t<1\). Its complete estimate is

\[
\log|I_N^{\rm d}|
\le \frac{t^2}{(1-t)^2(1-t^2)}\,\delta N^2
+O_t\!\left(N\log(N/\delta)+\delta^{-1}\right),
\quad \delta=-\log r.
\tag{5}
\]

The exact prefactors have two-sided logarithmic cost \(O_t(1+\delta^{-1})\). Thus at
\(\delta_N=1/\log(N+e)\), the reference \(E_N\) has zero added-one quadratic pressure. Equation (4) preserves the original pressure in the complete signed current \(F_N^{\rm o}\mathcal D_N\). No separate contact or diagram tail is substituted for it.

## A complete small-radius source disk

For the quantitative disk theorem, take the strict physical reference point

\[
x=r_N,\qquad p=t,\qquad u=v=-t,\qquad q=r_Nt,
\qquad t\in\{1/4,2/9\}.
\tag{6}
\]

Introduce the homogeneous source marker

\[
H_m(\sigma)=\sigma^mH_m,\qquad
J_m(\sigma)=\sigma^mJ_m,
\tag{7}
\]

in both complete traces in (3). This is a symmetric-degree marker. The original physical source is \(\sigma=1\); \(\sigma=-1\) is an auxiliary marked source, rather than another asserted physical fugacity specialization.

For every fixed rank, both traces are analytic for \(|\sigma|r_N<1\). Their completed marked SU integrals use the full modes

\[
f_m^{\rm o}(\sigma)
=\frac{R-T}{1-T}+\frac{1-R}{1-T}\sigma^mH_m,
\]
\[
f_m^{\rm d}(\sigma)
=\frac{T-R}{1-R}+\frac{1-T}{1-R}\sigma^mJ_m,
\qquad R=r_N^m,quad T=t^m.
\tag{8}
\]

Every mode and the full SU subtraction are retained. The marked normalization factors have two-sided logarithmic bounds \(O_t(1+\delta_N^{-1})\) on the entire unit disk.

At \(\sigma=-1\), all source activities are positive, and the full dual modes are explicitly

\[
\boxed{
f_m^{\rm d}(-1)=
\begin{cases}
\displaystyle\frac{T+R-2RT}{1-RT},&m\text{ even},\\[6pt]
\displaystyle\frac{T+R(1-T-2T^2)+R^2}{(1-R)(1-RT)},&m\text{ odd}.
\end{cases}}
\tag{9}
\]

They are positive at both stated values of \(t\). A summable all-mode bound gives

\[
\delta_N\sum_{m\ge1}\frac{f_m^{\rm d}(-1)}m
\longrightarrow
\mathscr S(t)
=2\sum_{\substack{m\ge1\\m\text{ odd}}}\frac{1+t^m}{m^2}
\]
\[
\boxed{
\mathscr S(t)=\frac{\pi^2}{4}
+2\operatorname{Li}_2(t)-\frac12\operatorname{Li}_2(t^2)>0.}
\tag{10}
\]

The complete positive integral has the matching upper bound from \(|\operatorname{Tr}U^m|\le N\). For the matching lower bound, Jensen's inequality uses independent eigenangles on an arc of width \(2\sqrt{\delta_N}\). Every fixed Fourier moment tends to one, and the same summable bound passes through the whole mode series. The Vandermonde and entropy cost disappears after multiplication by \(\delta_N/N^2\). Consequently

\[
\lim_N\frac{\delta_N}{N^2}\log I_N^{\rm d}(-1)
=\mathscr S(t).
\tag{11}
\]

This is a full marked-index asymptotic, including the high-mode tail. It is not inferred from one mode or one selected gauge packet.

The completed original width trace is smaller. Its marked physical-mode budget is at most

\[
\sum_m\frac{[\operatorname{Re}(f_m^{\rm o}(-1)-1)]_+}{m}
\le\frac{t(3+t)}{(1-t)^3}\delta_N.
\]

The complete Haar estimate and the exact prefactors therefore give

\[
\frac{\delta_N}{N^2}\log\mathcal T_N^{\rm width}(-1)\to0,
\qquad
\frac{\delta_N}{N^2}\log\mathcal T_N^{\rm row}(-1)\to\mathscr S(t).
\tag{12}
\]

Combining the signed traces before taking a modulus proves

\[
\boxed{
\mathcal D_N(-1)
=-\mathcal T_N^{\rm row}(-1)
\left[1+O\!\left(e^{-(\mathscr S(t)-o(1))N^2/\delta_N}\right)\right].}
\tag{13}
\]

Thus the entire wall current is eventually negative on this auxiliary real source. In (4)'s marked version, it cancels the complete dual contribution with the relative accuracy in (13), leaving the smaller completed original marked integral.

At these real parameters both complete traces have nonnegative homogeneous coefficients after the replacement \(\sigma\mapsto-\sigma\). Their disk maxima are therefore bounded by their values at \(-1\). Together with the signed lower value (13), this yields the exact maximum theorem

\[
\boxed{
\lim_N\frac{\delta_N}{N^2}
\log\left(1+\sup_{|\sigma|\le1}|\mathcal D_N(\sigma)|\right)
=\mathscr S(t).}
\tag{14}
\]

In contrast, \(\mathcal D_N(0)=0\), and the actual physical endpoint (6) satisfies

\[
\lim_N\frac1{N^2}\log(1+|\mathcal D_N(1)|)=0.
\tag{15}
\]

The completed disk grows on the scale \(N^2\log N\), even though its origin and physical reference endpoint are controlled. A subquadratic or fixed-quadratic full-disk continuation bound is therefore false at both small transverse radii. This does not exclude a thinner signed domain avoiding the auxiliary growth, or an estimate specific to the unstable quarter-root phase.

## A physical positive-pressure wall witness

There is also an evaluated wall statement at a genuine physical source. This uses the inherited complete pointwise amplitude already recorded in [finite-density-signed-current.md](finite-density-signed-current.md), equations (11)–(16), at its stated sufficiently-large-density restriction. That amplitude is an input; no old proof or numerical certificate is rerun.

Choose a fixed sufficiently large even integer \(s\) allowed by that input, and set

\[
d=3s-1,\qquad
\beta_s=\frac{\pi}{\sqrt{(s+1)(3s-1)}},\qquad
k=\frac{3s-2}{2},
\]
\[
\zeta=\exp\left[-\frac{2\pi i(s-1)}d\right],
\qquad p_s=e^{-\beta_s+i\pi/d},
\]
\[
x_N=r_N\zeta,\qquad
u=v=\zeta^kp_s,\qquad p=p_s,\qquad q=r_Np_s.
\tag{16}
\]

The relation \(2k+1=d\) makes the physical balance exact. This is a point of the same \(q=rp\) family, now with a different fixed transverse radius \(t_s=e^{-\beta_s}\).

The recorded original full-index amplitude supplies

\[
\lim_N\frac1{N^2}\log|I_N^{\rm o}|=\mathscr P_s,
\qquad
\boxed{
\mathscr P_s=
\frac{\pi(s-1)^2(s+1)}{2\sqrt{(s+1)(3s-1)}}>0.}
\tag{17}
\]

The all-mode dual estimate (5) applies to every fixed \(t_s<1\), and the exact prefactors remain subquadratic. Equation (4) now proves the quantitative result for the complete physical wall current:

\[
\boxed{
\lim_N\frac1{N^2}\log|\mathcal D_N|=\mathscr P_s,
\qquad
\limsup_N\frac1{N^2}
\log\left|\frac{F_N^{\rm o}\mathcal D_N}{I_N^{\rm o}}-1\right|
\le-\mathscr P_s.}
\tag{18}
\]

Every endpoint, corner, wall tail, and determinant return in (3) is included. The ordinary dual reference has zero pressure; it cannot replace this physical wall contribution at subquadratic cost. This is a new consequence for the wall comparison of an inherited amplitude, rather than a new equality density or a new pointwise index theorem.

The exact affine wall evolution quantifies the obstruction. Define

\[
\mathcal L_N(w)=E_N+wF_N^{\rm o}\mathcal D_N.
\tag{19}
\]

Its endpoints are the completed dual reference and the original physical index. For any fixed \(c\ge0\) and any phases \(\theta_N\), take
\(w_N=e^{-cN^2+i\theta_N}\). The two completed contributions in (19), with (17)–(18), give

\[
\boxed{
\lim_N\frac1{N^2}\log(1+|\mathcal L_N(w_N)|)
=\max\{\mathscr P_s-c,0\}.}
\tag{20}
\]

The result is uniform in \(\theta_N\). When \(c<\mathscr P_s\), the wall term dominates the zero-pressure reference. When \(c\ge\mathscr P_s\), both have zero added-one upper rate. Thus any wall weight with only subquadratic logarithmic suppression still retains the positive physical rate on this witness. A general radius-uniform subquadratic wall-transfer bound is impossible.

The witness does not occur at \(t=1/4\) or \(2/9\). Equation (20) leaves a source-dependent small-radius argument open and does not refute the universal entropy proposition.

## Exact interface and remaining target

The scalar-reference source \(h_m\) and the present actual-\(p\) source satisfy

\[
H_m=p^m+(1-p^m)h_m.
\tag{21}
\]

Accordingly, the periodic route's odd-source marker has
\(H_m^{(\lambda)}=p^m+\lambda(H_m-p^m)\) on odd modes, with even modes unchanged. It is different from the degree marker (7). The disk obstruction (14) is not automatically an obstruction on that route's thinner marker domain.

After full canonical extraction and the complete field average, both routes recover the original index and may be compared through (4). No individual periodic return order is identified with a Macdonald wall piece. Likewise, a separately projected root-normal determinant or contact current has no proved compatibility with this wall projection. The full source map (21) does not remove that missing projection identity.

The new quantitative results are the completed small-radius marker asymptotics (13)–(15), the physical wall rate (18), and the exact affine transition (20). They show where uniform wall-removal or full-disk continuation loses necessary signed contributions. No actual subgravity estimate for the completed \(\mathcal D_N\) at the unstable quarter-root point, no new original coefficient equality region, and no interior counterexample are obtained.

The finite walls, both tails, endpoint, corners, and determinant return remain the relevant pressure carrier. No positive trace norm, unsupported elliptic-cycle comparison, numerical scan, independent review, shared-report edit, or commit was used.
