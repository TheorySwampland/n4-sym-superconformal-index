# Macroscopic collision assembly and derived punctual entropy

Date: 2026-10-28. Twelfth analytic batch. The entry and eleventh continuation were read in full. Status: new complete signed sector estimates, awaiting independent review. The universal entropy proposition remains unresolved.

This batch evaluates two complete macroscopic collision objects at strict ordinary-core densities. The actual unlocalized gluing cone for a block of size \(m/N\to\theta\in(0,1)\) has the full intensive signed rate \(S(b)\), although its sum with the finite scalar-base extension of the rank-\(N\) complex has a strict upper gap. The complete derived joint-nilpotent scalar fibre of the retained reflected quotient plus deeper torsion also has coefficient witnesses of size \(N^{-3}e^{(N^2-1)S(b)}\) at every sufficiently large rank. All original current modes, ordinary invariants, and Koszul Tor groups remain.

The companion [macroscopic block descent](macroscopic-block-descent.md) derives the unlocalized assembly and its coefficient cancellation. The companion [derived residual asymptotic](derived-residual-asymptotic.md) evaluates the full rank-growing moment-incidence complex on the saved internal divisor residual. The present note proves the joint scalar specialization and connects it to the complete gluing cone. These are new sector estimates in an inherited ordinary-core region, not a new original-index equality region or a separate entropy evaluation of the reflected and torsion summands.

## Strict ordinary-core input

Use the original four independent fugacities
\[
X=(x_1,x_2,x_3,p),\qquad q=x_1x_2x_3/p,
\qquad n=N^2,\qquad L=N^2-1.
\tag{1}
\]
Choose a sufficiently small fixed \(\beta>0\) and a fixed
\[
b=\beta(\eta,1-\eta/2,1-\eta/2,1),
\qquad 0<\eta<2/3,
\tag{2}
\]
inside a compact strict subinterval of the inherited ordinary-core tube. Every scalar radius is strictly less than one. The source [quantitative core coefficient](../../n4-sym-index-dressed-entropy/work/quantitative-core-coefficient.md), equations (1)–(3), defines
\[
\begin{aligned}
w_*(b)&=(\theta_*(b)+ib)/(2\pi),\\
\mathcal F(w)&=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau},
\qquad \tau=\Delta_1+\Delta_2+\Delta_3-\sigma-1,\\
P(b)&=\operatorname{Re}\mathcal F(w_*(b)),\\
\alpha(b)&=-\nabla_bP(b),\qquad
S(b)=P(b)+b\cdot\alpha(b).
\end{aligned}
\tag{3}
\]
Take \(\beta\) small enough that the inherited two-chart amplitude theorem applies, \(P(b)>0\), and \(b\cdot\alpha(b)>0\). At either conjugate saddle the full original index is
\[
\mathcal I_N(e^{-b+i\vartheta})
=N e^{L\mathcal F((\vartheta+ib)/(2\pi))}
\bigl(1+r_N(\vartheta)\bigr),
\qquad
|r_N|\le\varepsilon_\beta+O_\beta(e^{-c_\beta N}).
\tag{4}
\]
Here \(\varepsilon_\beta=O(e^{-\gamma/\beta})\), the phase complement has a strict \(N^2\) gap, and the real part of the saddle Hessian is negative definite. The two adjacent candidate charges, differing by \(e_1\), avoid cancellation of the conjugate contributions. In particular,
\[
\max_{\substack{a=k_N,\ k_N+e_1\\
k_N=\operatorname{round}(L\alpha(b))}}
|c_N(a)|
\ge c_bN^{-3}e^{LS(b)}.
\tag{5}
\]
The same complete supporting torus gives
\[
|c_N(a)|\le \exp[LP(b)+b\cdot a+o(n)]
\tag{6}
\]
for every original four-charge coefficient. Equations (4)–(6), rather than a positive dimension count or a selected gauge saddle, are the inherited input.

