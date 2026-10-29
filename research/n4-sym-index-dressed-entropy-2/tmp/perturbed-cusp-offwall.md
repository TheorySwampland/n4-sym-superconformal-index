# Cusp determinant for the candidate flavor shift

Date: 2026-10-28. Thirteenth targeted batch. Status: a new uniform determinant extension and exact wall bookkeeping, awaiting independent review. The physical and numerator interface is supplied by the linked regulator theorem below. The exploration entry was reread in full and the twelfth continuation was read. The intrinsic offwall estimate, exact wall resummations, and polynomial phase lemma are inputs; their proofs and primary sources were not rerun. No parameter scan was used.

For the candidate $\widetilde\alpha=\alpha+Q^{-2}$ at the unchanged $\tau$, the sufficient offwall cutoff becomes $Y\ge576Q^2\log(N+e)$. Every exact wall at the candidate has nonzero modular direction $24d_0-5c$, so the unchanged phase lemma applies. Its unit factors have a full $Q^2$ component, and the complete soft count improves to $O(N/Q^2+g)$. There is no remaining distinguished real-wall exception in this candidate's deep-cusp determinant calculation.

A separate $\alpha+Q^{-1}$ branch is proved below. It retains the smaller cutoff $Y\ge576Q\log(N+e)$ and likewise has no wall exception, with soft count $O(N/Q+g)$. Both candidate calculations are retained; choosing the physical anchor belongs to the parent interface.

This note proves the determinant statements at the precisely specified parameter pairs. Their physical realization and full gamma-numerator bounds are separate results, now supplied by [the regulator theorem](../work/soft-regulator-pressure.md). The [parent cusp theorem](../work/perturbed-cusp-pressure.md) combines that interface with these estimates, using \(1/Q\) as its primary center and retaining \(1/Q^2\) as an alternate center.

## Candidate and exact normalization

Retain

\[
\tau=-\frac5{24}+iy_Q,\qquad
y_Q=\frac{\log4}{2\pi}\frac{2Q}{2Q-1},
\qquad
\log^2N\le Q\le2\log^2N,
\qquad Q>5\text{ prime},\quad Q\nmid N.
\]

The proposed additive flavor is

\[
\widetilde\alpha
=-\frac{17}{36}+\frac{i\log4}{2\pi(2Q-1)}+\frac1{Q^2}
=\widetilde A_Q+\frac\tau{2Q},
\]
\[
\widetilde A_Q=-\frac{17}{36}+\frac5{48Q}+\frac1{Q^2}.
\tag{1}
\]

Write $p=e^{2\pi i\tau}$ and $\widetilde a=e^{2\pi i\widetilde\alpha}$. The candidate kernel and every actual character eigenvalue are

\[
\widetilde R(z)
=\frac{\theta_p(\widetilde a^2z)\theta_p(z/\widetilde a)^2}
{\theta_p(z/\widetilde a^2)\theta_p(\widetilde a z)^2},
\qquad
\widetilde\Lambda_\chi
=\sum_{h\in H}[1-\chi(h)^{-1}]
\left.z\partial_z\log\widetilde R(z)\right|_{z=e^{2\pi ih}},
\]
\[
\boxed{\widetilde{\mathscr D}_H=\prod_{\chi\ne1}\widetilde\Lambda_\chi.}
\tag{2}
\]

The physical-interface hypothesis is that the candidate's actual grouped residue and raw Jacobian retain

\[
\widetilde{\mathcal B}_H=(-1)^{N-1}
\frac{\widetilde{\mathcal Z}_H}{\widetilde{\mathscr D}_H},
\qquad
\widetilde H_N=(-1)^{N-1}N\widetilde{\mathscr D}_H.
\tag{3}
\]

No power of $N$, Cartan factor, center multiplicity, or Weyl factor is moved between the two sides of (3). The analytic determinant (2) can be studied without presupposing the numerator estimate in that interface.

## Unchanged subgroup geometry

For any

\[
\gamma=\begin{pmatrix}a_0&b_0\\c&d_0\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z),
\quad w=c\tau+d_0,\quad R=|w|^2,
\quad\tau'=\gamma\tau,
\]

the transformed subgroup and cusp data remain exactly

