# A decorated thermal Ward hierarchy

Date: 2026-10-25. Batch 40, starting from baseline 60401a4. The thermal Ward telescope remains exact with an arbitrary generic rational multiplicative spectral insertion retained. Its kernel includes the full edge ratio \(\phi(px)/\phi(x)\), and every additional kernel pole is included in the residue sum. For a product of \(r\) rational spectral currents, an exact cancellation reduces the kernel degree to at most \(3r+1\). The identity therefore closes a finite residue hierarchy in the class of multiplicative spectral sources.

At a generic antipodal point, every terminal multiplicative trace has the proved rank-two block factorization. This gives an exact difference-of-powers residue formula for the decorated one-box trace. It does not identify that trace with a higher physical power \(X_1^k\). The [second-marked bridge](macdonald-second-marked-bridge-40.md) records the additional interfering-path contribution already needed for \(X_1^2\). No uniform estimate for the growing residue hierarchy or the prescribed quadratic-degree filters is claimed here.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the [first-marked Ward proof](macdonald-first-marked-ward-factorization-39.md), its multiplicative-insertion corollary, and the original [coefficient question](../input/81-n4-sym-index-dressed-entropy.md). The [exact check](macdonald-decorated-ward-check-40.py) and [output](macdonald-decorated-ward-check-40.json) verify the decorated edge identity, the complete finite thermal pairing, and the sum of all auxiliary residues for one and two current factors. The deductions below await independent review.

## Decorated trace and its exact edge ratio

For a partition \(\nu\) of length at most \(N\), use

\[
x_i=p^{\nu_i}t^{N-i},\qquad
Q_\nu(z)=\prod_{i=1}^N(z-x_i),\qquad
G_\nu(z)=\frac{Q_\nu(tz)Q_\nu(pz/t)}
{Q_\nu(z)Q_\nu(pz)}.
\tag{1}
\]

Write

\[
\rho(x)=\frac{1-tx}{1-px},\qquad
\chi_1=\frac{1-p}{1-t},\qquad
c(p,t)=\frac{t(p-1)}{(t-1)(p-t)}.
\tag{2}
\]

The complete one-box current is

\[
W_N(\nu)=
\sum_i\prod_{j\ne i}
\frac{(1-tx_i/x_j)(1-(p/t)x_i/x_j)}
{(1-x_i/x_j)(1-px_i/x_j)}
=c(p,t)\sum_{z=x_i}\operatorname{Res}\frac{G_\nu(z)}z\,dz.
\tag{3}
\]

Let \(\phi\) be a rational function, generically finite and nonzero on every relevant content, with finite nonzero values at zero and infinity. Define

\[
\Phi_\nu=\prod_{i=1}^N\phi(x_i),
\]

\[
\begin{aligned}
\mathscr Z_N[\phi]
&=H_N\sum_\nu u^{|\nu|}R_{N,\nu}\Phi_\nu,\\
\mathscr D_N[\phi]
&=H_N\sum_\nu u^{|\nu|}R_{N,\nu}\Phi_\nu W_N(\nu).
\end{aligned}
\tag{4}
\]

The functions \(H_N\) and \(R_{N,\nu}\) are the same complete Macdonald normalization and finite norm ratio as in batch 39. Thus \(\mathscr Z_N[1]\) is the face index and \(\mathscr D_N[1]\) is its physical \(X_1\) moment. For nonconstant \(\phi\), (4) is a spectral decoration of that one-box trace.

For an allowed addition \(\kappa=\nu+e_i\), the complete decorated weight has ratio

\[
\frac{u^{|\kappa|}R_{N,\kappa}\Phi_\kappa}
{u^{|\nu|}R_{N,\nu}\Phi_\nu}
=u\,\rho(x_i)\,q_\phi(x_i),
\qquad
q_\phi(x)=\frac{\phi(px)}{\phi(x)}.
\tag{5}
\]

Accordingly, the thermal kernel is

\[
\boxed{
K_\phi(z)=\frac1{1-u\rho(z)q_\phi(z)}.
}
\tag{6}
\]

If \(\phi=P/Q\), a polynomial form is

\[
K_\phi(z)=
\frac{(1-pz)P(z)Q(pz)}
{(1-pz)P(z)Q(pz)-u(1-tz)P(pz)Q(z)}.
\tag{7}
\]

Common factors must be canceled before assigning poles. Zeros and poles of \(\phi\) are therefore not automatically separate poles of the completed kernel. Formula (7), after reduction, includes their full effect.

## Thermal pairing and boundary

The opposite-residue identity for an edge is unchanged:

\[
\operatorname{Res}_{z=x_i}G_\kappa(z)\frac{dz}z
=-\operatorname{Res}_{z=x_i}G_\nu(z)\frac{dz}z.
\tag{8}
\]

Combining the two decorated weights with \(K_\phi\) multiplies the residue by

\[
K_\phi(x_i)\bigl(1-u\rho(x_i)q_\phi(x_i)\bigr)=1.
\tag{9}
\]

Thus the thermal sum again turns both root sets into precisely the original decorated one-box current.

