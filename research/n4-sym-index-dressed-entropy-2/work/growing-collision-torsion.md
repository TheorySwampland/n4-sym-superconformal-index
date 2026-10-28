# Growing collision blocks in the actual torsion image

Date: 2026-10-28. Eleventh analytic batch. Status: complete image, local-window, and Gaussian bounds, awaiting independent review. The unit entry and tenth continuation were read in full. No unchanged certificate was rerun. The original entropy proposition remains unresolved.

The bounded-pole theorem for the actual single-cokernel torsion now permits growing block sizes. If every retained chart block has size at most \(M_N=o(N)\), its complete common image has zero quadratic rate, both in the original local windows and in the entire four-charge Gaussian norm. All scalar normal orders and the prescribed resultant poles remain.

There are also evaluated fixed-fraction exclusions. At \((5,3,3,0)\), removing this image for \(M_N=\lfloor N/10\rfloor\) has local error below \(6.05\) and Gaussian error below \(6.073\) for \(\kappa\ge16\). At \(\alpha_\star=(1,544/3375,544/3375,0)\), the choice \(M_N=\lfloor N/160\rfloor\) gives a coefficient gap below gravity greater than \(21/8000\), and a complete Gaussian gap greater than \(1/600\) for \(\kappa\ge2048\).

The reflected quotient is retained together with the larger-collision torsion. Their cancellation is not replaced by separate positive bounds.

## Exact image and supported kernel

Use the actual torsion complex and its cohomology from [cokernel-torsion-asymptotic.md](cokernel-torsion-asymptotic.md):

\[
T_N=\operatorname{tors}_{R_N}
\left(\mathscr B_N/\mathsf D_1\mathscr B_N\right),
\qquad
R_N=\mathbb C[P_2,\ldots,P_N],
\qquad
\mathsf H_N=H_Q(T_N).
\tag{1}
\]

The full principal-slice algebra \(\mathscr B_N\), every derivative mode, and the complete original differential remain in (1). The cokernel is a module cokernel. The source completion uses

\[
D(a)=a_2+a_3+a_4\ge0.
\tag{2}
\]

Fix \(1\le M\le N\). For each partition
\(\lambda=(n_1,\ldots,n_k)\vdash N\) with \(\max_i n_i\le M\), let \(R_\lambda\) be the ordered factor-coefficient ring, and let

\[
\mathcal R_\lambda=\prod_{i<j}\operatorname{Res}(P_i,P_j),
\qquad
d_\lambda=\deg_x\mathcal R_\lambda
=\sum_{i<j}n_in_j.
\tag{3}
\]

The complete \(Q\)-contraction across distinct spectral blocks commutes with \(\mathsf D_1\) and is linear over the scalar base. It therefore descends to the actual cokernel and its canonical torsion subcomplex. The proof in the preceding note is uniform in the block sizes: the nonlinear cross-block perturbation terminates at fixed \(D\), rather than at a fixed normal order.

Define one common image

\[
V_{N,M}^T
=
\operatorname{im}\left[
\mathsf H_N\longrightarrow
\bigoplus_{\substack{\lambda\vdash N\\\max n_i\le M}}
H_Q(T_\lambda)[\mathcal R_\lambda^{-1}]
\right].
\tag{4}
\]

Let \(Z_{N,>M}\) be the closed scalar-base locus with a characteristic-polynomial root of multiplicity greater than \(M\). The same faithfully flat detection argument gives

\[
\boxed{
0\longrightarrow
\Gamma_{Z_{N,>M}}\mathsf H_N
\longrightarrow\mathsf H_N
\longrightarrow V_{N,M}^T
\longrightarrow0.}
\tag{5}
\]

The supported module in (5) retains arbitrary annihilator order. No reduced collision variety replaces it. The target localizations in (4) are used for detection; no Euler character of an entire localized target is formed.

## Prescribed poles and a full weighted norm

The polynomial Chinese-remainder matrix \(S_\lambda\) has determinant \(\pm\mathcal R_\lambda\). Conjugating one positive-\(D\) coefficient matrix uses at most one factor \(\mathcal R_\lambda^{-1}\). Hence a transverse-degree-\(D\) class in the image has a representative in