\[
H'=H_{M,g,r'},\qquad
M=\gcd(N,cn,d_0m-cr),\qquad g=N/M,\qquad0\le r'<g,
\]
\[
P'=-\log|e^{2\pi i\tau'}|=\frac{2\pi y_Q}{R},\qquad
Y=\frac{Ny_Q}{g^2R}=\frac{MP'}{2\pi g}.
\tag{4}
\]

The unchanged group isomorphism is a bijection of all characters, including their shear carry. In particular $Q\nmid M,g$. The balancing identities hold for every flavor, so

\[
\widetilde\Lambda'_{\chi'}=w\widetilde\Lambda_\chi,
\qquad
\widetilde{\mathscr D}_{H'}=w^{N-1}\widetilde{\mathscr D}_H.
\tag{5}
\]

The fixed $\tau$ family still gives $R\asymp c^2+d_0^2$, $R\ge r_0>0$, and $P'\le C$ with absolute constants.

## Exact transformed flavor

Define

\[
K_0=24d_0-5c,\qquad J=5a_0-24b_0,
\qquad a_0K_0+cJ=24.
\]

Then

\[
\frac{\widetilde\alpha}{w}
=\widetilde A'+\widetilde\beta_Q\tau',
\]
\[
\boxed{
\widetilde A'=-\frac{17a_0}{36}+\frac{J}{48Q}+\frac{a_0}{Q^2},
\qquad
\widetilde\beta_Q=\frac{17c}{36}+\frac{K_0}{48Q}-\frac c{Q^2}.}
\tag{6}
\]

Equivalently,

\[
\widetilde\beta_Q
=\frac{c(68Q^2-15Q-144)+72d_0Q}{144Q^2}.
\tag{7}
\]

This identity retains the $-c/Q^2$ term even when the modular bottom row grows. It is not obtained by treating the phase shift as a bounded perturbation after conversion.

## Complete offwall theorem

Set

\[
\widetilde\eta
=\min\{\operatorname{dist}(g\widetilde\beta_Q,\mathbb Z),
\operatorname{dist}(2g\widetilde\beta_Q,\mathbb Z)\}.
\tag{8}
\]

When $\widetilde\eta>0$, equation (7) gives

\[
\widetilde\eta\ge\frac1{144Q^2}.
\tag{9}
\]

The [established intrinsic theorem](growing-cusp-offwall.md), which depends on the actual radial margin rather than on the old flavor denominator, applies directly to the candidate kernel. It proves

\[
\boxed{
Y\widetilde\eta\ge4\log(N+e)
\quad\Longrightarrow\quad
\log|\widetilde{\mathscr D}_H|
=\frac{N-1}{2}\log\left(\frac{NY}{y_Q}\right)+O(N).}
\tag{10}
\]

The constant is absolute and uniform in all original labels, transformed shears, modular matrices, primes, and floor indices. Every hard and soft character is retained. Its complete relative alias error is bounded by

