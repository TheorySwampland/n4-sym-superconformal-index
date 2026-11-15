# String background valence bound

The free-matter part of a genus-zero Type-II vertex has an actual bound exponential in its valence, uniform over all disjoint local-coordinate disks, including NS/R matter sectors and real Euclidean target momenta. Hyperbolic boundary collars supply the required uniform coordinate margin on geometric string vertices. The corresponding Weil–Petersson volume growth is factorial, and the action normalization cancels that factorial even after any fixed number of source derivatives.

This does not yet bound the full Type-II vertex. There is a specific obstruction to extending the cubic proof by arbitrary PCO placement: an explicit noncoincident all-NS prescription makes the lowest output superghost covariance grow linearly with valence, crossing the positive auxiliary Gaussian contraction threshold despite a fixed stub. Thus ordinary separation and a fixed stub do not imply the required ghost norm. The result below identifies an all-valence matter estimate, a precise failed ghost estimate, and the remaining role of PCO and moduli integration. It does not assert that the integrated physical vertices diverge.

## Surface and norm

Let \(f_i:\mathbb D\to\widehat{\mathbb C}\), \(1\leq i\leq n\), be univalent local-coordinate maps with disjoint images. Smooth analytic boundaries suffice for the derivation; the final bounds follow by smaller-disk limits. A common stub replaces \(f_i(\xi)\) by \(f_i(q\xi)\), \(0<q<1\). All conformal primary Jacobians are included.

Use the normalized free-worldsheet conformal block, positive auxiliary matter oscillator norms, and real Euclidean momenta \(p_i\) satisfying \(\sum_i p_i=0\). Momentum-conservation delta functions, the string coupling, and a separately chosen overall CFT normalization are factored out. The oscillator weight counts the spacetime-boson oscillators and the nonnegative fermion conformal grade. Subtracting a fixed Ramond ground weight only weakens this positive weight; removing its primary Jacobian instead contributes a fixed factor per Ramond leg.

Define

\[
P(u)=\prod_{m\geq1}(1-u^{2m})^{-1},
\qquad
\vartheta_\sigma(u)=\sum_{k\in\mathbb Z+\sigma}u^{k^2},
\qquad 0<u<1.
\tag{1}
\]

These are finite. The estimates below are uniform in \(n\) and in the shape and placement of the disks.

## Bosonic Grunsky estimate

For one chiral spacetime boson, the normalized Neumann coefficients are the double Taylor coefficients of

\[
K_{ij}(\xi,\eta)
=\frac{f_i'(\xi)f_j'(\eta)}
{(f_i(\xi)-f_j(\eta))^2}
-\frac{\delta_{ij}}{(\xi-\eta)^2},
\tag{2}
\]

with the usual \(1/\sqrt{mn}\) coefficient normalization. The full matrix, including every leg, satisfies

\[
\boxed{\|N\|\leq1.}
\tag{3}
\]