\[
\boxed{
\mathcal R_\lambda^{-D}
R_\lambda\otimes\mathscr E_{\lambda,D},}
\tag{6}
\]

before passing to the cokernel and cohomology. Here \(\mathscr E_{\lambda,D}\) is the internal positive-\(D\) coefficient alphabet. This is a bound on representatives of the actual image, not a denominator bound on a chosen primitive.

The scalar ring \(R_\lambda\) has exactly \(N-1\) polynomial generators of positive weights. Therefore, for \(0<r<1\),

\[
Z_{\rm base,\lambda}(r)
\le(1-r)^{-(N-1)}.
\tag{7}
\]

The internal Levi color dimension satisfies

\[
m_\lambda=\sum_i n_i^2-1\le NM-1,
\tag{8}
\]

and the internal positive-\(D\) alphabet has scalar depth at least \(-(M-1)D\). Its complete ordinary letter count at scalar radius one is

\[
\frac{8m_\lambda t}{(1-t)^2}.
\tag{9}
\]

This counts all even and odd letters with parity forgotten only for the upper bound. Replacing exterior factors by polynomial factors yields the source function

\[
F(t)=8\sum_{m\ge1}
\frac{t^m}{m(1-t^m)^2},
\qquad 0<t<1.
\tag{10}
\]

The resultant degree has the uniform bound
\[
d_\lambda
=\frac{N^2-\sum_i n_i^2}{2}
\le e_N:=\frac{N(N-1)}2.
\tag{11}
\]

The scalar pole in (6) and the internal negative scalar weights can consequently be absorbed by replacing \(t\) with
\[
t'=t\,r^{-(e_N+M-1)}.
\tag{12}
\]

