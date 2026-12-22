# Exact rank transport and necessary cancellation

Date: 2026-10-28. Status: analytic consequence of the stated inputs; not independently reviewed. The universal dressed coefficient-window entropy equality remains unresolved.

Gauge rank is not monotone even at the exponential scale of the original signed coefficients. Combining the pinned small-charge upper bound with its established large-charge ordinary-core lower bound proves this at fixed interior intensive charges, through all integer ranks. A smaller rank has an exponentially larger coefficient at the same physical charge, and no transport by a subquadratic charge displacement can restore a subexponential comparison with the larger rank.

The exact Newton transform then forces exponential cancellation between complete macroscopic Newton layers of the rank-\(N\) index. This statement concerns the actual signed coefficient array; it does not use unsigned state counts or a large individual saddle. The layer witness lies in an explicitly specified scalar prefix, rather than necessarily at one fixed interior scalar density. These results exclude a monotone partial-rank shortcut without contradicting the proposed gravitational entropy, which itself fails the corresponding rank-monotonicity inequality.

## Source and convention

The question is [the original four-charge statement](../input/81-n4-sym-index-dressed-entropy.md). Use its independent variables as \((x,u,v,p)\), with \(q=xuv/p\), and write

\[
 f_m=x^m+g_m,
 \qquad G=\sum_{m\ge1}g_m/m,
 \qquad n=N^2.
 \tag{1}
\]

For a charge \(k=(k_1,k_2,k_3,k_4)\), its positive physical grading is

\[
 h(k)=2(k_1+k_2+k_3)+3k_4.
 \tag{2}
\]

The imported results are used at their recorded evidence status, without rerunning their proofs or numerical certificates:

* The pinned [Newton assembly](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/newton-rank-assembly.md) gives the exact rank-independent kernels \(B_\ell\), coefficientwise scalar polynomiality, and the complete finite-rank assembly.
* The pinned [low-Newton-layer estimate](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/newton-macroscopic-entropy.md), equations (3)–(6), bounds the sum of the separate low-layer coefficient norms, before cancellation.
* The pinned [exterior-factor cumulative bound](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/cumulative-exterior-factor-42.md), equations (10)–(15), bounds the complete original absolute signed coefficient sum. In particular, with \(e=(1,1,1,0)\),
    \[
    \limsup_{a\downarrow0}\frac{s_+(ae)}{a^{5/4}}
    \le C_*,\qquad C_*=\frac{3\pi}{2^{1/4}}.
    \tag{3}
    \]
    The same bound holds for the cumulative physical-height norm.
* The pinned [ordinary-core coefficient theorem](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/canonical-neighborhood.md) establishes a positive exact coefficient-window rate at every sufficiently large fixed \(be\). Its [quantitative coefficient version](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/quantitative-core-coefficient.md) supplies an individual coefficient at every sufficiently large rank, within bounded distance of \((N^2-1)be\).

The new rank implications below require only these specific inputs. The global maximizing-core facts used in the final geometric calculation are from the current [geometry note](geometry-structure.md). The character calculations were developed in the accompanying [rank-character note](../tmp/rank-character.md).

## Exact rank transform

Extend the physical rank sequence algebraically by

\[
 I_0=(1-x)e^{-G},\qquad I_1=1,
 \qquad K_\ell=(1-x)B_\ell.
 \tag{4}
\]

For \(N\ge2\), \(I_N\) remains exactly the specified \(SU(N)\) index. The ranks zero and one in (4) are bookkeeping conventions, not additional gauge theories.

The complete Newton identity and its inverse take the particularly simple form

\[
 \boxed{
 I_N=\sum_{\ell=0}^N\frac{K_\ell}{(x;x)_{N-\ell}},
 \qquad
 K_N=\sum_{m=0}^N
 \frac{(-1)^{N-m}x^{\binom{N-m}{2}}}{(x;x)_{N-m}}I_m.}
 \tag{5}
\]

The first equality is the pinned assembly. To see the inverse directly, introduce a formal rank marker \(z\). Euler's two reciprocal identities give

\[
 \sum_{N\ge0}I_Nz^N
 =\frac{\sum_{\ell\ge0}K_\ell z^\ell}{(z;x)_\infty},
 \qquad
 (z;x)_\infty
 =\sum_{d\ge0}\frac{(-1)^dx^{\binom d2}z^d}{(x;x)_d}.
 \tag{6}
\]