For an explicit scale, write \(\sigma_\beta=\pi/(\sqrt3\beta)\). The pinned ordinary-core expansion recorded in the residual companion gives
\[
\alpha=(a,B,B,0),\qquad
2B=\sigma_\beta^3+O(\sigma_\beta^2),\qquad
a-B=O(\beta^{-1}),\qquad
S(b)=\frac{\pi\sqrt3}{2}\sigma_\beta^2+O(\sigma_\beta).
\tag{6a}
\]
Consequently
\[
S(b)=\frac{\pi^3}{2\sqrt3\,\beta^2}+O(\beta^{-1}),
\qquad
P(b)=\frac{\pi^3}{6\sqrt3\,\beta^2}+O(\beta^{-1}).
\tag{6b}
\]
The entropy estimates below concern a fixed sufficiently small \(\beta\); this auxiliary expansion is not exchanged with the rank limit.

## Bounded analytic insertion

Suppose \(F_N(X)\) has real coefficients, is uniformly bounded on a fixed complex neighborhood of the supporting torus, and converges there with its first two derivatives to \(F_\infty(X)\). Assume
\[
F_\infty(e^{-b+i\theta_*(b)})\ne0.
\tag{7}
\]
Then the full signed coefficient array of \(F_N\mathcal I_N\) obeys
\[
\boxed{
\max_{a=k_N,\ k_N+e_1}
|[X^a](F_N\mathcal I_N)|
\ge c_{b,F}N^{-3}e^{LS(b)}.}
\tag{8}
\]
Its original local upper and lower rates at \(\alpha(b)\) are both \(S(b)\).

Insert \(F_N\) in the complete coefficient contour used for (5). On the Gaussian scale \(\vartheta-\theta_*=O(N^{-1})\), its ratio to its nonzero saddle value converges uniformly to one. The local leading term is the old nonzero complex Gaussian multiplied by \(F_\infty(X_*)\). The source error in (4) is multiplied by the same local factor, so its relative error remains \(O(\varepsilon_\beta)\); a small value of \(F_\infty(X_*)\) at fixed \(\beta\) causes no loss of relative control. Outside the saddle neighborhoods, uniform boundedness of \(F_N\) preserves the strict phase gap.

The conjugate chart is still the complex conjugate because \(F_N\) has real coefficients. Its only new effect is a fixed phase shift \(\arg F_\infty(X_*)\). Passing from \(k_N\) to \(k_N+e_1\) changes the phase by the same \(\theta_{*,1}\) as before. Therefore
\[
\max\{|\cos\phi|,|\cos(\phi-\theta_{*,1})|\}
\ge\left(\frac{1-|\cos\theta_{*,1}|}{2}\right)^{1/2}
\tag{9}
\]
supplies the same positive cancellation margin. A smaller fixed \(\beta\) makes the inherited amplitude error smaller than that margin. This proves (8) through all sufficiently large ranks. The supporting-torus upper estimate proves the matching local upper rate.

The complete Gaussian coefficient norm also satisfies
\[
S(b)\le
\liminf_NG^{F\mathcal I}_{N,\kappa}(\alpha(b))
\le
\limsup_NG^{F\mathcal I}_{N,\kappa}(\alpha(b))
\le S(b)+\frac{|b|^2}{4\kappa}.
\tag{10}
\]
For the upper bound, use the coefficient estimate from the same torus and complete the square in all four charge variables. The entire lattice Gaussian has only a polynomial prefactor. The lower bound uses (8), whose charge displacement is bounded. Thus the strong-localization Gaussian rate is \(S(b)\), with no charge-tail cutoff.

## Complete joint-nilpotent scalar fibre

Write \(\Phi_i=X_i(0)\) for the three scalar zero modes. Let
\[
P_{r,i}=\operatorname{Tr}\Phi_i^r,
\qquad 2\le r\le N,\quad 1\le i\le3,
\qquad
\mathsf C_N(X)=\prod_{i=1}^3\prod_{r=2}^N(1-x_i^r).
\tag{11}
\]
These are actual closed invariant multiplications on the complete original complex and on the actual cokernel modules. Introduce \(3(N-1)\) odd Koszul variables \(\epsilon_{r,i}\) of the same four charge as \(P_{r,i}\), with
\[
d_{\rm Kos}\epsilon_{r,i}=P_{r,i}.
\tag{12}
\]
The finite total complex retains every Koszul degree. Its completed Euler series is multiplication by \(\mathsf C_N\), whether or not its higher homology vanishes.

