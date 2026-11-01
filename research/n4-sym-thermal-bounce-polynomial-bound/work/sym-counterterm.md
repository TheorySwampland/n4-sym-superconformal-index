# Counterterm space of the canonical SYM candidate

The reflection-positive candidate in [sym-reflection.md](sym-reflection.md) has a finite relevant and marginal counterterm space whose onsite part preserves its reflection argument. The main remaining restriction is stability of the scalar potential, rather than a sign restriction on the onsite Yukawa or fermion mass coefficients. The explicit remnant symmetry is weaker than the scalar relations in the frequently quoted eight-tuning Wilson benchmark, so that count cannot be used for this candidate.

No primary result used here supplies a nonperturbative tuning trajectory for this exact continuous-time Hamiltonian. The result below is an explicit operator reduction and a formal one-loop compatibility check. Neither establishes a continuum limit or constants uniform on the rank sequence in problem 117.

## Exact remnant and onsite basis

Write the scalar triplets as $A=(X_4,X_5,X_6)$ and $C=(X_7,X_8,X_9)$, and retain the Wilson matrix $B=\gamma_4\gamma_5\gamma_6$. Its connected internal stabilizer is $Spin(3)_A\times Spin(3)_C$. The candidate also has a unitary spatial inversion and an antiunitary symmetry acting on the triplets as

\[
P_B:(A,C)(x)\mapsto(A,-C)(-x),
\qquad T_C:(A,C)(x)\mapsto(A,-C)(x).
\tag{1}
\]

The fermion transformations are $\chi_x\mapsto B\chi_{-x}$ and $\chi_x\mapsto\gamma_7\gamma_8\gamma_9\chi_x$, respectively, with complex conjugation in the second case. Thus scalar potentials see $SO(3)_A\times O(3)_C$, with no symmetry exchanging the two triplets. The spatial anti-linear reflections used for the chessboard estimate leave all six scalar components even.

For generic $N\geq4$, the independent onsite coefficients of canonical dimension at most four are:

| Sector | Coefficient count | Representative |
|---|---:|---|
| Scalar mass | 2 | $\operatorname{Tr}A_i^2$, $\operatorname{Tr}C_\alpha^2$ |
| Scalar cubic | 1 | $i\epsilon_{ijk}\operatorname{Tr}A_i[A_j,A_k]$ |
| Scalar quartic | 12 | Four pure-$A$, four pure-$C$, four mixed traces |
| Fermion mass | 1 | $i\chi^{\mathsf T}B\chi$ |
| Yukawa | 2 | $if^{abc}A_i^a\chi_b^{\mathsf T}\gamma_i\chi_c$, and the $C$-triplet counterpart |

Repeated triplet indices are summed. The table counts eighteen onsite coefficients before imposing the target relations; it excludes the vacuum-energy constant, kinetic normalizations, and redundant field rescalings. Low-rank trace relations reduce the quartic count, as recorded in [scalar-counterterm.md](scalar-counterterm.md). The generic-rank classification is sufficient for the asymptotic question.

For clarity, the four pure-$A$ quartics are

\[
\begin{aligned}
S_{A1}&=\sum_{ij}\operatorname{Tr}(A_i^2A_j^2),&
S_{A2}&=\sum_{ij}\operatorname{Tr}(A_iA_jA_iA_j),\\
D_{A1}&=\left(\sum_i\operatorname{Tr}A_i^2\right)^2,&
D_{A2}&=\sum_{ij}(\operatorname{Tr}A_iA_j)^2.
\end{aligned}
\tag{2}
\]

There are four analogous $C$ quartics. The mixed basis is

\[
\begin{aligned}
S_{AC1}&=\sum_{i\alpha}\operatorname{Tr}(A_i^2C_\alpha^2),&
S_{AC2}&=\sum_{i\alpha}\operatorname{Tr}(A_iC_\alpha A_iC_\alpha),\\
D_{AC1}&=\left(\sum_i\operatorname{Tr}A_i^2\right)
\left(\sum_\alpha\operatorname{Tr}C_\alpha^2\right),&
D_{AC2}&=\sum_{i\alpha}(\operatorname{Tr}A_iC_\alpha)^2.
\end{aligned}
\tag{3}
\]

The invariant-tensor argument and exact Clifford sign tables appear in [scalar-counterterm.md](scalar-counterterm.md) and [fermion-counterterm.md](fermion-counterterm.md). In particular, the $C$-triplet epsilon cubic is forbidden, whereas the $A$ cubic is allowed. Possible $d^{abc}$ Yukawa contractions are excluded by the actual parity and antiunitary symmetries, rather than by an assumption that all Yukawa terms have the target color tensor.