Every identity can be read coefficientwise in the original transverse grading, so no large-rank or boundary convergence interchange is involved.

There is a precise transport delay in the inverse. The contribution of rank \(m\) to the coefficient of scalar degree \(A\) in \(K_N\) vanishes unless

\[
 A\ge\binom{N-m}{2}.
 \tag{7}
\]

A proportional change in rank can therefore induce a quadratic scalar displacement. This is one reason a local charge-window comparison cannot be inferred from the existence of a rank transform.

### Reversible prefix bound

Let \(\mathcal T\) be any finite set of transverse triples \((k_2,k_3,k_4)\), and define

\[
 \|F\|_{A,\mathcal T}
 =\sum_{\substack{0\le k_1\le A\\(k_2,k_3,k_4)\in\mathcal T}}
 |[x^{k_1}u^{k_2}v^{k_3}p^{k_4}]F|.
 \tag{8}
\]

The transverse set may depend on \(N\), and may consist of a single triple. Scalar multiplication leaves it unchanged. Put

\[
 P(A)=\sum_{s=0}^A p(s),\qquad
 \mathfrak I_N=\max_{0\le m\le N}\|I_m\|_{A,\mathcal T},
 \qquad
 \mathfrak K_N=\max_{0\le\ell\le N}\|K_\ell\|_{A,\mathcal T}.
\]

Both scalar kernels in (5) have coefficient norm through degree \(A\) at most \(P(A)\). For the inverse kernel, the extra monomial only shifts its support. Hence

\[
 \boxed{
 \mathfrak I_N\le(N+1)P(A)\mathfrak K_N,
 \qquad
 \mathfrak K_N\le(N+1)P(A)\mathfrak I_N.}
 \tag{9}
\]

Since \(P(A)\le e^{3\sqrt{A+1}}\),

\[
 \left|\log(1+\mathfrak I_N)-\log(1+\mathfrak K_N)\right|
 \le\log(N+1)+3\sqrt{A+1}.
 \tag{10}
\]

Thus the maximal original-rank norm and maximal Newton-kernel norm have the same quadratic exponential rate when \(A=O(N^2)\). This is an exact signed coefficient theorem. It concerns a maximum over ranks and a scalar prefix; it supplies no monotonicity of an individual rank or equality of individual layers.

## Exponential rank suppression in the interior

Fix a sufficiently large \(b>0\) in the inherited ordinary-core equality region, and put

\[
 S_b=s_-(be)=s_+(be)
 =\widehat s_{\mathrm{dress}}(be)>0,
 \qquad \gamma_b=S_b/b.
 \tag{11}
\]

For every sufficiently small fixed \(a>0\), choose

\[
 \lambda=\sqrt{a/b}\in(0,1),
 \qquad M_N=\lfloor\lambda N\rfloor.
 \tag{12}
\]

Then there are original lattice charges \(k_N\) and a constant \(u_a<\gamma_ba\) such that, through all sufficiently large integer \(N\),

\[
 \boxed{
 k_N/N^2\longrightarrow ae,
 \qquad
 \frac1{N^2}\log|c_{M_N}(k_N)|\longrightarrow\gamma_ba,
 \qquad
 \limsup_N\frac1{N^2}\log(1+|c_N(k_N)|)\le u_a.}
 \tag{13}
\]

Moreover, the last upper bound holds for every sequence of charges within \(o(N^2)\) of \(N^2ae\). One can take \(u_a=O(a^{5/4})\), while the lower-rank rate is linear in \(a\).

**Proof.** The quantitative ordinary-core theorem gives a charge within bounded distance of \((M_N^2-1)be\) and

\[
 |c_{M_N}(k_N)|\ge c_bM_N^{-3}
 e^{(M_N^2-1)S_b}.
 \tag{14}
\]

It can be chosen as one of the nearest lattice point and its shift by \(e_1\). In particular its fourth coordinate is zero. Since \(bM_N^2=aN^2+O(N)\), this proves the convergence of charges and the lower rate in (13). The inherited upper local-window rate at \(be\) supplies the matching upper rate for this same coefficient sequence.

For the larger rank, the inherited finite cumulative estimate has a continuous contour-dependent exponent \(U_{\kappa,\tau}(a)\), with