At generic \(\phi\), all boundary terms are retained exactly as in the first-marked proof. A forbidden removal has a zero in \(Q_\nu(pz/t)\), and a forbidden addition has a zero in \(Q_\nu(tz)\). The unmatched bottom zero-row pole is at \(z=1/p\), where (7) has a zero provided \(\phi(1)\) and \(\phi(1/p)\) are generic. If these conditions degenerate, the identity is continued meromorphically from the generic case; a new residue is not discarded by setting a factor separately to zero.

For a coefficientwise proof, first keep the external parameters of \(\phi\) independent of \(u\), and truncate at \(|\nu|\le M\). At an unpaired top edge, \(K_\phi(x_i)-1=O(u)\), so the error is \(O(u^{M+1})\). The ordinary finite rational residue theorem then applies, and \(M\to\infty\) proves the identity coefficientwise. Source-dependent external parameters may subsequently be substituted in the meromorphic identity. Their possible negative source degrees must be retained; the original \(O(u^{M+1})\) assertion is not silently reused after a singular substitution.

## Every auxiliary residue

Let \(\mathcal P_\phi\) be the set of finite nonzero poles of the **reduced** kernel \(K_\phi\). Since \(q_\phi(0)=q_\phi(\infty)=1\),

\[
K_\phi(0)=\frac1{1-u},\qquad
K_\phi(\infty)=\frac p{p-ut}.
\tag{10}
\]

For generic simple poles, set

\[
\kappa_\zeta=\operatorname{Res}_{z=\zeta}
K_\phi(z)\frac{dz}z.
\tag{11}
\]

The residue theorem for \(K_\phi(z)/z\) gives

\[
\sum_{\zeta\in\mathcal P_\phi}\kappa_\zeta
=\frac p{p-ut}-\frac1{1-u}.
\tag{12}
\]

Define the elementary row factor

\[
g_\zeta(x)=
\frac{(t\zeta-x)(p\zeta/t-x)}
{(\zeta-x)(p\zeta-x)},
\qquad
G_\nu(\zeta)=\prod_i g_\zeta(x_i).
\tag{13}
\]

Applying the residue theorem to \(K_\phi(z)G_\nu(z)/z\), performing the thermal pairing, and using \(c/\chi_1=t/(p-t)\) proves

\[
\boxed{
\frac{\mathscr D_N[\phi]}{\chi_1}
=\frac{t}{p-t}
\sum_{\zeta\in\mathcal P_\phi}
\kappa_\zeta
\left(\mathscr Z_N[\phi]-\mathscr Z_N[\phi g_\zeta]\right).
}
\tag{14}
\]

Every pole of the reduced kernel is summed in (14). No distinguished algebraic root is selected. Although individual roots can be algebraic functions of the parameters, their complete residue sum is rational in the coefficients of (7).

For multiple poles, the exact formulation is

\[
\boxed{
\frac{\mathscr D_N[\phi]}{\chi_1}
=\frac{t}{p-t}
\sum_{\zeta\in\mathcal P_\phi}
\operatorname{Res}_{z=\zeta}
\frac{K_\phi(z)}z
\left(\mathscr Z_N[\phi]-\mathscr Z_N[\phi g_z]\right)\,dz.
}
\tag{15}
\]

Higher residues retain the derivatives of the complete multiplicative trace. They are not replaced by its value at a coalesced root. Locally one may equivalently use small contours around the kernel-pole clusters, avoiding the content poles; all statements first hold where these sets are separated and then continue meromorphically.

For \(\phi=1\), the only kernel pole is \(z_*=(1-u)/(p-ut)\). Formula (14) reduces exactly to the batch-39 Ward identity.

## Cubic exchange and finite closure

For one current factor, an adjacent zero-pole cancellation gives

\[
\boxed{
\frac{g_\zeta(pz)}{g_\zeta(z)}
=
\frac{(pz-t\zeta)(z-\zeta/t)(z-p\zeta)}
{(pz-\zeta)(z-t\zeta)(z-p\zeta/t)}.
}
\tag{16}
\]

In particular the edge ratio has degree three in both numerator and denominator. The fourth apparent factor from the two quadratic functions cancels identically.

If

\[
\phi(x)=\prod_{\alpha=1}^r g_{\zeta_\alpha}(x),
\]

write

\[
\begin{aligned}
A_r(z)&=\prod_{\alpha=1}^r
(pz-t\zeta_\alpha)(z-\zeta_\alpha/t)(z-p\zeta_\alpha),\\
B_r(z)&=\prod_{\alpha=1}^r
(pz-\zeta_\alpha)(z-t\zeta_\alpha)(z-p\zeta_\alpha/t).
\end{aligned}
\tag{17}
\]

Then

\[
\boxed{
K_\phi(z)=
\frac{(1-pz)B_r(z)}
{(1-pz)B_r(z)-u(1-tz)A_r(z)}.
}
\tag{18}
\]

Its reduced denominator has degree at most \(3r+1\), and has that degree for generic parameters. Thus (14) maps a decorated one-box trace with \(r\) current factors to at most \(3r+1\) traces with \(r+1\) current factors, together with the original \(r\)-factor trace. Formula (15) handles the confluent cases as finite jets of the same class.