The classification is about allowed operators. It does not assert that every allowed coefficient is nonzero at a particular loop order. A vanishing coefficient would require an additional argument beyond these symmetries.

## Reflection cone and the target point

Every real onsite scalar polynomial in (2)–(3), the allowed cubic, the fermion mass, and the two Yukawa terms is reflection covariant. Their coefficients alter $H_++\Theta(H_+)$ and do not alter the cross-plane coupling matrix. Reflection positivity therefore imposes no sign restriction on those coefficients by itself. A Gibbs state still requires a lower-bounded Hamiltonian and finite partition function.

The marginal spatial fermion kinetic coefficient $v$ does affect the crossing matrix. With antiperiodic spatial fermions,

\[
J_\pm=\frac1{4a}(vI\pm r\gamma_nB),
\qquad J_\pm\geq0\ \Longleftrightarrow\ v\geq|r|.
\tag{4}
\]

The target velocity $v=1$ lies inside this cone if $0<|r|<1$. The irrelevant Wilson coefficient can be chosen together with the kinetic normalization; its value is not a continuum SYM coupling. Positive scalar spatial kinetic coefficients and positive electric and magnetic coefficients likewise retain their reflected decompositions. Since time is continuous, scalar triplets, fermions, and gauge fields can initially have different positive temporal/spatial normalizations; equality of their physical limiting velocities is an additional tuning condition.

Scalar-dependent derivative hopping and Pauli terms have dimension at least five, and four-fermion terms have dimension at least six. A lattice representative of a marginal onsite operator can be chosen onsite, with other representatives differing by irrelevant terms. This does not mean an arbitrary improved finite-spacing action preserves reflection positivity.

After normalizing kinetic terms, the classical SYM target has zero fermion mass and cubic, equal triplet Yukawa couplings, equal scalar masses if a common infrared mass is retained, and quartic potential proportional to

\[
(S_{A1}-S_{A2})+(S_{C1}-S_{C2})
+2(S_{AC1}-S_{AC2}),
\tag{5}
\]

with a positive coefficient fixed by the gauge coupling. The double-trace coefficients vanish at that target. These values are compatible with the reflection cone. Membership of the classical target in the cone is not evidence that the quantum bare critical trajectory has these same coefficients.

## Stability is a separate cone

For a quartic scalar potential, its homogeneous degree-four part must be nonnegative in every direction. A negative value in even one direction gives an arbitrarily negative $t^4$ contribution under $X\mapsto tX$; a positive quadratic mass cannot repair it. On a zero direction of the quartic, a nonzero cubic also gives an instability for one sign of $t$.

The target (5) lies on the boundary of this stability cone: it vanishes for commuting scalar matrices. Its allowed $A$ cubic vanishes there as well, but a negative quadratic mass along a commuting direction is still unbounded below if no additional radial quartic is present. For example, retaining only the commutator quartic while tuning a bare triplet mass negative is incompatible with the original massive lower comparison.

Conversely, if the full quartic obeys $V_4(X)\geq\lambda_*|X|^4$ with $\lambda_*>0$, arbitrary finite quadratic, cubic, and scalar-linear fermion terms can be bounded by that quartic plus a constant. For any chosen $a_0>0$, one then obtains

\[
V_{\mathrm{matrix}}(X)\geq a_0|X|^2-b,
\tag{6}
\]

where $b$ depends on inverse powers of $\lambda_*$ and the lower-degree coefficients. The comparison survives a negative bare mass, but its constants need not stay bounded as $a\to0$, $\lambda_*\to0$, or $N\to\infty$. A positive irrelevant radial sextic also restores finite-cutoff stability without changing the reflection algebra; it does not supply a renormalizable or uniform continuum estimate by itself.

## One-loop Cartan diagnostic

The following calculation concerns formal zero-temperature matching at weak coupling and fixed rank. It uses the infinite-volume Brillouin-zone density, not a finite-box equality of periodic bosonic and antiperiodic fermionic momentum meshes. Set the bosonic and fermionic low-momentum speeds equal and take $r=1$. Around a constant commuting Cartan background, the Gauss-reduced bosonic spectrum has eight physical modes per real off-diagonal color generator. The quadratic projection is derived in [cartan-fluctuation.md](cartan-fluctuation.md).

For dimensionless momentum $k\in[-\pi,\pi]^3$, define

\[
s^2=\sum_j\sin^2k_j,
\qquad w=\sum_j(1-\cos k_j),
\qquad b^2=2w,
\qquad f^2=s^2+w^2.
\tag{7}
\]

At $r=1$,

\[
f^2-b^2=2\sum_{j<\ell}(1-\cos k_j)(1-\cos k_\ell)\geq0.
\tag{8}
\]