A short proof uses the unitary planar Beurling transform. Extend an antiholomorphic Bergman one-form from the disjoint union \(\bigcup_i f_i(\mathbb D)\) by zero to the plane, apply the transform, restrict back to that union, and pull back conformally. Extension and restriction are contractions; pullback is isometric. On the same disk the Beurling transform of an antiholomorphic Bergman form vanishes in the disk, which gives the diagonal subtraction in (2). The resulting operator is precisely the normalized matrix \(N\). The basic transform argument is developed in [Hedenmalm, *Planar Beurling transform and Grunsky inequalities*](https://afm.journal.fi/article/download/135248/83819/294453); the direct-sum Grunsky construction appears in [Radnell–Schippers–Staubach, arXiv:1705.01279](https://arxiv.org/html/1705.01279).

Let \(D_q e_{im}=q^m e_{im}\). Stubbing gives \(N_q=D_qND_q\), so

\[
\|N_q\|\leq q^2,\qquad
\|N_q\|_{\rm HS}^2\leq\frac{nq^4}{1-q^4}.
\tag{4}
\]

For the second inequality, the matrix \((|N_{ab}|^2)\) has row and column sums at most one by (3). Applying \(d_a^2d_b^2\leq(d_a^4+d_b^4)/2\) and summing gives \(\|D_qND_q\|_{\rm HS}^2\leq\operatorname{Tr}D_q^4\).

The squeezed Gaussian formula therefore gives

\[
\|V_{B,q}\|
\leq\exp\left[\frac{nq^4}{4(1-q^4)^2}\right].
\tag{5}
\]

The 20 chiral spacetime-boson copies of a closed Type-II string multiply the exponent by 20. This proves an exponential valence bound at zero target momentum without an \(n^2\) estimate of the individual cross blocks. An oscillator weight \(t>0\) replaces \(q\) by \(u=qe^t<1\).

## Charged energy estimate

A complementary argument controls real target momentum and the fermionic charge sectors. For a positive chiral scalar with neutral real charges \(Q_i\), the normalized Bargmann conformal block has the form

\[
F_Q(z)=\exp\left(c_Q+b_Q^Tz+\tfrac12z^TNz\right).
\tag{6}
\]

Its coefficients are read from

\[
h_{ij}(\xi,\eta)=
\begin{cases}
\log(f_i(\xi)-f_j(\eta)),&i\ne j,\\
\log\!\dfrac{f_i(\xi)-f_i(\eta)}{\xi-\eta},&i=j.
\end{cases}
\]

In particular

\[
N_{im,jn}=\sqrt{mn}\,[\xi^m\eta^n]h_{ij},
\quad
b_{im}=\sqrt m\sum_jQ_j[\xi^m\eta^0]h_{ij},
\quad
c_Q=\tfrac12\sum_{ij}Q_iQ_jh_{ij}(0,0).
\tag{7}
\]

Branch choices change phases, not absolute norms.

Choose a global coordinate whose infinity lies outside all closed coordinate disks. Push the real circle densities

\[
\left[
Q_i+2\operatorname{Re}
\sum_{m\geq1}\sqrt m\,\overline{z_{im}}e^{im\theta}
\right]\frac{d\theta}{2\pi}
\]

along \(f_i(e^{i\theta})\), obtaining a neutral signed measure \(\mu\). Its logarithmic energy is nonnegative:

\[
E(\mu)=-\iint\log|v-w|\,d\mu(v)d\mu(w)
=\frac1{2\pi}\int_{\mathbb C}|\nabla U|^2\,dA\geq0.
\tag{8}
\]

The decay of the potential at infinity uses neutrality. On a single circle, the Fourier expansion of \(-\log|e^{i\theta}-e^{i\phi}|\) gives exactly \(\sum_m|z_{im}|^2\). The regular and cross kernels in (7) give the remaining terms, yielding

\[
E(\mu)=\|z\|^2-2\log|F_Q(z)|.
\tag{9}
\]

Hence \(|F_Q(z)|^2\leq e^{\|z\|^2}\).

Stubbing multiplies the block by \(q^{\sum_iQ_i^2/2}\) and replaces \(z_{im}\) by \(q^mz_{im}\). Finite-dimensional Bargmann integration, followed by oscillator-cutoff removal, gives

\[
\boxed{
\|V_{Q,q}\|^2\leq q^{\sum_iQ_i^2}P(q)^n.
}
\tag{10}
\]

This argument proves a norm estimate for the exact free conformal block; it does not replace its coherent momentum dependence by a compact-momentum bound.

For the spacetime bosons take \(Q_i=\sqrt{\alpha'/2}\,p_i^\mu\) in each chirality. With an oscillator weight \(t\), the zero-mode stub factor stays at \(q\), while the oscillator argument uses \(u=qe^t\). Summing ten target coordinates and both chiralities gives

\[
\boxed{
\|e^{tN_X}V_{X,q}(p_i)\|
\leq q^{\frac{\alpha'}2\sum_i|p_i|^2}P(u)^{10n}.
}
\tag{11}
\]

No analogous positivity argument has been proved here for complex target momenta. A real-momentum Gaussian bound cannot be analytically continued as an absolute-value inequality.

## NS and Ramond matter

Pair two real fermions into one positive compact boson. Its Hilbert-space charge decomposition is

\[
\mathcal F_\sigma
=\bigoplus_{Q\in\mathbb Z+\sigma}\mathcal F_{\rm Heis}|Q\rangle,
\qquad
L_0=\tfrac12Q^2+\sum_{m\geq1}mN_m,
\tag{12}
\]

with \(\sigma=0\) for NS and \(\sigma=1/2\) for R. The free fermion and shifted-module correspondence is described in [Tuite–Zuevsky, arXiv:1308.2441, sections 3.3–3.4](https://arxiv.org/html/1308.2441). This is the positive matter correspondence; it is not superghost bosonization.

Apply (10) to each neutral charge assignment and sum orthogonal charge sectors. Dropping the neutrality restriction bounds one complex chiral fermion by

\[
\|V_{F,q}\|^2\leq P(q)^n\prod_i\vartheta_{\sigma_i}(q).
\tag{13}
\]

An odd incompatible number of Ramond insertions gives no neutral block. Poisson summation gives \(\vartheta_{1/2}(q)\leq\vartheta_0(q)\). The ten complex chiral copies in a closed Type-II string therefore satisfy

\[
\|e^{tL_0^{\rm fermion}}V_{\rm fermion,q}\|
\leq[P(u)\vartheta_0(u)]^{5n}.
\tag{14}
\]

For all-NS legs, the product identity \(P(u)\vartheta_0(u)=\prod_{m\geq1}(1+u^{2m-1})^2\) is an equivalent form. Counting oscillator grade above a Ramond ground state weakens the positive \(t\)-weight. If one also strips the stub's Ramond primary factor, its restoration costs at most a constant per Ramond leg, and does not change exponential valence growth.

Combining (11) and (14) proves the actual all-valence free-matter estimate

\[
\boxed{
\|e^{tN_{\rm matter}}V_{{\rm matter},q}(p_i)\|
\leq
q^{\frac{\alpha'}2\sum_i|p_i|^2}
\bigl[P(qe^t)^{15}\vartheta_0(qe^t)^5\bigr]^n,
\qquad qe^t<1.
}
\tag{15}
\]

At zero momentum, (5) sharpens the bosonic factor. GSO and level-matching restrictions only reduce these auxiliary sums.

A direct fermionic matrix contraction would not prove this result. For \(n=M^2\) disjoint unit disks centered at \(3(j+ik)\), the lowest NS matrix after stubbing is
\[
W_{(j,k),(l,m)}
=\frac{q}{3[(j-l)+i(k-m)]}.
\]
Square-shell counting for \(M=4K\) gives \(\|W\|_{\rm HS}^2\geq q^2nH_K/9\), so a geometry-independent \(O(n)\) Hilbert–Schmidt bound and a uniform operator contraction are false. The charge-energy argument retains the determinant information that this estimate loses.

## Hyperbolic coordinate margin

The bound applies to actual hyperbolic coordinate data without assuming an extra stub transformation. Fix the boundary length \(0<L\leq2\operatorname{arsinh}1\) in the Costello–Zwiebach construction. Its grafted cylinder coordinate extends through a disjoint hyperbolic boundary half-collar. The collar theorem in [arXiv:1909.00033, section 3.2](https://arxiv.org/html/1909.00033#S3.SS2) guarantees width

\[
\rho_c=\operatorname{arsinh}\frac1{\sinh(L/2)}.
\]

Use only the smaller width \(\rho_0=\rho_c/2\). In collar coordinates the metric is \(d\rho^2+L^2\cosh^2\rho\,d\theta^2\), with \(\theta\) of period one. Its conformal radial width is

\[
s_L=\frac{2\pi}{L}\int_0^{\rho_0}\frac{d\rho}{\cosh\rho}
=\frac{2\pi}{L}\arctan(\sinh\rho_0)>0.
\tag{16}
\]

Thus every original coordinate disk extends to radius \(e^{s_L}\), with the enlarged images still disjoint. Writing each original map as an enlarged map composed with \(q_L\xi\), where \(q_L=e^{-s_L}\), makes (15) applicable for every \(t<s_L\), uniformly in valence and moduli.

For example, \(q_L\approx0.0166610\) at \(L=1\), and \(q_L\approx0.2182114\) at \(L=2\operatorname{arsinh}1\). These are intrinsic coordinate margins, not an assertion that arbitrarily adding stubs leaves all higher string vertices unchanged.

## Moduli volume and factorial normalization

Let \(V_{0,n}(L,\ldots,L)\) be the Weil–Petersson volume of bordered genus-zero moduli space. Positivity and the usual intersection-number coefficient bound give

\[
V_{0,n}(L,\ldots,L)
\leq V_{0,n}(0)\left[\frac{\sinh(L/2)}{L/2}\right]^n.
\tag{17}
\]

This follows by bounding every normalized coefficient in the volume polynomial by its constant term and extending the finite sum to the product of sinh series. The polynomial and coefficient convention are given in [Hide–Thomas, arXiv:2312.11412, section 2.2](https://arxiv.org/html/2312.11412#S2.SS2). Their Theorem 2.4 records the Manin–Zograf asymptotic

\[
V_{0,n}(0)
=\frac{(2\pi^2)^{n-3}}{x_0^n}
n!(n+1)^{-7/2}[B_0+O(n^{-1})],
\quad
x_0=-\tfrac12j_0J_0'(j_0)>0.
\tag{18}
\]

The hyperbolic elementary vertex is a systolic subset, so its WP volume is no larger. Consequently, integrating the norm in (15) against WP measure costs at most \(n!A_L^n\), apart from the displayed momentum damping. This is a proved statement about **free matter times WP volume**. The actual string top-form includes \(b\)-ghost insertions and the superghost/PCO measure; it is not identified with WP measure times a uniformly bounded scalar here.

The factorial is compatible with a finite background radius. For a symmetric action

\[
I(\Phi)=\sum_{n\geq3}\frac1{n!}\mathcal V_n(\Phi,\ldots,\Phi),
\]

its \(r\)-th derivative at background \(B\) is exactly

\[
D^rI(B)[v_1,\ldots,v_r]
=\sum_{k\geq0}\frac1{k!}
\mathcal V_{k+r}(v_1,\ldots,v_r,B^k).
\tag{19}
\]

If the **complete** vertex had the \(n!A^n\) bound already proved for its matter/WP part, the \(k\)-th summand would cost only

\[
A^r\frac{(k+r)!}{k!}(A\|B\|)^k\prod_i\|v_i\|.
\]

For fixed \(r\), \(\sum_{k\geq0}(k+r)!x^k/k!=r!/(1-x)^{r+1}\). There is no second factorial from contracting identical background insertions. Splitting \(B=B_{\rm NSNS}+B_{\rm RR}\) gives \(1/(k_{\rm NS}!k_{\rm R}!)\); the multinomial count is likewise already included. This bookkeeping is a consequence of the actual action convention, not an additional assumption of a favorable \(K_n\).

The real-momentum multilinear convolution costs only another exponential: the Fourier analytic Sobolev algebra estimate iterates as \(C_s^{n-2}\), and output Cauchy–Schwarz uses one partition factor with weight slack. Fixed-degree momentum polynomials on each input can be absorbed in the separate Gaussian factors in (15), at a fixed cost per input.

## Explicit PCO prescription obstruction

Consider the local PCO formulation with all \(n\) NS punctures in picture \(-1\) in one chirality. Put the output at infinity, all finite punctures \(z_i\), \(1\leq i\leq n-1\), inside \(|z|\leq1\), and use output map \(f_\infty(\xi)=R/\xi\) with \(R=4\). Input coordinate disks can be chosen disjoint and away from the output disk. There are \(n-2\) PCO positions \(y_a\); choose them distinct in \(|y-2|<\delta\), with \(\delta=1/10\), and away from all punctures. This is a noncoincident local prescription, with a genuine open neighborhood of allowed positions.

The native superghost covariance for the \(\prod_a\delta(\beta(y_a))\) part is

\[
G(z,w)=-\frac{H(w)}{(z-w)H(z)},\qquad
H(z)=\frac{\prod_{i=1}^{n-1}(z-z_i)}
{\prod_{a=1}^{n-2}(z-y_a)}.
\tag{20}
\]

After pullback, the NS vacuum-factor stripping, and subtraction of the local contraction, set

\[
F(\xi)=
\frac{\prod_i(1-z_i\xi/R)}
{\prod_a(1-y_a\xi/R)}.
\]

The output kernel and its lowest coefficient are

\[
K(\xi,\eta)=\frac{F(\xi)-F(\eta)}
{F(\xi)(\xi-\eta)},\qquad
K(0,0)=\frac{\sum_a y_a-\sum_i z_i}{R}.
\tag{21}
\]

The coefficient is that of the output \(\beta_{-1/2}\gamma_{-1/2}\) pair. A fixed stub and oscillator weight multiply it by \(qe^t\). Hence

\[
\boxed{
\|W_t\|\geq qe^t|K(0,0)|
\geq\frac{qe^t}{4}
\bigl[(n-2)(2-\delta)-(n-1)\bigr].
}
\tag{22}
\]

At the previously used \(q=1/8\), already \(n=40\) and \(t=0\) give the lower bound \(1.0375>1\). The native commuting-ghost Gaussian is therefore not a vector in the positive auxiliary Fock norm. This is stronger than a poor numerical upper bound: its contraction criterion actually fails.

Full PCOs are finite Wick polynomials and constraint/position derivatives multiplying this same Gaussian, as in the cubic construction. A nonzero finite polynomial cannot make a Gaussian with a strictly unstable direction square integrable. Generic matter polarizations retain a nonzero term of maximal matter-boson degree from the \(e^\varphi G^{\rm m}\) part of every PCO. Thus the same obstruction applies to the proposed pointwise Gaussian-times-polynomial norm proof; it is not removed by merely declaring each PCO a finite insertion.

This construction is a local prescription obstruction. It does not prove that a preferred geometric vertex contains this particular global coordinate choice, or that a completed integrated physical amplitude is divergent. Local PCO sections and their higher-codimension corrections must be assembled as in [Sen–Witten, arXiv:1504.00609](https://arxiv.org/html/1504.00609). Their existence and amplitude independence do not bound the absolute auxiliary norms of those sections and corrections. A prescription chosen to satisfy the norm may avoid (22); fixed stubs and avoidance of coincident points alone do not ensure it.

## PCO degree and a restricted NS remedy

The number of PCOs in a sphere amplitude with NSNS and RR legs is, in each chirality,

\[
m_{\rm PCO}=n_{\rm NS}+\tfrac12n_{\rm R}-2.
\tag{23}
\]

It grows linearly with valence, including pure RR backgrounds once \(n_{\rm R}>4\). The fixed-degree insertion estimate from the cubic note cannot be reused with a constant independent of valence. For example the exact norm of \((a^\dagger)^m|0\rangle\) is \(\sqrt{m!}\); level-slack estimates for degree \(m\) likewise have superexponential \(m^{m/2}\) factors. A joint estimate must preserve the fermion, ghost, and permutation structure that can cancel such separate majorants.

There is a concrete all-NS improvement at the matter level. Move \(n-2\) PCOs onto fixed massless NS inputs and express them in picture zero, leaving two picture-\(-1\) legs. Each matter input is a finite state of the schematic form \((\partial X+ip\cdot\psi\,\psi)e^{ipX}\). Contracting these **separate input states** into the all-valence tensor (15) costs \(C^n\), with their fixed-degree momentum factors absorbed one per leg. It does not cost the \(\sqrt{n!}\) obtained by unnecessarily normal-ordering all insertions into one output state.

The remaining charged-puncture superghost covariance then has degree independent of \(n\), removing the mechanism in (22). This is a restricted matter/primary-covariance remedy. The full off-shell picture-zero input contains \(\gamma\psi\)-type ghost terms, and arbitrary auxiliary output states can receive those terms. The \(b\)-ghost top-form, gluing-compatible collision limit, and vertical corrections have not been bounded by this argument. It is not yet an all-NS full-source theorem.

For many RR legs the same maneuver is additionally delicate. After using every available NS input there remain \(n_{\rm R}/2-2\) PCOs. Raising Ramond pictures on zero-momentum background states cannot be treated as a bounded invertible relabeling: [Berkovits–Zwiebach, hep-th/9711087](https://arxiv.org/abs/hep-th/9711087) establishes picture dependence of the zero-momentum RR cohomology. No inverse momentum or picture map is inserted here to bypass that issue.

## Degeneration and recursion

Elementary geometric vertices exclude the long plumbing regions, while their boundaries are restored by sewing lower vertices. The estimate required for a background Taylor series concerns these elementary vertices with the same gluing prescription. A high-point on-shell amplitude also contains massless exchange and cannot be substituted for that estimate. Likewise, integrating out a gapped massive tower does not authorize inverting the massless sector at zero external momentum.

The recursion of [Fırat–Valdes-Meller, arXiv:2409.02982, section 4](https://arxiv.org/html/2409.02982v2#S4) is a useful geometric organization, but it is not the missing norm theorem. It integrates over generalized pants with varying boundary lengths; its Fenchel–Nielsen \(b\)-ghost insertion depends on all three lengths. The paper's bosonic construction does not furnish the Type-II PCO and Ramond estimates needed here. Replacing those factors by the fixed cubic norm would omit actual integration and source data.

The natural next problem is therefore sharply defined: control the full ghost/PCO top-form and its gluing corrections in a prescription compatible with (15)–(19), rather than redoing the oscillator degeneracy count. Complex target-momentum control and an appropriate domain for the actual static metric/RR background remain additional requirements. The complete finite-background radius and the thermal current proposition remain unproved.

## Reproduction

The uniform matter bounds use exact positive-energy, determinant, and partition-product estimates, with no finite level truncation. The collar numbers and the \(n=40\) lower bound were evaluated with `uv run --no-project python` using elementary functions. The PCO obstruction itself is the explicit first Taylor coefficient (21), not a numerical spectrum approximation.