Including the branch retaining the old multiplicative insertion, the number of possible value branches through \(k\) generic iterations starting at \(\phi=1\) is bounded by

\[
\prod_{r=0}^{k-1}(3r+2)
=3^k\frac{\Gamma(k+2/3)}{\Gamma(2/3)}.
\tag{19}
\]

This is a combinatorial closure statement. It does not bound the residue weights, whose individual formulas contain small root separations, nor the derivatives at confluent roots. Those quantities must be controlled after the full signed residue contraction. Equation (19) alone is not an estimate for a physical source norm.

## Highest antipodal factorization

Fix \(t_0=-p^{-a}\), \(h=1-p^{2a}t^2\), and \(N=2m\). Let \(\mathscr B_a[\phi]\) be the finite rank-two block

\[
\mathscr B_a[\phi]
=\sum_{0\le w\le v\le2a}
\omega_a(v,w;p)\,u^{v+w}
\phi(-p^{v-a})\phi(p^w),
\tag{20}
\]

\[
\omega_a(v,w;p)=
\frac{p^{2a(a+1)}}{1+p^a}
\frac{(-1)^v p^{v(v-4a-1)/2}(-p^{-a};p)_w}
{(p;p)_{2a-v}(p;p)_w(-p^{1-a};p)_v}.
\tag{21}
\]

All \(\phi\) values in (20) are taken at \(t=t_0\). For generic external parameters where these factors and their nearby row tails are bounded, the completed multiplicative factorization is

\[
\operatorname{Top}_{2m}\mathscr Z_{2m}[\phi]
=\frac{u^{2am(m-1)}}{m!}\,\mathscr B_a[\phi]^m.
\tag{22}
\]

Assume in addition that the kernel poles in (15) remain separated from the limiting content set. Their small residue contours can then be chosen uniformly on a fixed-rank normal neighborhood. Dominated convergence and the same finite residue formula give

\[
\boxed{
\begin{aligned}
\operatorname{Top}_{2m}\frac{\mathscr D_{2m}[\phi]}{\chi_1}
={}&\frac{u^{2am(m-1)}}{m!}\frac{t_0}{p-t_0}\\
&\times\sum_{\zeta\in\mathcal P_\phi}
\operatorname{Res}_{z=\zeta}\frac{K_\phi(z)}z
\left(\mathscr B_a[\phi]^m-
\mathscr B_a[\phi g_z]^m\right)\,dz .
\end{aligned}
}
\tag{23}
\]

The kernel and its pole set on the right side are also evaluated at \(t=t_0\). The formula includes all root branches and confluent derivatives. It is an exact signed highest-current formula at generic parameters, followed by meromorphic continuation.

The separation qualification is substantive. A subsequent operation taking a residue at a fixed location such as \(z=1/p\), where content poles can collide with the normal wall, cannot automatically be passed through (22). That operation must be kept before the normal limit or justified by its own joint meromorphic argument. The generic multiplicative factorization is not a theorem about arbitrary singular spectral specializations.

## Physical mark and filter boundary

The left side of (14) is \(\mathscr D_N[\phi]\), a one-box trace with a diagonal multiplicative spectral weight. It is not the physical \(X_1^{r+1}\) moment merely because \(\phi\) has \(r\) current factors. Genuine repeated multiplication has interfering Pieri paths.

For example, if \(w_i(\nu)\) are the individual summands in \(W_N(\nu)\) and

\[
(\mathsf P f)(\nu)=\sum_iw_i(\nu)f(\nu+e_i),
\]

the exact second-marked kernel is

\[
V_N(\nu)=
(\mathsf P W_N)(\nu)+W_N(\nu)^2-\sum_iw_i(\nu)^2.
\tag{24}
\]

The last two terms are the mixed-path contribution. The [second-marked note](macdonald-second-marked-bridge-40.md) proves (24) with the finite norm retained and relates it to the actual finite Macdonald adjoint. Equation (24) identifies the missing bridge if one attempts to iterate only diagonal one-box weights.

The original polynomial filters remain unchanged. Their moments require the complete normal-ordered powers of \(X_1\), including the mixed paths, before the filter coefficients are contracted. No filter is pulled outside (4), and no bound for a quadratic-degree filter follows from the decorated hierarchy alone.

For \(SU(N)\), all physical coefficients retain the defining chamber \(|t|,|u|,|z|,|p|,|tuz/p|<1\), or its positive physical grading. The auxiliary \(U(N)\) spectral identity can be used in a physical \(SU(N)\) calculation only together with the complete abelian subtraction and \(X_1^{SU}=X_1^U-1\). A spectral decoration is not itself a physical abelian factor. No isolated exterior current is divided by an abelian value to obtain an original \(SU(N)\) coefficient estimate here.

The companion [actual marked-residue recursion](macdonald-marked-residue-recursion-40.md) now supplies the all-mark operator bridge, retaining the complete normal-ordered physical moments and original filters. Its finite marked-count reduction complements the spectral identities here; a uniform bound as the number of marks grows with rank remains unproved.
