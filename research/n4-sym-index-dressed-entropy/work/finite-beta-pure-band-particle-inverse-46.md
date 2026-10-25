# Particle inverse for the pure-band contour

Date: 2026-10-25. The new pure-band continuum has no nontrivial optical cell in its bulk. Its actual quantile Jacobian satisfies a rank-uniform weighted Gårding estimate, including every alternating logarithmic junction. Native continuum injectivity then removes the lower-order term and gives an exact particle Newton correction at every sufficiently large integer rank.

The unresolved hypothesis is the complex filling-period matrix identified in [the native period-kernel reduction](finite-beta-pure-contour-period-kernel-46.md). The identity real Jacobian used to make filling periods real does not establish this hypothesis. The result below isolates that finite-dimensional obstruction; it does not reuse the earlier multi-color Bloch assumption or claim that the new obstruction has already been eliminated.

## Actual array and norm

Fix a sufficiently large stage \(M\) of [the complete positive pure-band construction](finite-beta-pure-band-positive-contour-45.md). The physical regulator is \(\delta_N=\beta/N^2\). The continuum contour and its positive mass parametrization are taken at that regulator, with all physical source modes retained. Their fixed-stage constants are uniform as \(\delta_N\to0\).

Let \(z_M(t)\) denote the folded cumulative parametrization and \(q_M(t)\in\{0,1\}\) its band color. The lifted continuum coordinate is \(r_M(t)=z_M(t)-q_M(t)\). Let \(T_j\) be the finitely many logarithmic seam masses. Use a uniform circular mass grid

\[
t_i=\frac{i+\alpha_N}{N},\qquad 0\le i<N,
\tag{1}
\]

where \(\alpha_N\) lies at the midpoint of the largest circular gap among the phases \(NT_j\bmod1\), including the wrapped base point if desired. The phase-gap construction gives

\[
N\operatorname{dist}_{\mathbb T}(t_i,T_j)\ge c_M>0
\quad\text{for every seam and every rank}.
\tag{2}
\]

Set \(r_i^0=r_M(t_i)\), followed by a common translation making \(\sum_i r_i^0=0\). Every pair difference, and hence every physical force, is unchanged by that translation. Band counts differ from \(N\) times their continuum mass by at most one. In particular neither irrational fillings nor odd ranks impose a divisibility restriction.

Let \(g_i\) be the short folded chord from \(z_M(t_i)\) to \(z_M(t_{i+1})\), with the periodic lift on the last edge. Put \(a_i=Ng_i\). Define

\[
X_N(u)=\left(\sum_i\left|\frac{u_{i+1}-u_i}{g_i}\right|^2\right)^{1/2},
\qquad
Y_N(f)=\left(\sum_i|a_i f_i|^2\right)^{1/2}.
\tag{3}
\]

These are unnormalized square-sum norms. In a fixed seam collar, if \(j_i\) is distance from the seam in mass labels, then

\[
|a_i|\asymp_M b_i,
\qquad b_i=\left[1+\log\frac{N}{1+j_i}\right]^{-1}.
\tag{4}
\]

On the remaining compact part one can take \(b_i=1\). The actual shortest band has mass comparable to \(M^{-2}\), but it is a fixed positive mass when \(M\) is fixed. Choose all collars and rank thresholds after choosing this stage.

## Quantile geometry at both signs of seam

At a true seam, the complete density has a common nonzero logarithmic coefficient on the two incident bands:

\[
\rho(z)=C_j\Log(z-z_j)+D_{j,\pm}
+O_M((z-z_j)\Log(z-z_j)),\qquad C_j\ne0.
\tag{5}
\]

The two germs are the prescribed physical continuations. Their bounded finite parts need not be assumed equal for the estimates below. Alternating charge changes the phase of \(C_j\), not the logarithmic order. Integrating (5) and inverting the positive mass gives