For one positive root, put $z_A=ag\alpha(A)$ and $z_C=ag\alpha(C)$, interpreted as real three-vectors, and set $u=|z_A|^2$, $v=|z_C|^2$. The dimensionless frequencies are

\[
b_z=\sqrt{b^2+u+v},
\qquad f_\pm=\sqrt{s^2+v+(w\pm\sqrt u)^2}.
\tag{9}
\]

The splitting occurs because $B$ commutes with the $A$ gamma matrices but anticommutes with the $C$ gamma matrices. An unordered root pair has bosonic zero-point energy $8b_z/a$ and fermionic zero-point energy $-4(f_++f_-)/a$. Thus, apart from a field-independent constant,

\[
V_1=\frac8{a^4}\sum_{\alpha>0}
\int_{\mathrm{BZ}}\frac{d^3k}{(2\pi)^3}
\left[b_z-\frac{f_++f_-}{2}\right].
\tag{10}
\]

Expanding the bracket to second order in the scalar background gives

\[
\Delta_2=
\frac12\left(\frac1b-\frac{s^2}{f^3}\right)u
+\frac12\left(\frac1b-\frac1f\right)v.
\tag{11}
\]

Both integrated coefficients are strictly positive, and their difference is

\[
\frac{w^2}{2f^3}>0
\]

away from a set of zero measure. Hence the leading critical bare mass corrections needed to cancel this lattice contribution are negative and different for the two triplets. They are of order $g^2C_A/a^2$, up to normalization. This is a concrete diagnostic that a single common bare scalar mass is insufficient for this Wilson candidate. Thermal occupation terms do not change the leading ultraviolet vacuum counterterm.

The fourth-order contribution is

\[
\Delta_4=-\frac18\left[
\left(\frac1{b^3}-\frac1{f^3}\right)(u+v)^2
+\frac{6w^2}{f^5}u(u+v)
-\frac{5w^4}{f^7}u^2
\right].
\tag{12}
\]

The bracket is nonnegative: $f\geq b$, while its last two terms combine into

\[
\frac{w^2}{f^5}u(u+v)
\left[6-5\frac{w^2}{f^2}\frac{u}{u+v}\right]\geq0.
\]

For a nonzero Cartan background the root-summed integral is strictly positive. The required matching bare quartic correction, $-\Delta_4$, is therefore positive on every nonzero commuting scalar direction. The integrals in (11)–(12) are infrared finite after the boson–fermion difference; individual terms should not be treated as separate massless quartic integrals.

This sign is favorable for stability. If the remaining one-loop quartic matching coefficients are finite, their homogeneous polynomial is continuous on the unit scalar sphere and positive on the compact zero set of the tree commutator quartic. At fixed rank and sufficiently weak coupling, the tree quartic dominates away from that zero set and the positive one-loop correction dominates in a neighborhood of it. The combined bare quartic is then strictly positive. Its radial component can stabilize the negative critical quadratic masses without changing any reflected crossing coefficient.

This is formal one-loop compatibility, not a completed tuning trajectory. The calculation does not determine the allowed noncommuting scalar cubic, all off-Cartan quartic coefficients, kinetic matching, higher-loop corrections, or the selected vacuum of the full quantum theory. In particular, weak coupling at fixed rank does not control the sequence $\lambda_N=\sqrt N$.

## What the literature supplies

[Catterall–Giedt, Appendix A](https://arxiv.org/html/1408.7067#A1), discuss Wilson fermions with a residual $SO(4)$ and display one fermion mass, two Yukawas, and an eight-parameter tuning benchmark. Their displayed scalar sector satisfies relations stronger than those established for the present $B$-Wilson candidate. The explicit triplet mass splitting and the allowed $A$ cubic above are reasons to classify this candidate directly rather than import that total count.

[Elliott–Giedt–Moore](https://arxiv.org/html/0806.0013) instead use a Ginsparg–Wilson construction retaining the full chiral internal symmetry and describe a finite counterterm-tuning program. That construction explains why preserving more symmetry reduces the task; it does not establish a trajectory for (2)–(3) of [sym-reflection.md](sym-reflection.md). Results protecting the moduli space in an exact-scalar-supersymmetry lattice action likewise do not apply to this Wilson Hamiltonian.

The continuum gap is therefore reduced to a finite matching problem with explicit inequalities: tune the onsite coefficients and positive kinetic normalizations to the SYM relations, retain $v\geq|r|$, and keep the full bare scalar potential in a stability region with controlled constants. The one-loop vacuum diagnostic exhibits a compatible weak-coupling direction, but no nonperturbative or rank-uniform solution of that matching problem has been obtained. In particular, this direction is not controlled along $\lambda_N=\sqrt N$.
