# Weight and parity in the retained collision sector

Date: 2026-10-28. Seventh analytic batch. Status: exact supermodule structure and a macroscopic parity obstruction, awaiting independent review. The entry, current report, and the requested collision, flavor, parity, BMN, and DT notes were read in full. No numerical calculation, independent review, report edit, or commit was performed.

The actual retained collision/normal/flavor sector has positive and negative rectangular signed multiplicities of the full ordinary-core exponential size within a fixed finite number of neighboring determinant powers. This holds for the same collision and normal cutoffs used at the dressed benchmark, at a sufficiently large inherited ordinary-core density. It rules out a charge-character parity law for that actual sector in an intensive neighborhood of this density, even if the character and overall parity depend on rank. The finite-offset argument alone does not assert opposite-parity classes at one identical highest weight; [collision-translation-parity.md](collision-translation-parity.md) supplies the separate translation argument that aligns them.

The full complex also carries a polynomial \(GL(2|3)\) action. Its odd rank-one subalgebras give exact parity pairings inside the collision/normal space, and a rank-two odd differential excludes column covariant summands. Typical hook characters, however, have an exact Berezinian cancellation after the physical charge quotient. Thus purity or positivity of individual covariant multiplicity channels would still not by itself control the completed index. No new entropy region or benchmark rate is established.

## Actual space and grading

Retain exactly the choices from [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md):

\[
M_N=\max\{1,\lfloor N/14\rfloor\},\qquad
\mathcal P_N=\{\pi:\dim\mathfrak l_\pi\le N^2/24\},\qquad
R_N=\lfloor N^2/10\rfloor,
\]
\[
F_N=C_N\cap\bigcap_{\pi\in\mathcal P_N}J_\pi^{R_N+1},
\qquad
\mathcal J_N=K_{N,>M_N}\cap\operatorname{im}[H(F_N)\to H_N].
\tag{1}
\]

Every \(J_\pi\) is the full off-block coefficient ideal, including all derivative species. For the fixed positive \(\delta\) chosen in [signed-character-lower.md](signed-character-lower.md), put

\[
\mathcal J_N^{\rm high}
=P_{>\lfloor\delta N^2\rfloor}\mathcal J_N,
\tag{2}
\]

where \(P\) retains effective flavor determinant depth \(d_{\rm fl}(\lambda,v)=\min(\lambda_3,\lambda_3+v)\).

Use the fine degrees and total coordinate degree

\[
(n_1,n_2,n_3;r,s),\qquad
a_i=n_i+s,\qquad v=r-s,\qquad
h=n_1+n_2+n_3+r+s.
\tag{3}
\]

Let \(\ell\) be CE degree. The positive physical grade is \(j=2h+r+s\), so all fixed-degree constructions below are finite. Physical parity is exactly

\[
\boxed{(-1)^F=(-1)^{\ell+n_1+n_2+n_3}
=(-1)^{\ell+h+v}.}
\tag{4}
\]

The CE differential preserves \(h\) and all five fine degrees and raises \(\ell\) by one.

## Polynomial supermodule

Let \(V=\mathbb C^{2|3}\), with even coefficient weights \(p,q\) and odd coefficient weights \(x_1,x_2,x_3\). The formal coordinates of
\(A=\mathbb C[z_+,z_-]\otimes\Lambda(\theta_1,\theta_2,\theta_3)\)
carry the dual action. Linear supercoordinate changes preserve its augmentation and multiplication, and hence act on the current Lie superalgebra and relative CE complex. Odd generators supercommute with the CE differential.

All maps defining \(K_{N,>M_N}\) act on color alone. The normal ideals in (1) retain every coefficient species, so linear changes of those species preserve the ideals and their powers. Consequently

\[
\boxed{\mathcal J_N\text{ is a }GL(2|3)\text{ supermodule,
graded by }(\ell,h).}
\tag{5}
\]

The high-depth projection (2) is an even-subgroup projection; it is not asserted to commute with every odd generator.

At fixed \((\ell,h)\), \(\Pi^\ell C_N^\ell[h]\) is a subquotient of a finite sum of \(V^{\otimes h}\). Each coefficient space of coordinate degree \(d\) is dual to \(\operatorname{Sym}_{\rm s}^d(V^*)\), and every cochain is obtained by graded symmetrization of their tensor products. Gauge invariants preserve this assertion.