\[
z_M(T_j+s)-z_j
=\frac{s}{C_j\log|s|}
\left[1+O_M\left(\frac{\log\log(e/|s|)}{\log(e/|s|)}\right)\right].
\tag{6}
\]

The bounded phase constants are included in the error. The derivatives on the two sides have the same leading complex direction. Their relative radial derivative is \(O_M(1/[|s|\log(e/|s|)])\). Thus, after a fixed rotation, every sufficiently small seam collar lies in a common acute chord cone.

The phase separation (2) makes these statements uniform at the first few discrete rows. The dimensionless gaps in a collar of mass radius \(\delta\) have the slow radial bounds

\[
\left|\frac{a_{i+k}}{a_i}-1\right|
\le C_M\epsilon\frac{|k|}{1+|i|}
\quad\left(|k|\le\frac{1+|i|}{2}\right),
\tag{7}
\]

and the corresponding long-range Potter bound, with

\[
\epsilon\le\frac{C_M}{1+\log(1/\delta)}+o_N(1).
\tag{8}
\]

Equal-radius gaps on the two sides differ by \(O_M(\epsilon)\). This follows directly from (6), even with unequal bounded finite parts and an arbitrary compact seam phase. No optical displacement is present.

Global simplicity and the endpoint cone give the chord and path estimates used in the [weighted nonlinear calculation](finite-beta-weighted-strain-residual-42.md). If \(m\le N/2\) is circular label distance, there is a logarithmic factor \(\Lambda_{ik}\ge1\) such that

\[
|z_i-z_k-n|\ge\frac{c_Mm}{N\Lambda_{ik}},
\qquad
\sum_{e\in[i,k)}|g_e|\le\frac{C_Mm}{N\Lambda_{ik}},
\qquad b_i b_e\Lambda_{ik}^2\le C_M.
\tag{9}
\]

Here \(n\) is the nearest integer and the sum follows a shortest mass-label path. Within a seam collar choose the local logarithmic factor; outside a common collar, compact separation allows \(\Lambda_{ik}=1\) after changing the fixed-stage constant. These statements include the wrapped regular point and the shortest pure bands.

## Unconditional weighted Gårding estimate

Let \(F_N\) be the complete normalized pair force at \(r^0\), and \(J_N=DF_N(r^0)\). The leading near-diagonal part is the rational derivative

\[
(J_N^{\rm rat}u)_i
=-\frac2N\sum_{k\ne i}\frac{u_i-u_k}{(z_i-z_k-n_{ik})^2}.
\tag{10}
\]

Every other cotangent image, the Gaussian term, and the complete analytic source are order-zero operators in the localization below. Integer color lifts only alter those bounded analytic coefficients; the rational singularity uses the folded chord.

For a uniform one-particle lattice, writing the displacement in adjacent strains gives the convolution multiplier

\[
\frac{2\pi|\theta|-\theta^2}{e^{i\theta}-1},
\qquad -\pi\le\theta\le\pi,
\tag{11}
\]

up to an irrelevant sign. Its modulus is at least \(\pi\). Uniform complex rotation or scale cancels when the row is multiplied by its gap. There is no optical block or additional frozen spectral hypothesis.

On an endpoint collar, the strain-kernel comparison in [the actual weighted inverse](finite-beta-actual-weighted-strain-inverse-42.md), equations (5)–(13), applies directly to (7)–(8). That comparison permits an arbitrarily large ratio of logarithmic gap amplitudes: its weighted Schur bound is \(O(\epsilon)\), rather than a bound involving the smallest gap. First choose \(\delta\) so that this perturbation is smaller than the lower bound in (11), then choose \(N\) large. The resulting localized inverse is uniform in rank and in the compact phase set from (2).