\[
 \inf_{0<\kappa<2,\,\tau>0}U_{\kappa,\tau}(a)
 \le(C_*+o(1))a^{5/4}\quad(a\downarrow0).
 \tag{15}
\]

More explicitly, for fixed admissible contour parameters and a physical-height cutoff \(H_N=6aN^2+o(N^2)\), its estimate is

\[
 \log\left(1+\sum_{h(k)\le H_N}|c_N(k)|\right)
 \le N^2U_{\kappa,\tau}(a+o(1))+o(N^2).
 \tag{16}
\]

The normalization error in the pinned theorem is \(O(H_N^{2/3}+\sqrt{H_N})=o(N^2)\). For each sufficiently small fixed \(a\), choose legal fixed parameters for which

\[
 u_a:=U_{\kappa,\tau}(a)<\gamma_ba.
 \tag{17}
\]

This is possible because \(a^{5/4}=o(a)\). Continuity of the fixed-parameter expression handles the \(o(N^2)\) change in cutoff. Equation (16) proves the uniform upper assertion and finishes the proof.

The limit is through all integer ranks. The floor in (12) contributes only \(O(N)\) to the exponent, and the lower-rank coefficient theorem itself has no subsequence restriction.

### Exact cancellation in the rank difference

Set \(\Delta_N=I_N-I_{M_N}\) and \(\delta_a=\gamma_ba-u_a>0\). Equation (13) gives

\[
 \boxed{
 \frac{[z^{k_N}]\Delta_N}{c_{M_N}(k_N)}
 =-1+O\left(e^{-(\delta_a-o(1))N^2}\right),
 \qquad
 \frac1{N^2}\log|[z^{k_N}]\Delta_N|
 \longrightarrow\gamma_ba.}
 \tag{18}
\]

Here \(z^{k_N}=x^{k_{N,1}}u^{k_{N,2}}v^{k_{N,3}}p^{k_{N,4}}\). This is an identity and estimate for actual signed coefficients at a fixed interior intensive target. It does not identify the difference with a positive space of additional states.

The uniform assertion also excludes any rank comparison that bounds the lower-rank witness by \(e^{o(N^2)}\) times a rank-\(N\) local coefficient sum after charge shifts of size \(o(N^2)\). Such a sum has only polynomially many lattice points and retains the strictly smaller upper rate in (13).

This conclusion does not assume the universal entropy conjecture. It is a new implication of the two inherited coefficient results at their stated evidence status.

## Cancellation between macroscopic Newton layers

Define the complete rank-\(N\) layer

\[
 T_{N,\ell}=\frac{K_\ell}{(x;x)_{N-\ell}},
 \qquad I_N=\sum_{\ell=0}^NT_{N,\ell}.
 \tag{19}
\]

For the same fixed small \(a\) as above, there are \(\delta>0\), integers \(\ell_N\), and original charge vectors \(q_N\) such that

\[
 \delta N\le\ell_N\le M_N,
 \qquad
 q_{N,2}=k_{N,2},\quad q_{N,3}=k_{N,3},\quad q_{N,4}=0,
 \quad 0\le q_{N,1}\le k_{N,1},
 \tag{20}
\]

and

\[
 t_N:=[z^{q_N}]T_{N,\ell_N},\qquad
 \liminf_NN^{-2}\log|t_N|\ge\gamma_ba,
 \tag{21}
\]

while

\[
 \limsup_NN^{-2}\log(1+|c_N(q_N)|)\le u_a<\gamma_ba.
 \tag{22}
\]

Consequently,

\[
 \boxed{
 \frac{\sum_{\ell\ne\ell_N}[z^{q_N}]T_{N,\ell}}{t_N}
 =-1+O\left(e^{-(\delta_a-o(1))N^2}\right).}
 \tag{23}
\]

At least one other macroscopic layer has coefficient magnitude \(e^{\gamma_baN^2-o(N^2)}\) at the same \(q_N\). Thus cancellation between complete macroscopic Newton layers is actually necessary somewhere in this quadratic-charge scalar corridor.

**Proof.** Let \(A_N=k_{N,1}\), and take the transverse set in (8) to be the singleton

\[
 \mathcal T_N=\{(k_{N,2},k_{N,3},0)\}.
\]

The first transform at rank \(M_N\), together with (14), gives