On the original cochains, the three scalar polynomial rings are independent. Each Casimir family is a regular sequence in its own scalar ring, by the argument in [proper nilpotent resolution](centralizer-orbit-resolution.md), equations (3)–(5). Their combined sequence is therefore regular on the full cochain scalar ring. Exactness of ordinary reductive invariants gives the actual model
\[
\left(C_N\otimes\Lambda(\epsilon_{r,i}),Q+d_{\rm Kos}\right)
\simeq
\left(\mathbb C[\mathcal N_N^3]\otimes\mathscr E_N,Q\right)^{SL_N}.
\tag{13}
\]
Here \(\mathscr E_N\) retains every nonscalar-zero-mode generator, both derivative jets, and the original differential. Equation (13) does not replace the cohomology by a reduced commuting variety. In particular, taking the derived specialization of \(H_Q(C_N)\) can have higher Tor groups, which remain in (12).

At the strict torus,
\[
\mathsf C_N(X)\longrightarrow
\mathsf C_\infty(X)
=\prod_{i=1}^3\prod_{r=2}^{\infty}(1-x_i^r).
\tag{14}
\]
The convergence holds with every fixed number of derivatives on a slightly larger closed polydisc with \(|x_i|<1\). Both the limiting product and every finite product are nonzero there. Uniform upper and lower modulus bounds follow from
\[
0<\prod_{i=1}^3\prod_{r=2}^{\infty}(1-\rho_i^r)
\le|\mathsf C_N(X)|
\le\prod_{i=1}^3\prod_{r=2}^{\infty}(1+\rho_i^r)<\infty
\tag{15}
\]
when \(|x_i|\le\rho_i<1\). The insertion theorem proves
\[
\boxed{
s_-^{\mathsf C\mathcal I}(\alpha(b))
=s_+^{\mathsf C\mathcal I}(\alpha(b))
=S(b),}
\tag{16}
\]
together with the all-rank bounded-displacement witness (8) and the complete Gaussian bounds (10).

All three scalar characteristic polynomials are now \(z^N\). On the scalar commuting support, Newton identities force every scalar joint point to be \((0,0,0)\), with total multiplicity \(N\). This is a macroscopic punctual scalar fibre, with all Jordan types and all derived thickness retained. A large eigenvalue collision is not identified with one Jordan block.

## Retained reflected quotient and deep torsion

Use the actual module complex
\[
\mathscr C_N=\mathscr B_N/\mathsf D_1\mathscr B_N,
\qquad
\mathscr T_N=\operatorname{tors}_{R_N}\mathscr C_N,
\qquad
\mathscr U_N=\mathscr C_N/\mathscr T_N,
\qquad R_N=\mathbb C[P_{2,1},\ldots,P_{N,1}].
\tag{17}
\]
The full principal-slice cochains are used before ordinary invariants; no fixed-stabilizer or contracted-invariant substitution occurs. For any \(M_N=o(N)\), define the actual parity-graded module
\[
\mathsf M^{\rm ret}_{N,M}
=x_1^{-1}\left(
H_Q(\mathscr U_N)
\oplus
\Gamma_{Z_{N,>M}}H_Q(\mathscr T_N)
\right),
\qquad
\operatorname{sch}\mathsf M^{\rm ret}_{N,M}
=\mathcal R_{N,M}.
\tag{18}
\]
The first summand has the reflected scalar-reference Euler series; it is not assigned a separate rate. The second is actual \(Q\)-torsion cohomology supported where the first scalar has a root of multiplicity greater than \(M\), with every thickness. Both summands are modules for the closed original invariant classes. All \(P_{r,i}\) act on (18), and multiplication by \(P_{r,2}\) or \(P_{r,3}\) preserves the indicated \(R_N\)-support.

The completed identity in [growing collision torsion](growing-collision-torsion.md), equations (32)–(36), is
\[
\mathcal I_N-\mathcal R_{N,M}
=\mathcal E_N^{(1)}+x_1^{-1}v_{N,M}.
\tag{19}
\]
The complete coefficient error and complete Gaussian error on the right have zero \(N^2\) rate, uniformly when the intensive center ranges over a fixed compact set. For the image term this uniformity follows directly from the linear center dependence in that note's bounds (17)–(19); for \(\mathcal E_N^{(1)}\) it is explicit in [single-cokernel descent](gauss-law-correction-entropy.md), equation (17).