On a compact band interior, freeze the tangent and use the same one-particle multiplier (11). Curvature errors and smooth cutoffs give bounded order-zero terms. This is the scalar specialization of the bulk strain localization; no cell continuation or remainder catalog is used. For a fixed smooth mass cutoff, the inverse-square kernel multiplied by the cutoff difference is a discrete Hilbert kernel plus a summable error, so its weighted commutator is bounded on \(\ell^2\).

A finite partition of unity over all bands and collars therefore proves

\[
\boxed{
X_N(u)\le C_M\left[Y_N(J_Nu)+\|u\|_{\ell^2}\right].
}
\tag{12}
\]

This estimate is unconditional for the new pure-band contour. The number of patches and their constants may depend on the stage. All fixed-stage band widths, including those of order \(M^{-2}\), are retained. No lower-order term has yet been discarded.

## The precise continuum hypothesis

Let \(\mathcal L_M\) be the native complete linearized force on the limiting \(\delta=0\) positive contour, with the pure color of every band fixed. Use its global symmetric weak equation, allowing a mass-\(L^2\) displacement and keeping the finite-part conditions at every logarithmic seam. The remaining hypothesis is

\[
\boxed{
\mathcal L_Mu=0,\qquad \int_0^1u(t)dt=0
\quad\Longrightarrow\quad u=0.
}
\tag{13}
\]

The [native period-kernel note](finite-beta-pure-contour-period-kernel-46.md) reduces (13) to the actual complex filling-period differential, with translation removed and the trace centroid retained. Its signed charges are \(+1\) and \(-1\). Positivity of the band masses and invertibility of the imaginary-height reality equation are not substitutes for (13).

More explicitly, there are \(J=2M-3\) true logarithmic seams. The two outer pieces form one cyclic band through the regular wrapped point, giving \(J-1\) independent cyclic periods. The exact finite condition is

\[
\det D_Z(m_1,\ldots,m_{J-1},\mu)\ne0,
\qquad \mu=\int_\Gamma d\rho\,dz,
\tag{13a}
\]

or the equivalent complete-source seam matrix in that note's equation (18). The matrix is evaluated at the actual displaced endpoints and at the physical source coefficients for \(\delta=0\). Setting those analytic coefficients to zero would be a different condition.

## Compactness gives the actual inverse under (13)

Suppose the rank-uniform inverse fails. Normalize trace-zero vectors so that

\[
X_N(u_N)=1,
\qquad Y_N(J_Nu_N)\longrightarrow0.
\tag{14}
\]

Interpolate \(V_N(t_i)=\sqrt N\,u_{N,i}\) linearly in mass. Since \(\max_i|a_i|\le C_M\),

\[
\|V_N'\|_{L^2(dt)}^2
=N^2\sum_i|u_{N,i+1}-u_{N,i}|^2\le C_M.
\tag{15}
\]

The uniform grid and trace centering give zero interpolated mean. Periodic Poincaré bounds the full mass \(H^1\) norm. A subsequence converges uniformly and strongly in \(L^2\) to a trace-zero \(V\).

Use pair symmetry to pass to the weak equation. If
\((J_Nu)_i=N^{-1}\sum_{k\ne i}K_{ik}(u_i-u_k)\), then for a fixed Lipschitz mass test \(\phi\),

\[
\frac1{\sqrt N}\sum_i(J_Nu_N)_i\phi(t_i)
=\frac1{2N^2}\sum_{i\ne k}K_{ik}
[V_N(t_i)-V_N(t_k)][\phi(t_i)-\phi(t_k)].
\tag{16}
\]

The left side tends to zero by Cauchy–Schwarz, since

\[
\frac1N\sum_i\left|\frac{\phi(t_i)}{a_i}\right|^2\le C_{M,\phi};
\tag{17}
\]

the reciprocal gap has only an integrable squared logarithm. For near pairs, (9), the mass \(H^1\) bound, and test regularity bound the contribution at separations at most \(\eta N\) by

\[
C_{M,\phi}\sqrt\eta[1+\log(1/\eta)]^2.
\tag{18}
\]