\[
 \max_{\ell\le M_N}\|K_\ell\|_{A_N,\mathcal T_N}
 \ge\frac{|c_{M_N}(k_N)|}{(M_N+1)P(A_N)}
 =e^{\gamma_baN^2-o(N^2)}.
 \tag{24}
\]

For each \(\ell\le N\),

\[
 K_\ell=(x;x)_{N-\ell}T_{N,\ell},
 \qquad
 \|(x;x)_{N-\ell}\|_1\le2^N.
\]

Prefix multiplication uses only smaller nonnegative scalar degrees, so

\[
 \|T_{N,\ell}\|_{A_N,\mathcal T_N}
 \ge2^{-N}\|K_\ell\|_{A_N,\mathcal T_N}.
 \tag{25}
\]

There are \(A_N+1=O(N^2)\) scalar coefficients in this norm. Equations (24)–(25) therefore supply an \(\ell_N\le M_N\) and a \(q_N\) satisfying (20)–(21), initially without its lower bound on \(\ell_N\).

The original rank-\(N\) coefficient at every such \(q_N\) obeys the cumulative estimate (16), since

\[
 h(q_N)\le h(k_N)=6aN^2+O(N).
\]

This proves (22) and the relative cancellation (23).

To make the participating layers macroscopic, use equations (3)–(6) of the pinned low-layer estimate. On the present quadratic prefix they give, before summing signed layers,

\[
 \sum_{\ell<\delta N}\|T_{N,\ell}\|_{A_N,H\le K_N}
 \le\exp\left[N^2\psi_a(\delta)+o(N^2)\right],
 \qquad \psi_a(\delta)=O_a(\delta^{2/3}),
 \tag{26}
\]

where the transverse cutoff can be chosen as \(K_N=2aN^2+O(N)\). Choose \(\delta<\lambda\) so small that \(\psi_a(\delta)<\gamma_ba/2\). The layer in (21) cannot then have \(\ell_N<\delta N\). The whole collection of low layers is also too small to cancel it. After removing those low layers and the selected layer from (19), the remaining macroscopic sum still has magnitude \(e^{\gamma_baN^2-o(N^2)}\); its at most \(N\) terms force a second macroscopic layer of at least that rate.

All complete sources, the full \(SU(N)\) factor, and the original signed coefficients are retained in this proof. The corridor in (20) has limiting transverse charges \((a,a,0)\) and scalar charge between zero and \(a\); the construction does not identify a fixed scalar limit or guarantee that this particular layer witness stays away from a facet. The separate rank-suppression witness (13) does converge to the fixed interior point \(ae\).

## Gravitational rank envelope

The fixed gravitational comparison gives an exact illustration of why rank suppression is compatible with the conjecture. Let

\[
 S(a)=\widehat s_{\mathrm{dress}}(a,a,a,0),\qquad a>0.
\]

The maximizing-core theorem in [geometry-structure.md](geometry-structure.md) forces equal electric core charges at equal electric index charges. Electric dressing would then occupy all three equal directions, which is excluded. Angular dressing in just one direction is also impossible: at zero total spin difference it would force the corresponding smaller core spin to be at least the larger one through the complementary condition \(j_i\ge A/H\). Thus the symmetric maximizer is undressed, with \(q_i=q\) and \(j_1=j_2=j\).

Introduce \(t=\sqrt{1+4q}>1\). The exact sheet and projected-charge relations reduce to

\[
 q=\frac{t^2-1}{4},\qquad
 j=\frac{(t-1)^2(2t+1)}4,
 \qquad
 a=q+j=\frac{t^2(t-1)}2,
\]
\[
 A=\frac{(t-1)^3(3t+1)}{16},\qquad
 \boxed{S(a)=\frac\pi2\sqrt{(t-1)^3(3t+1)}.}
 \tag{27}
\]

In particular,

\[
 S(a)=2\pi\sqrt2\,a^{3/2}(1+O(a))\quad(a\downarrow0).
 \tag{28}
\]

A hypothetical monotone embedding of lower-rank coefficients would require

\[
 S(a)\ge\lambda^2S(a/\lambda^2),\qquad0<\lambda<1.
 \tag{29}
\]

The comparison violates this inequality for every fixed \(\lambda<1\) at sufficiently small \(a\). The full rank-optimized expression can also be evaluated exactly. Since