Apply the finite Koszul functor (12) to the actual module (18), without deleting any homology group:
\[
\mathsf F^{\rm ret}_{N,M}
=\left(
\mathsf M^{\rm ret}_{N,M}\otimes\Lambda(\epsilon_{r,i}),
d_{\rm Kos}
\right).
\tag{20}
\]
Every Koszul homology module is annihilated by every \(P_{r,i}\), and
\[
\operatorname{sch}H(\mathsf F^{\rm ret}_{N,M})
=\mathsf C_N\mathcal R_{N,M}.
\tag{21}
\]
No quasi-isomorphism between (20) and the original specialization (13) is asserted. The comparison is the following complete Euler-error estimate.

Before combining equal weights, \(\mathsf C_N\) has \(2^{3(N-1)}\) exterior monomials, and its shifts obey
\[
0\le\nu_i\le d_N:=\frac{N(N+1)}2-1
\quad(i=1,2,3),\qquad \nu_4=0.
\tag{22}
\]
Every translated center \(\alpha-\nu/n\) lies in a fixed compact box. Multiplying (19) by \(\mathsf C_N\), then using the uniform zero-rate estimates and
\[
\sum_\nu|[\mathsf C_N]_\nu|\le2^{3(N-1)}=e^{o(n)},
\tag{23}
\]
proves zero original local error at every fixed center. For the complete Gaussian, apply the norm triangle inequality to each translated array; its center is exactly \(\alpha-\nu/n\). The same compact-uniform estimate proves zero Gaussian error at every fixed \(\kappa>0\), without truncating the original coefficient tail.

Combining this with (8), (16), and (21) gives
\[
\boxed{
\begin{gathered}
s_-^{\mathsf F^{\rm ret}}(\alpha(b))
=s_+^{\mathsf F^{\rm ret}}(\alpha(b))
=S(b),\\
\max_{a=k_N,\ k_N+e_1}
\left|[X^a]\operatorname{sch}H(\mathsf F^{\rm ret}_{N,M})\right|
\ge c_b'N^{-3}e^{LS(b)}
\end{gathered}}
\tag{24}
\]
for all sufficiently large \(N\). Its complete Gaussian obeys (10) as well. The lower estimate subtracts only \(e^{o(n)}\) from a positive exponential witness.

Thus the reflected quotient together with macroscopic-collision torsion has an evaluated complete derived punctual sector. This does not determine which summand supplies its coefficient or bound their cancellation away from the inherited ordinary-core densities. The specialization forces \(g=P_{2,1}=0\), so it cannot be interpreted as keeping the \(gD\)-regular paired component from the divisor construction.

## Complete macroscopic gluing cone

The block companion constructs an unlocalized polynomial restriction for
\[
\lambda=(m,1^{N-m}),\qquad m/N\longrightarrow\theta\in(0,1).
\tag{25}
\]
Let \(R_\lambda\) be the scalar factor-coefficient base and \(C_\lambda\) the full ordinary-invariant block complex, including its complete abelian spectator currents. Define the actual cone
\[
\mathsf G_{N,m}
=\operatorname{Cone}\left(
R_\lambda\otimes_{R_N}C_N\longrightarrow C_\lambda
\right).
\tag{26}
\]
The base is finite free, with relative Hilbert polynomial
\[
K_{N,m}(x_1)
=\prod_{j=m+1}^N(1+x_1+\cdots+x_1^{j-1}).
\tag{27}
\]
The restriction is polynomial before any off-block contraction. Its cone becomes \(Q\)-acyclic only after inverting the full cross-resultant; the unlocalized cone retains every boundary thickness and every current mode.

Its exact signed assembly is
\[
\boxed{
\mathcal I_m\,\operatorname{PE}[f]^{N-m}
=K_{N,m}(x_1)\mathcal I_N
+\operatorname{sch}H_Q(\mathsf G_{N,m}).}
\tag{28}
\]
At the fixed core phase \(X_*\), the left side has pressure \(\theta^2P(b)\), whereas both complete terms on the right have pressure \(P(b)\). Their relative cancellation has the evaluated positive gap
\[
(1-\theta^2)P(b).
\tag{29}
\]
At the intensive coefficient density \(\alpha(b)\), the companion proves
\[
\boxed{
s_-^{\mathsf G}(\alpha(b))
=s_+^{\mathsf G}(\alpha(b))
=S(b),}
\tag{30}
\]
while the entire left side of (28) has upper local rate at most
\[
b\cdot\alpha(b)+\theta^2P(b)
=S(b)-(1-\theta^2)P(b).
\tag{31}
\]
The coefficient proof uses the exact inverse \(K_{N,m}^{-1}\), whose prefix coefficient norm is \(e^{o(n)}\), and the positive strict scalar radius to suppress macroscopic charge translations. It does not assume noncancellation of a rank-\(m\) embedding.