For separated pairs, ordinary quadrature applies. The step color has only finitely many jumps at the fixed stage; its grid counts converge to the prescribed band masses. The complete analytic source converges normally with \(\delta_N\to0\). Taking \(N\to\infty\) and then \(\eta\to0\) gives the native weak equation \(\mathcal L_MV=0\).

Under (13), \(V=0\). Thus \(\|u_N\|_{\ell^2}\to0\), contradicting (12) and (14). We have proved

\[
\boxed{
X_N(u)\le C_MY_N(J_Nu)
\quad\text{on trace-zero vectors, for all }N\ge N_M.
}
\tag{19}
\]

The complete Jacobian is symmetric under bilinear transpose and annihilates common translations. Its range lies in the zero-sum forces. Finite dimension then turns (19) into a bijective inverse between these two trace-zero spaces. This is an actual particle estimate, not a continuum norm estimate sampled at finitely many points.

## Nonlinear estimate and conditional exact array

The geometric input (9) is precisely what the absolute weighted convolution proof needs. If \(Q_N(u)=F_N(r^0+u)-F_N(r^0)-J_Nu\), that proof gives, on a fixed small \(X_N\)-ball,

\[
\begin{aligned}
Y_N(Q_N(u))&\le C_MX_N(u)^2,\\
Y_N(Q_N(u)-Q_N(v))
&\le C_M[X_N(u)+X_N(v)]X_N(u-v).
\end{aligned}
\tag{20}
\]

Indeed each nearest-pole remainder is bounded by
\(C_MN^{-1}|u_i-u_k|^2/|z_i-z_k-n|^3\). The path estimate (9) converts the weighted sum into convolution of the squared adjacent strains with \((1+|i-k|)^{-1}\), whose unnormalized \(\ell^2\) norm is uniformly bounded. All complete analytic terms have the smaller bound \(C_MX_N(u)^2/\sqrt N\). This proof is insensitive to the signs of the logarithmic coefficients and needs no reflected microscopic placement.

The [all-rank quantile force calculation](finite-beta-pure-band-quantile-residual-46.md) supplies

\[
\varepsilon_N:=Y_N(F_N(r^0))\le\frac{C_M}{1+\log N}\longrightarrow0.
\tag{21}
\]

The first few rows may have order-one force. Their logarithmic gap weight is of order \(1/\log N\), so they are included in (21). A preliminary exact finite-window solve is optional for this argument.

Under (13), combine (19)–(21) and pair antisymmetry. The map

\[
u\longmapsto-J_N^{-1}[F_N(r^0)+Q_N(u)]
\tag{22}
\]

is a contraction on \(X_N(u)\le2C_M\varepsilon_N\) for every sufficiently large integer \(N\). It yields a trace-zero corrected array with

\[
\boxed{
F_N(r^0+u_N)=0,
\qquad X_N(u_N)\le\frac{C_M}{1+\log N},
\qquad
\|u_N\|_\infty\le\frac{C_M}{\sqrt N(1+\log N)}.
}
\tag{23}
\]

The fixed small strain ball preserves every pair divisor and the full source tube. The empirical law retains the fixed-stage positive pure-band limit.

If (13) holds along an unbounded sequence of stages, choose their particle thresholds successively and let the stage grow sufficiently slowly with rank. This gives an exact critical array at every sufficiently large integer rank, with triangular weak limit. The only missing hypothesis for this particle theorem is the native complex period determinant at those stages. The real filling-reality contraction of batch 45 does not prove it, and the previous optical catalogs are not being imported to replace it.

The [complete action-limit theorem](finite-beta-positive-band-action-limit-46.md) proves action convergence for the raw all-rank quantiles and stability under the correction (23). Thus the same conditional exact arrays also have the complete critical-action limit under a slow stage diagonal. The present argument does not compute an original-cycle coefficient or control cancellation of a local period against a complementary chain.