At each original charge, the image dimension is at most the dimension of its prescribed representative space. Sum that dimension bound over the full charge array, retaining (7) and (12). There are at most \(2^{N-1}\) partition types. Thus, whenever \(t'<1\),

\[
\boxed{
\sum_a\dim(V_{N,M}^T)_a\,r^{a_1}t^{D(a)}
\le
\frac{2^{N-1}}{(1-r)^{N-1}}
\exp\!\left[(NM-1)F(t')\right].}
\tag{13}
\]

The right side counts actual polynomial scalar numerators with their fixed poles and all source degrees. It includes every negative and positive scalar tail. Passing to the module cokernel, torsion subcomplex, cohomology, and common image can only decrease this representative-space bound.

The common image in (4) keeps the overlap between charts. The direct sum and its partition count in (13) supply only an upper estimate.

## Scalar radius for the pole bound

The degree of a resultant is of order \(N^2\). To make the shift in (12) disappear, use the auxiliary coefficient radius

\[
r_N=e^{-1/N^3},
\qquad
t_N'=t\,r_N^{-(e_N+M_N-1)}.
\tag{14}
\]

Then \(t_N'\to t\) uniformly for \(1\le M_N\le N\), and \(t_N'<1\) eventually for every fixed \(t<1\). The prefactor in (13) has logarithm \(O(N\log(N+1))\).

This choice is used to bound the actual coefficient array in (4). It is not an assertion that pressures on two physical fugacity tori agree. The scalar Cauchy cost on a quadratic-charge window is \(O(N^{-1})\) before division by \(N^2\), so it contributes no limiting rate.

Write
\[
v_{N,M}(a)=\operatorname{sdim}(V_{N,M}^T)_a,
\qquad
\delta=\limsup_N\frac{M_N}{N}.
\tag{15}
\]
Equation (13) proves the entire weighted coefficient estimate

\[
\boxed{
\limsup_N\frac1{N^2}
\log\sum_a|v_{N,M}(a)|r_N^{a_1}t^{D(a)}
\le\delta F(t).}
\tag{16}
\]

An empty or zero image causes no difficulty; the added-one versions below apply without any nonvanishing assumption.

## Original local window and complete Gaussian

Put \(h(\alpha)=\alpha_2+\alpha_3+\alpha_4\). Ordinary four-charge Cauchy weighting in (13), with only polynomially many lattice points in a fixed window, gives

\[
\boxed{
s_+^{V^T}(\alpha)
\le
\max\left\{0,\inf_{0<t<1}
\left[-h(\alpha)\log t+\delta F(t)\right]\right\}.}
\tag{17}
\]

The bound uses the original order of limits: all integer ranks first, then the shrinking window.

For the complete Gaussian, set
\[
\ell_N=(N^{-3},-\log t,-\log t,-\log t).
\]
The full weighted \(\ell^2\) norm is bounded by the weighted \(\ell^1\) norm in (13) times

\[
\exp\left[
\sup_a\left\{
\ell_N\cdot a
-\frac{\kappa}{N^2}|a-N^2\alpha|_2^2
\right\}\right]
=
\exp\left[
N^2\left(
\ell_N\cdot\alpha+\frac{|\ell_N|_2^2}{4\kappa}
\right)\right].
\tag{18}
\]

Consequently

\[
\boxed{
g_\kappa^{V^T,+}(\alpha)
\le
\max\left\{0,\inf_{0<t<1}
\left[
-h(\alpha)\log t+\delta F(t)
+\frac{3\log^2t}{4\kappa}
\right]\right\}.}
\tag{19}
\]

No charge cutoff appears in (18)–(19). In particular they control the complete four-charge Gaussian tail.

If \(M_N=o(N)\), first fix \(t<1\) in (16) and take the rank limit. Then let \(t\uparrow1\) in (17) and (19). This proves

\[
\boxed{
s_\pm^{V^T}(\alpha)=0,
\qquad
G_{N,\kappa}^{V^T}(\alpha)\longrightarrow0
\quad(\kappa>0).}
\tag{20}
\]

Thus every submacroscopic block family, with all normal orders and all chart overlaps, can be removed from the actual torsion cohomology at zero original local and Gaussian error.

## Fixed benchmark exclusion

At \(\alpha_*=(5,3,3,0)\), choose
\[
M_N=\max\{1,\lfloor N/10\rfloor\},\qquad t=1/2.
\tag{21}
\]

The previously evaluated bound in [nilpotent-local-algebra.md](nilpotent-local-algebra.md) is \(H(1/2)<37/4\), with \(F=2H\). It gives
\[
F(1/2)<37/2.
\tag{22}
\]
That unchanged rational certificate is used here without rerunning it. Equations (17), (19), and \(\log2<7/10\) give

\[
\boxed{
s_+^{V^T}(\alpha_*)
<6\log2+\frac{37}{20}
<\frac{121}{20}=6.05,}
\tag{23}
\]

\[
\boxed{
g_\kappa^{V^T,+}(\alpha_*)
<
\frac{121}{20}+\frac{147}{400\kappa}
\le\frac{38867}{6400}<6.073<S_*,
\quad\kappa\ge16.}
\tag{24}
\]

The target is \(S_*=\pi\sqrt{15}/2\). The error is strictly below it in both original local and complete Gaussian senses.

## Fixed small-charge exclusion

At
\[
\alpha_\star=
\left(1,\frac{544}{3375},\frac{544}{3375},0\right),
\qquad
h_\star=\frac{1088}{3375},
\qquad
S_\star=\frac{8\pi\sqrt2}{75},
\tag{25}
\]
choose
\[
M_N=\max\{1,\lfloor N/160\rfloor\},
\qquad t=1/4.
\tag{26}
\]

The first two terms of (10) are \(32/9\) and \(64/225\), whose sum is \(96/25\). For \(m\ge3\), put \(s=4^{-m}\le1/64\). Then
\[
\frac{8s}{(1-s)^2}\le\frac{32768}{3969}s,
\qquad
\sum_{m\ge3}\frac{4^{-m}}m\le\frac1{144}.
\]
Hence
\[
\boxed{
F(1/4)
\le\frac{96}{25}+\frac{2048}{35721}
<\frac{39}{10}.}
\tag{27}
\]
The last comparison is \(2048/35721<3/50\), or \(102400<107163\).

Thus the complete raw weighted-array allowance in (16) is below
\[
\frac1{160}F(1/4)<\frac{39}{1600}.
\tag{28}
\]

The saved [gravitational allowance](scalar-pressure-tolerance.md), equation (15), proves
\[
S_\star-h_\star\log4>\frac{27}{1000}.
\tag{29}
\]
Combining (17), (27), and (29) gives

\[
\boxed{
S_\star-s_+^{V^T}(\alpha_\star)
>
\frac{27}{1000}-\frac{39}{1600}
=\frac{21}{8000}.}
\tag{30}
\]

For \(\kappa\ge2048\), use \(\log4<7/5\) in (19). The complete Gaussian gap satisfies

\[
\begin{aligned}
S_\star-g_\kappa^{V^T,+}(\alpha_\star)
&>
\frac{21}{8000}-\frac{147}{100\kappa}\\
&\ge
\frac{1953}{1024000}
>\boxed{\frac1{600}}.
\end{aligned}
\tag{31}
\]

These are bounds for the full image array and its entire Gaussian norm. They do not come from a selected scalar-phase arc.

## Signed replacement and exact error

Let
\[
\mathsf K_{N,>M}
=\Gamma_{Z_{N,>M}}\mathsf H_N,\qquad
k_{N,>M}(a)=\operatorname{sdim}(\mathsf K_{N,>M})_a.
\tag{32}
\]
The exact sequence (5) gives
\[
\tau_N=k_{N,>M}+v_{N,M}.
\tag{33}
\]

Let \(\sigma_N\) be the actual signed \(Q\)-Euler array of the reflected free quotient in the single-operator cokernel. The complete identity from [gauss-law-correction-entropy.md](gauss-law-correction-entropy.md) is
\[
\mathcal I_N
=\mathcal E_N^{(1)}
+x^{-1}(\sigma_N+\tau_N).
\tag{34}
\]
Its auxiliary term \(\mathcal E_N^{(1)}\) has zero original local and complete Gaussian rate. Define one retained signed array
\[
\boxed{
\mathcal R_{N,M}
=x^{-1}\bigl(\sigma_N+k_{N,>M}\bigr).}
\tag{35}
\]
Then
\[
\mathcal I_N-\mathcal R_{N,M}
=\mathcal E_N^{(1)}+x^{-1}v_{N,M}.
\tag{36}
\]

The fixed scalar shift in (36) changes none of the limiting error bounds. The two error terms are combined by the triangle inequality; no choice of representatives or independent positive summand is introduced.

For \(M_N=o(N)\), (20) proves equality of both original local rates with those of (35), and convergence of the difference of their complete Gaussian logarithms to zero at every fixed strength.

For the fixed fractions (21) and (26), the error bounds are positive but strictly below the corresponding gravitational target. Therefore each original equality test is equivalent to the same equality test for (35), by the two window triangle inequalities with the original added one. The Gaussian tests likewise transfer above their displayed error ceilings. No unconditional equality of rates below those ceilings is asserted.

The reflected quotient and the larger-collision torsion stay together. The error analysis does not identify either retained summand's entropy with the index, and it does not transport an unrelated phase, gauge, flavor, or divisor cutoff into (35).

## Remaining estimate and source

The new result controls all source degrees through a full weighted norm and permits collision blocks that grow with rank. Its scalar regulator is chosen to absorb the complete prescribed resultant pole. It retains every normal order and the exact common-image overlap.

The signed rate of (35) remains unestimated at both targets. In particular, this note does not improve the upper cap for the entire original index, establish a new lower rate, or prove a counterexample.

* [cokernel-torsion-asymptotic.md](cokernel-torsion-asymptotic.md) supplies the actual \(Q\)-torsion object, equivariant contraction, prescribed pole \(\mathcal R_\lambda^{-D}\), and finite-charge image construction.
* [gauss-law-correction-entropy.md](gauss-law-correction-entropy.md) supplies the exact one-constraint decomposition and evaluated zero-rate auxiliary error.
* [nilpotent-local-algebra.md](nilpotent-local-algebra.md) supplies the unchanged \(t=1/2\) rational source bound.
* [scalar-pressure-tolerance.md](scalar-pressure-tolerance.md) supplies the saved small-target gravitational allowance.
* Equations (13)–(20), the growing supported-kernel transfer, and the evaluated fixed-fraction bounds (23)–(31) are the new deductions here.