The homogeneous polynomial Schur superalgebra is semisimple in characteristic zero; see [Hemmer–Kujawa–Nakano, Theorem 1.3.1(a) and its proof](https://arxiv.org/pdf/math/0411390). Therefore the actual space in (5) has a decomposition

\[
\mathcal J_N^\ell[h]\cong
\Pi^\ell\!
\bigoplus_{\substack{\mu\vdash h\\\mu_3\le3}}
M_{N,\mu}^\ell\otimes\mathbb S_\mu(V),
\qquad \dim M_{N,\mu}^\ell\ge0.
\tag{6}
\]

The multiplicity spaces are even; the canonical parity in \(\mathbb S_\mu(V)\) is the number of odd coefficient entries modulo two. The covariant hook indexing and character formula are described in [Molev, arXiv:1010.0463v2, Section 2 and Corollary 4.20](https://arxiv.org/html/1010.0463v2#S2).

Semisimplicity does not remove the CE alternation: the signed multiplicity of a hook is \(\sum_\ell(-1)^\ell\dim M_{N,\mu}^\ell\). It also does not remove the subsequent identification of different fine coordinate degrees by \(pq=x_1x_2x_3\).

## Exact odd pairing

Let \(E_{\alpha i}\), \(\alpha\in\{+,-\}\), replace an odd coefficient basis vector \(\theta_i\) by the even vector \(z_\alpha\), and let \(F_{i\alpha}\) perform the reverse replacement. They induce odd maps on \(\mathcal J_N\) satisfying

\[
E_{\alpha i}^2=F_{i\alpha}^2=0,\qquad
\{E_{\alpha i},F_{i\alpha}\}
=N_{z_\alpha}+N_{\theta_i}.
\tag{7}
\]

The anticommutator has the following physical-charge eigenvalues:

\[
N_{z_+}+N_{\theta_i}=a_i+v,\qquad
N_{z_-}+N_{\theta_i}=a_i.
\tag{8}
\]

When that value is positive, the \(E_{\alpha i}\)-complex contracts by \(F_{i\alpha}/(N_{z_\alpha}+N_{\theta_i})\). In particular every nonzero vector has a nonzero opposite-parity image under at least one of \(E_{\alpha i},F_{i\alpha}\).

Their physical charge shifts are

\[
\operatorname{wt}(E_{+i})=p/x_i,\qquad
\operatorname{wt}(E_{-i})=q/x_i,
\tag{9}
\]

with inverse shifts for \(F\). These are exact pairings between neighboring charges, not odd operators at one fixed original charge.

For a physical rectangular flavor component \((k,k,k),v=0\), all six eigenvalues in (8) equal \(k\). Its possible one-step odd images are:

| Operator family | Flavor highest weight | Spin difference | Effective depth |
| --- | --- | --- | --- |
| \(E_{+i}\) | \((k,k,k-1)\) | \(1\) | \(k-1\) |
| \(F_{i+}\) | \((k+1,k,k)\) | \(-1\) | \(k-1\) |
| \(E_{-i}\) | \((k+1,k+1,k)\) | \(-1\) | \(k-1\) |
| \(F_{i-}\) | \((k,k-1,k-1)\) | \(1\) | \(k-1\) |

This follows by tensoring \(\det^k\) with \(V_3^*,V_3,\det V_3\otimes V_3^*,V_3\otimes\det^{-1}V_3\), respectively. Thus every nonzero image remains in \(\mathcal J_N^{\rm high}\) once \(k-1>\lfloor\delta N^2\rfloor\).

## Column exclusion in the actual kernel

Define

\[
d=E_{+1}+E_{-2},\qquad h'=F_{1+}+F_{2-}.
\]

Then

\[
d^2=(h')^2=0,\qquad
\{d,h'\}=N_{z_+}+N_{z_-}+N_{\theta_1}+N_{\theta_2}.
\tag{10}
\]

Every positive-degree part is \(d\)-acyclic. The degree-zero part contains only the coefficient of \(\theta_3\), namely one undifferentiated scalar. Its gauge-invariant cohomology is the scalar invariant ring and injects into Cartan restriction. Since \(\mathcal J_N\) lies in the Cartan restriction kernel, that degree-zero part vanishes as well. Hence

\[
\boxed{H(\mathcal J_N,d)=0.}
\tag{11}
\]

On \(V\), the same differential has cohomology the odd line spanned by \(\theta_3\). Tensor products and Young idempotents commute with cohomology over \(\mathbb C\), so

\[
H(\mathbb S_\mu(V),d)
=\mathbb S_\mu(\mathbb C^{0|1}).
\]

This is nonzero exactly when \(\mu\) is a column. Using (6) gives the kernel-specific restriction

\[
\boxed{M_{N,(1^h)}^\ell=0\qquad\text{for every }h,\ell.}
\tag{12}
\]

It does not exclude all atypical covariant modules. Column modules themselves have effective physical determinant depth at most one, because
\(\Lambda_{\rm s}^hV=\bigoplus_{r=0}^2\Lambda^r\mathbb C^2\otimes\operatorname{Sym}^{h-r}\mathbb C^3\).
Thus (12) is real structure in the supported cohomology, but it does not evaluate the high-depth entropy.

## Physical cancellation of typical hooks

Suppose \(\mu\) contains the \(2\times3\) rectangle, and set

\[
\alpha=(\mu_1-3,\mu_2-3),\qquad
\beta=(\mu'_1-2,\mu'_2-2,\mu'_3-2),\qquad
\mathcal R(p,q;x)=\prod_{i=1}^3(p-x_i)(q-x_i).
\tag{13}
\]

The hook factorization, with odd variables negated, reads

\[
\boxed{\operatorname{sch}\mathbb S_\mu(V)
=(-1)^{|\beta|}\mathcal R(p,q;x)
s_\alpha(p,q)s_\beta(x).}
\tag{14}
\]

The ordinary factorization is [Moens–Van der Jeugt, Proposition 4.5](https://www2.math.ethz.ch/EMIS/journals/JACO/Volume17_3/l66lh57578211177.fulltext.pdf), following Berele–Regev. Its six linear factors are independent of gauge rank.

If \(\beta_3\ge1\), let \(\nu\) be the typical hook with
\(\alpha_\nu=\alpha+(1,1)\) and \(\beta_\nu=\beta-(1,1,1)\). Then

\[
\boxed{\operatorname{sch}\mathbb S_\nu(V)
=-\frac{pq}{x_1x_2x_3}\,
\operatorname{sch}\mathbb S_\mu(V).}
\tag{15}
\]

The physical relation makes these characters exact negatives. Explicitly, for \(A\ge0,B\ge1\),

\[
\mu=(A+3,A+3,3^B),\qquad
\nu=(A+4,A+4,3^{B-1})
\tag{16}
\]

both have ordinary dimension \(64\), and their physical supercharacters are

\[
(-1)^B(x_1x_2x_3)^{A+B}\mathcal R(p,q;x)
\quad\text{and its negative}.
\tag{17}
\]

Taking \(A+B\asymp N^2\) places their terms at macroscopic effective determinant depth. Thus even nonnegative multiplicities for individual typical hooks, placed in one common CE parity, would not imply a physical signed lower bound. Fine degrees separated by a Berezinian shift can cancel.

This is a representation-ring obstruction; occurrence of both modules in \(\mathcal J_N\) is not asserted. It identifies an operation that a hook-purity argument must still control. The usual character Adams operation \(\psi^m(X^a)=X^{ma}\) preserves this cancellation, because the physical Berezinian remains one after every Adams substitution. An operation on the already-quotiented coherent character cannot recover its missing fine-degree separation.

## Fixed-cut quotient at an ordinary-core density

The macroscopic sign result below uses precisely the space (1), not a reparameterized small-collision kernel.

At an equal-electric ordinary-core point \(\alpha=(a,a,a,0)\), the existing general quotient bounds in [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md) give

\[
E_{\rm coll}(a)\le
\left(\frac{216\zeta(3)}{14}\right)^{1/3}a^{2/3},
\]
\[
E_{\rm norm}(a)\le
\left[216\zeta(3)\left(\frac1{24}+\frac1{400}\right)\right]^{1/3}a^{2/3}
+\frac1{10}\log400.
\tag{18}
\]

These are bounds for the ordinary dimension of the actual discarded quotient, hence also for its signed highest-weight multiplicities. They use the existing sharp alphabet constant \(8\zeta(3)/9\) and the fixed normal marker \(1/400\).

On the equal-charge ordinary black-hole sheet,

\[
S(a)=C_{\rm BH}a^{2/3}+O(a^{1/3}),\qquad
C_{\rm BH}=\pi\sqrt3\,2^{-1/3}.
\tag{19}
\]

For example, the sheet parametrization
\(a=u^2(u-1)/2\),
\(S=\pi(u-1)^{3/2}\sqrt{3u+1}/2\)
proves (19) directly. Both leading constants in (18) are strictly below \(C_{\rm BH}\): using \(\zeta(3)<2,\pi>3,\sqrt3>1\), their cubes are less than \(216/7\) and \(477/25\), while \(C_{\rm BH}^3>81/2\).

The sufficiently small-temperature ordinary-core family in [flavor-asymptotic.md](flavor-asymptotic.md) has \(a\to\infty\). Choose one fixed point \(\alpha_0=(a_0,a_0,a_0,0)\) in that family such that

\[
E_0:=\max\{E_{\rm coll}(a_0),E_{\rm norm}(a_0)\}
<S_0:=\widehat s_{\rm dress}(\alpha_0),
\qquad a_0>\delta+1.
\tag{20}
\]

The fixed benchmark cutoffs therefore leave an exponentially smaller ordinary quotient at this point. No new geometric estimate is used in (18); the bounds already available for (1) are simply evaluated in the established ordinary-core family.

## Finite-offset opposite-sign theorem

Let \(L=N^2-1\) and let \(k_N\) be the nearest integer to \(La_0\). The complete two-saddle formula from [flavor-asymptotic.md](flavor-asymptotic.md) gives, for every fixed finite set of offsets \(q\),

\[
m_N((k_N+q)^3,0)
=A_{N,q}\left[
\cos(\varphi_N+q\omega)
+O\!\left(\frac{\varepsilon_\beta}{\kappa_{\rm fl}(\beta)}\right)
+o_\beta(1)\right],
\tag{21}
\]
\[
A_{N,q}>0,\qquad
A_{N,q}\asymp_\beta N^{-9}e^{LS_0},\qquad
\omega=2\pi-3\theta_e
=\frac{2\beta}{\sqrt3}+O(\beta^2)>0.
\tag{22}
\]

The cited derivation stated two offsets. Its proof is uniform on every fixed finite set: the charge offsets remain bounded, the same polynomial-weighted Gaussian dominated convergence applies, and the complementary full-index phase gap is unchanged. This extension uses no derivatives of the amplitude error. The underlying complete contour theorem is inherited at the pinned source's recorded evidence status, not independently re-established here.

Choose the fixed \(\beta\) sufficiently small that \(0<\omega<\pi/6\), (20) holds, and its exponentially small amplitude error is below a fixed fraction of \(1/2\). Put

\[
Q_\beta=\left\lfloor\frac{2\pi}{\omega}\right\rfloor+1.
\tag{23}
\]

The phases \(\varphi_N+q\omega\), \(0\le q\le Q_\beta-1\), have circular gaps at most \(\omega\). One is within \(\omega/2\) of zero and one within \(\omega/2\) of \(\pi\). Including the next offset after the near-zero point gives
\(q_+,q_++1,q_-\in\{0,\ldots,Q_\beta\}\) for which

\[
\cos(\varphi_N+q_+\omega)>\tfrac12,\qquad
\cos(\varphi_N+(q_++1)\omega)>\tfrac12,\qquad
\cos(\varphi_N+q_-\omega)<-\tfrac12.
\tag{24}
\]

The offsets may depend on rank, but their allowed set is fixed before \(N\to\infty\). Equations (21)–(24) then hold with a uniform nonzero signed margin for every sufficiently large integer rank.

The common quotient \(H_N/\mathcal J_N\) contributes at most \(e^{(E_0+o(1))N^2}\) to each of these signed highest-weight multiplicities. Every displayed rectangle belongs to (2) for large \(N\). Subtracting the strictly smaller quotient error therefore proves that some \(c_\beta>0\), independent of rank, satisfies

\[
\boxed{
\begin{aligned}
m_{\mathcal J_N^{\rm high}}((k_N+q_+)^3,0)
&\ge c_\beta N^{-9}e^{LS_0},\\
m_{\mathcal J_N^{\rm high}}((k_N+q_++1)^3,0)
&\ge c_\beta N^{-9}e^{LS_0},\\
m_{\mathcal J_N^{\rm high}}((k_N+q_-)^3,0)
&\le-c_\beta N^{-9}e^{LS_0}.
\end{aligned}}
\tag{25}
\]

This is an actual macroscopic signed statement about the retained collision/normal/flavor sector with the fixed benchmark cuts. Both parity populations have exponential size across these finitely many weights. The finite-offset proof alone does not place them at one identical \((\lambda,v)\); [collision-translation-parity.md](collision-translation-parity.md) uses injective even translations to do so.

## No charge-character parity law

No rank-dependent character \(\chi_N:\mathbb Z^4\to U(1)\) and overall parity \(\epsilon_N\in\{\pm1\}\) can make every state in the actual retained space in an intensive neighborhood of \(\alpha_0\) obey

\[
(-1)^F=\epsilon_N\chi_N(a).
\tag{26}
\]

Indeed, choose a nonzero vector in one of the deep rectangular components of (25). Each anticommutator (8) is the positive scalar \(k_N+O(1)\). At least one map in each odd pair has a nonzero image. The table after (9) keeps every such image in \(\mathcal J_N^{\rm high}\), and its physical displacement is bounded, so all remain in any fixed intensive neighborhood for large rank.

The odd parity change requires

\[
\chi_N(p/x_i)=\chi_N(q/x_i)=-1\qquad(i=1,2,3).
\tag{27}
\]

Writing \(t_i=\chi_N(x_i)\), these conditions give
\(t_1=t_2=t_3=t\) and \(\chi_N(p)=\chi_N(q)=-t\).
The physical balance relation gives \(t^2=t^3\), and hence

\[
\boxed{\chi_N(x_i)=1,\qquad
\chi_N(p)=\chi_N(q)=-1,\qquad
\chi_N(a)=(-1)^{a_4}.}
\tag{28}
\]

All rectangles in (25) have spin difference zero, so (26) would give all their signed multiplicities the same sign \(\epsilon_N\). Equation (25) contradicts this.

There is a narrower obstruction requiring no state-level parity premise: no determinant-depth phase can align all the rectangular signed multiplicities in (25). Two adjacent positive values force that phase to be one, after allowing any overall phase; the negative value then contradicts nonnegativity. This statement is about the rectangular multiplicity sequence, not an identification of it with individual original weight coefficients.

In particular the natural degree-parity purity condition

\[
\ell+h\equiv c_N\pmod2
\tag{29}
\]

fails in the actual retained sector at the macroscopic entropy scale. By (4), it would imply precisely (26) with (28). Arbitrary nonlinear parity labels for individual irreducible components are not excluded by this argument.

## Coherent weight and Hodge scope

Suppose a diagonal additive weight is assigned to coefficient generators and the full CE differential is required to preserve it. The quadratic CE terms force

\[
\boxed{w_{r,s,I}
=r\,w_{z_+}+s\,w_{z_-}
+\sum_{i\in I}w_{\theta_i}.}
\tag{30}
\]

Every nonconstant monomial in \(A\) is a product of primitive coordinates; splitting that product in the CE differential imposes additivity, proving (30) by induction. There is no independent letter-number term when the differential has weight zero. A weight descending to the physical four charges must further satisfy
\(w_{z_+}+w_{z_-}=\sum_iw_{\theta_i}\).

For example, giving each primitive coordinate Tate weight two makes every fine \(h\)-piece a split Tate space of weight \(2h\), independently of \(\ell\). This bookkeeping construction respects the differential and its color-defined subquotients. It is not an identification with the mixed Hodge structure of a vanishing-cycle object. Its purity alone does not determine physical parity. A stronger purity tying CE degree to half that weight would imply (29), which is incompatible with (25).

The same distinction remains in coherent \(K\)-theory. The actual Euler character is a virtual class, and (15) gives an explicit kernel of its physical character map at arbitrary macroscopic depth. Every character Adams operation preserves that kernel. A useful new coherent or Hodge theorem must therefore control the actual alternating multiplicities across the fine-degree/Berezinian identifications. Coordinate weights, external semisimplicity, and ordinary DT purity do not supply that control.

The results here retain the full derivative completion and require no quantum-survival assumption. The new concrete conclusions are the supported column exclusion (12), exact physical hook cancellation (15), and actual macroscopic sign/purity obstruction (25)–(29). They do not evaluate the remaining dressed-benchmark entropy.