The companion states an equal-electric representative. Its proof uses precisely (4)–(6), \(b_1>0\), and positivity of the right side of (31), so the same proof applies at (2). In particular the evaluated gap is
\[
(1-\theta^2)P(b)
=\frac{(1-\theta^2)\pi^3}{6\sqrt3\,\beta^2}
+O_\theta(\beta^{-1}).
\tag{31a}
\]
The block-assembly cone is not the canonical single-operator torsion: before scalar specialization its boundary can include a spectator meeting just one eigenvalue of the large block. For the actual torsion, the companion retains a different complete gluing cone. Its available denominator-cleared comparison at transverse degree \(D\) shifts the source by \(x_1^{d_{N,m}D}\), where \(d_{N,m}=\deg K_{N,m}=\Theta(N^2)\). If \(D\asymp N^2\), this is a positive scalar cost of order \(N^4\); the source's possible negative scalar depth is only \(O(ND)\). Thus this comparison gives no quadratic-charge lower embedding. Its gluing correction cannot be omitted, and no torsion rate is inferred from this obstruction.

The same result survives the complete joint scalar specialization. Apply (12) to every term of the cone triangle (26). This retains every derived endpoint and gives the exact Euler identity
\[
\mathsf C_N\mathcal I_m\,\operatorname{PE}[f]^{N-m}
=K_{N,m}\mathsf C_N\mathcal I_N
+\mathsf C_N\operatorname{sch}H_Q(\mathsf G_{N,m}).
\tag{32}
\]
The first term retains the upper cap (31), since \(\mathsf C_N\) is bounded on the supporting torus. The inverse-\(K\) argument applied to (8) proves that the second term has local rate \(S(b)\). Hence the complete derived punctual gluing cone satisfies
\[
\boxed{
s_-^{\operatorname{Kos}_{P}(\mathsf G)}(\alpha(b))
=s_+^{\operatorname{Kos}_{P}(\mathsf G)}(\alpha(b))
=S(b).}
\tag{33}
\]
This is an evaluated macroscopic collision complex at the joint scalar origin, with all gluing and Tor terms present. The equality concerns its full signed Euler array, not one Jordan type, one cohomological degree, or an unsigned nilpotent variety.

## Derived divisor residual and remaining limitation

The [derived residual companion](derived-residual-asymptotic.md) starts from the saved actual module \(K=\ker\delta\) and its complete derived \(E_2=\operatorname{Tr}(X^2Y)\) quotient. It applies every remaining moment
\[
E_k=\operatorname{Tr}(X^kY),\qquad 1\le k\le N-1,\quad k\ne2,
\tag{34}
\]
retaining all Koszul Tor groups and the exact transgression error. The full simultaneous complex on \(K\) and the iterated complex on the internal residual \(\mathcal T^{\rm int}\oplus\mathcal R^{\rm int}\) have the same completed Euler array; no spectral-sequence degeneration or quasi-isomorphism is assumed. The previously proved paired component still has zero Euler after the finite free Koszul functor.

At suitable strict unequal ordinary-core points (2), the complete residual incidence sector has local rate \(S(b)\) with all-rank coefficient witnesses. Its entire complementary Euler current also has rate \(S(b)\), after verifying the nonzero complementary saddle multiplier. This evaluates a complete residual sector after the actual transgression, rather than inferring an intensive contribution from nonemptiness or a localized \(gD\)-regular calculation.

The new estimates use the inherited ordinary-core amplitude region. They do not evaluate the retained signed array at the benchmark \((5,3,3,0)\), the small target \((1,544/3375,544/3375,0)\), or arbitrary dressed densities. Simple-double torsion vanishing still does not extend to disjoint double clusters: the exact two-block obstruction remains in [cokernel torsion asymptotic](cokernel-torsion-asymptotic.md). No nilpotent thickness, scalar pole degree, or boundary descent defect has been removed to obtain (24), (30), or (33).