\[
CN\left(1+g+\frac{g}{P'\widetilde\eta}\right)^8
e^{-2\pi Y\widetilde\eta}=O(N^{-16})
\tag{11}
\]

under the displayed intrinsic condition. Thus the candidate's simple sufficient offwall range is

\[
\boxed{
Y\ge576Q^2\log(N+e),\qquad\widetilde\eta>0.}
\tag{12}
\]

In this range $|\log|\widetilde{\mathscr D}_H||=O(N\log N)$ through every sufficiently large integer rank. Equations (10)–(12) are analytic statements about (2). Their interpretation as the actual residue denominator uses (3), and no candidate numerator bound has been inserted.

## Exact wall congruence

An exact wall means $2g\widetilde\beta_Q\in\mathbb Z$. Since $Q\nmid g$ and $Q>5$, equation (7) first forces $Q\mid c$. Put $c=Qc_1$. Divisibility by $Q^2$ then forces

\[
d_0\equiv2c_1\pmod Q.
\tag{13}
\]

Primitivity of $(c,d_0)$ gives

\[
\boxed{Q\nmid c_1,d_0,a_0,\qquad v_Q(c)=1.}
\tag{14}
\]

Here $Q\nmid a_0$ follows from $a_0d_0\equiv1\pmod Q$. In particular

\[
\boxed{K_0\equiv48c_1\not\equiv0\pmod Q.}
\tag{15}
\]

Thus every exact candidate wall has $K_0\ne0$. The old distinguished direction $(c,d_0)=(24,5)$ is not an exact wall for any allowed prime. A matrix with $c=0$ also cannot be an exact wall.

Writing $d_0=2c_1+Qd_1$, the vertical coefficient simplifies exactly to

\[
\widetilde\beta_Q
=\frac{(68Q-15)c_1+72d_1}{144}.
\tag{16}
\]

Since $68Q-15$ is coprime to $72$, the complete wall condition is

\[
\boxed{
2g\widetilde\beta_Q\in\mathbb Z
\quad\Longleftrightarrow\quad
c=Qc_1,\ d_0=2c_1+Qd_1,\ 72\mid gc_1,}
\tag{17}
\]

within primitive modular bottom rows. Divisibility of $g[(68Q-15)c_1+72d_1]$ by $144$ distinguishes an integer wall from a strict half-integer wall. The congruences in (13) alone do not assert a wall.

Equation (16) also gives a useful stronger offwall margin: if (13) holds but $72\nmid gc_1$, then $\widetilde\eta\ge1/144$, so $Y\ge576\log(N+e)$ suffices in (10).

## Full unit order and soft count

On an exact wall, the numerator of $\widetilde A'$ over $144Q^2$ is

\[
-68a_0Q^2+3JQ+144a_0\equiv144a_0\not\equiv0\pmod Q.
\tag{18}
\]

Consequently $e^{2\pi i\widetilde A'}$, and its square or inverse square, have a reduced order with exact $Q$-part $Q^2$.

At an integer wall $g\widetilde\beta_Q=B$, the unit factor in the exact resummation is

\[
D=e^{2\pi i\widetilde A'},\qquad
j=-B,\quad k=2B+1,
\]
\[
A_{b,\nu}=D^b\zeta_\nu^j,\qquad
U=D^M\zeta_{-r'}^j,
\qquad\zeta_\nu=e^{-2\pi i\nu/g}.
\tag{19}
\]

At a half-integer wall $g\widetilde\beta_Q=B+1/2$, it is

\[
E=e^{-4\pi i\widetilde A'},\qquad
j=-B,\quad k=2B+1,
\]
\[
A_{b,\nu}=E^b\zeta_\nu^k,\qquad
U=E^M\zeta_{-r'}^k.
\tag{20}
\]

The full alias $U$ has exact $Q$-part $Q^2$, because $Q\nmid M,g$. Hence $U\ne1$ in both cases, and also $U\ne-1$ where the integer-wall formula needs it.

All roots in (19)–(20) have order dividing $144Q^2g$. In fact (16) sharpens this to $144Q^2$: at the integer wall $j/g=-\widetilde\beta_Q$ has denominator dividing $144$, and at the half wall $k/g=2\widetilde\beta_Q$ has denominator dividing $72$. Therefore every nonzero difference among the unit roots used in the resummation has modulus at least

\[
\boxed{c/Q^2.}
\tag{21}
\]

The coarser $c/(Q^2g)$ bound would already suffice. No gcd condition on the large floor indices is being imported from the old small-layer estimate.

Projection to the $Q$-primary component in (19) or (20) gives the exact implications

\[
\boxed{
A_{b,\nu}=1\ \Longrightarrow\ Q^2\mid b,
\qquad
A_{b,\nu}=U\ \Longrightarrow\ Q^2\mid(M-b).}
\tag{22}
\]

The two sets are disjoint since $U\ne1$. Counting every $\nu$ and including $b=0$ vertical characters bounds their total size by

\[
\boxed{\#\mathcal S_{\mathrm{soft}}\le2N/Q^2+2g.}
\tag{23}
\]

The trivial character is still excluded from the actual determinant. Equation (23) is an upper count, not a claim that every allowed congruence is realized as a soft mode.

## Interface for the complete wall product

The [polynomial positive-ray separation](growing-cusp-phase.md) depends only on the unchanged $\tau$, subgroup, and modular direction. It is therefore unchanged under (1). By (15), it applies to every exact candidate wall:

\[
\left|1-\frac{(p')^{b/g}\zeta_\nu}{|(p')^{b/g}\zeta_\nu|}\right|
\ge C_1(NQ+e)^{-C_2},\qquad 1\le b<M,\quad Y\ge1.
\tag{24}
\]

Vertical phases retain their elementary root spacing. No new use of the primary transcendence theorem is required, and no nonlinear logarithmic expression is substituted into it.

The exact integer- and half-wall resummations in [the preceding complete cusp note](../work/growing-cusp-determinant.md) require only: the wall identity $D^2E=(p')^{1/g}$; $2j+k=1$; the nonvanishing full unit alias; a polynomial unit-root spacing; the cusp geometry; and the endpoint phase separation. Equations (18)–(24) supply these hypotheses with $Q^2$ in the root and soft-count estimates. Their complete hard-mode cost remains $O(N\log(NQ+e))$.

The radial soft-product cost is now at most

\[
\boxed{
C\left(\frac N{Q^2}+g\right)\frac{MP'}g
\le C\left(\frac{N^2}{Q^2g^2}+\frac Ng\right).}
\tag{25}
\]

Every soft mode uses its actual first surviving alias, rather than its zero cusp limit. At the cutoff (12), all opposite-end remainders $\operatorname{poly}(N,Q)e^{-cY}$ are smaller than every fixed inverse power of $NQ$. Thus the inherited wall products, with the new bookkeeping, give

\[
\boxed{
\log|\widetilde{\mathscr D}_H|
\ge\frac{N-1}{2}\log\left(\frac{NY}{y_Q}\right)
-C\left(\frac{N^2}{Q^2g^2}+N\log(NQ+e)\right),
\quad Y\ge576Q^2\log(N+e).}
\tag{26}
\]

For offwall labels, the stronger equality (10) holds. Equation (26) has no exact-wall exception and is uniform through every rank and shear. It uses the actual normalization (2), with the modular factor (5) restored. In particular

\[
\boxed{
-\log|\widetilde{\mathscr D}_H|
\le C\left(\frac{N^2}{Q^2}+N\log(NQ+e)\right)=o(N^2)
}
\tag{27}
\]

uniformly on this candidate deep-cusp family. This is a determinant conclusion; transferring it to a complete standard-residue pressure still requires the candidate interface and its numerator bound.

One may retain a sharper wall radial cost if useful. Equation (14) gives $R\ge cQ^2c_1^2$, hence $P'\le C/(Q^2c_1^2)$. In (25) this improves the radial term to $C[N^2/(Q^4g^2c_1^2)+N/(Q^2gc_1^2)]$. This refinement is not needed for (26)–(27).

## Separate inverse-prime shift

Now retain the distinct candidate

\[
\alpha^{[1]}=\alpha+\frac1Q
=-\frac{17}{36}+\frac{53}{48Q}+\frac\tau{2Q},
\qquad Q>53.
\tag{28}
\]

The last inequality is automatic at sufficiently large ranks in the prescribed prime interval. The subgroup, cusp height, additive nome, characters, and determinant normalization are exactly (2)–(5), with the flavor replaced by (28). Denote this determinant by $\mathscr D_H^{[1]}$. Its physical interpretation is subject to the same interface condition as (3).

Set

\[
J_1=53a_0-24b_0,\qquad K_1=24d_0-53c,
\qquad a_0K_1+cJ_1=24.
\]

The exact transformed coefficients are

\[
\boxed{
A'_{[1]}=-\frac{17a_0}{36}+\frac{J_1}{48Q},
\qquad
\beta_{[1]}=\frac{17c}{36}+\frac{K_1}{48Q}.}
\tag{29}
\]

Define $\eta_{[1]}$ by (8) with $\beta_{[1]}$. Its nonzero values are at least $1/(144Q)$. Therefore the unchanged intrinsic estimate gives

\[
\boxed{
Y\eta_{[1]}\ge4\log(N+e)
\quad\Longrightarrow\quad
\log|\mathscr D_H^{[1]}|
=\frac{N-1}{2}\log\left(\frac{NY}{y_Q}\right)+O(N),}
\tag{30}
\]

and the simple sufficient offwall range is

\[
Y\ge576Q\log(N+e),\qquad\eta_{[1]}>0.
\tag{31}
\]

### Exact wall and unchanged phase lemma

The wall condition $2g\beta_{[1]}\in\mathbb Z$ forces $Q\mid K_1$, since $Q\nmid g$. Primitivity and the identity preceding (29) then give

\[
Q\nmid c,J_1.
\tag{32}
\]

If $K_1=QT$, the complete wall condition is $72\mid g(68c+3T)$, and $\beta_{[1]}=(68c+3T)/144$. Thus $Q\mid K_1$ alone is not asserted to be sufficient.

The phase lemma still uses $K_0=24d_0-5c$, because $\tau$ has not changed. An exact wall cannot have $K_0=0$. After reversing a primitive bottom row if necessary, $K_0=0$ would give $(c,d_0)=(24,5)$, and then

\[
K_1=-1152,
\]

which is not divisible by an allowed prime. The case $c=0$ is also offwall. Consequently

\[
\boxed{\eta_{[1]}=0\quad\Longrightarrow\quad c\ne0,\ K_0\ne0.}
\tag{33}
\]

This includes the new zero direction $K_1=0$: its primitive positive representative is $(c,d_0)=(24,53)$, for which $K_0=1152\ne0$. Thus the existing polynomial separation from the positive ray applies to every exact wall of (28), with its original absolute constants. The primary logarithmic-form theorem is not rerun or strengthened.

### Unit root and complete soft cost

The numerator of $A'_{[1]}$ over $144Q$ is $-68a_0Q+3J_1$, which is nonzero modulo $Q$ by (32). Hence the unit factor in either wall resummation has exact $Q$-primary order $Q$. Multiplication by the actual character phase and raising to $M$ preserve the nontrivial primary component. Thus $U\ne1$, and $U\ne-1$ in the integer-wall formula.

Since $\beta_{[1]}$ has denominator dividing $144$ on an exact wall, the same character bookkeeping as in (19)–(21) shows that all relevant unit roots have order dividing $144Q$. Their nonzero differences have modulus at least $c/Q$. In particular

\[
A_{b,\nu}=1\ \Longrightarrow\ Q\mid b,
\qquad
A_{b,\nu}=U\ \Longrightarrow\ Q\mid(M-b),
\]
\[
\boxed{\#\mathcal S_{\mathrm{soft}}^{[1]}\le2N/Q+2g.}
\tag{34}
\]

The complete radial soft-product cost is at most

\[
C\left(\frac NQ+g\right)\frac{MP'}g
\le C\left(\frac{N^2}{Qg^2}+\frac Ng\right).
\tag{35}
\]

The remaining root factors and every hard mode cost $O(N\log(NQ+e))$. These are exactly the hypotheses used in the inherited complete wall assembly, including both endpoints and all vertical modes. All its omitted aliases are $\operatorname{poly}(N,Q)e^{-cY}$, and (31) absorbs them uniformly because $Q\asymp\log^2N$.

### All-cusp consequence for this branch

Combining (30) with the complete wall assembly gives, for every standard label admitting the stated cusp representative,

\[
\boxed{
\log|\mathscr D_H^{[1]}|
\ge\frac{N-1}{2}\log\left(\frac{NY}{y_Q}\right)
-C\left(\frac{N^2}{Qg^2}+N\log(NQ+e)\right),
\qquad Y\ge576Q\log(N+e).}
\tag{36}
\]

The constant is absolute, all characters and shears are retained, and there is no distinguished-wall exception. Equivalently,

\[
\boxed{
-\log|\mathscr D_H^{[1]}|
\le C\left(\frac{N^2}{Q}+N\log(NQ+e)\right)=o(N^2).}
\tag{37}
\]

This holds through every sufficiently large integer rank for every allowed prime $Q>53$ that does not divide $N$. No additional prime-selection exclusion is needed for the determinant theorem. The inverse-square branch (26) remains separate: it has the larger height threshold and the stronger $Q^{-2}$ soft loss.

## Remaining boundary

The inverse-prime branch has height threshold $O(\log^3N)$, while the inverse-square branch has threshold $O(\log^5N)$. Shapes below the chosen threshold remain a separate spectral problem for this note. The linked regulator theorem supplies the physical phase selection, full numerator interface, and complementary soft estimate. Nonstandard and continuous contributions, scalar contacts, original-cycle incidence, and the four-charge coefficient envelope remain separate.