\[
 \frac{S(a)}a
 =\pi\frac{\sqrt{(t-1)(3t+1)}}{t^2},
 \qquad
 \frac{d}{dt}\log\frac{S(a)}a
 =\frac{-3t^2+3t+2}{t(t-1)(3t+1)},
 \tag{30}
\]

its unique maximum occurs at

\[
 t_*=\frac{3+\sqrt{33}}6,
 \qquad a_*=\frac{t_*}{3},
 \qquad \kappa_*:=\frac{S(a_*)}{a_*}
 =\pi\frac{\sqrt{t_*+1}}{t_*^2}.
\]

Therefore

\[
 \boxed{
 \sup_{0<\lambda\le1}\lambda^2S(a/\lambda^2)
 =\begin{cases}
 \kappa_*a,&0<a\le a_*,\\
 S(a),&a\ge a_*.
 \end{cases}}
 \tag{31}
\]

The linear segment in (31) is a diagnostic of the failed rank-monotonicity premise. It is not an authorized enlargement of the gravitational comparison in the question. The actual small-charge coefficient upper bound (3) is already strictly below every fixed positive linear slope for sufficiently small \(a\).

## Character filtration

The accompanying [character derivation](../tmp/rank-character.md) gives a complementary exact rank description. Let \(Z_N\) be the \(U(N)\) integral before the common singlet factor \(S_0=\exp[-\sum_m f_m/m]\). In the ordinary Hall inner product on symmetric functions, let \(\Pi_N\) project onto Schur functions of length at most \(N\), and let \(T_fp_\mu=f_\mu p_\mu\). Then

\[
 I_N=S_0\operatorname{Tr}(\Pi_NT_f),
 \qquad0\le\Pi_N\le\Pi_{N+1}\le1,
\]
\[
 I_{N+1}-I_N
 =S_0\sum_\mu\frac{f_\mu}{z_\mu}
 \sum_{\substack{\lambda\vdash|\mu|\\\ell(\lambda)=N+1}}
 \chi^\lambda(\mu)^2.
 \tag{32}
\]

The projector is positive and independent of fugacity, even when scalar fugacities are complex. Its letter operator and singlet factor retain the original signs, so its operator order does not induce coefficient order. The exact increment starts at physical grading \(2(N+1)\), well below the quadratic target scale. At grading \(O(N^2)\), the required symmetric-function space has dimension \(e^{O(N)}\); this does not bound the signed matrix entries.

Two exact original-coefficient examples make the finite-rank obstruction explicit:

\[
 |c_{N+1}(N+1,1,0,0)|
 =|c_N(N+1,1,0,0)|-1\qquad(N\ge2),
 \tag{33}
\]

and

\[
 c_{N+1}(N,0,0,D)-c_N(N,0,0,D)=-1
 \qquad(N\ge2,\ D\ge1).
 \tag{34}
\]

The first follows from \([u v^0p^0]I_N=(x-x^N)/\prod_{j=2}^N(1-x^j)\). The second follows from the exact Macdonald product

\[
 I_N(x,0,0,p)
 =\prod_{j=2}^N\frac{(p x^{j-1};p)_\infty}{(x^j;p)_\infty},
\]

whose rank ratio begins \(1-x^Np/(1-p)+O(x^{N+1})\). Taking \(D=\lfloor dN^2\rfloor\) in (34) gives a signed decrement at quadratic physical grading, but on a boundary and with amplitude one. Neither example by itself is an entropy result. The interior exponential statement is (13).

## Consequence

Restriction, induction, and block embeddings cannot justify a general subexponential transfer of a lower-rank signed black-hole coefficient to a higher rank. Such a local transfer is contradicted by (13), using the established coefficient inputs alone. The positive character projector in (32) does not repair it, because the physical letter operator is signed.

The reversible Newton norm theorem gives useful control only after maximizing over rank and retaining a scalar prefix. The completed rank-\(N\) trace can be exponentially smaller than that maximum, and (23) proves that this happens through actual cancellation between complete macroscopic layers. Any proposed dominance theorem for one retained layer must therefore include a charge-dependent noncancellation hypothesis; it cannot hold uniformly throughout the domain.

No numerical search, new entropy equality region, or counterexample to the universal gravitational comparison is claimed. The result identifies an unavoidable cancellation mechanism and rules out a tempting structural shortcut at the original quadratic charge scale.
