# Large-field Dirichlet estimate for the signed trace

Date: 2026-10-28. Seventh analytic batch. Status: evaluated signed Gaussian-tail bounds on specified unit-root and antipodal arcs, and rank-independent occupation-current estimates valid for unbounded field amplitudes. The macroscopic Gaussian annulus at fixed nonreal scalar phase remains unevaluated. No complete pressure bound or physical deconfinement theorem is claimed. The full entry and current report were reread. No child was started.

The complete Gaussian complement of the new central amplitude has zero upper pressure on every shrinking unit-root arc. Explicit fixed arcs also have pressure below the small-charge gravitational allowances. On the parallel theorem's antipodal arc, this same complement is exponentially small in \(N/\log N\). These conclusions concern the signed tail after its Gaussian integral, not a pointwise or absolute Gaussian majorant. They combine completed full-index estimates with the central result and do not enlarge their full-index phase cover.

The independent operator calculation gives a genuine Dirichlet bound on the finite-rank currents. Its Hermitian source component has exactly the favorable physical quadratic weight \(\kappa(h)=(|h|+\operatorname{Re}h)/2<1\). The estimate has not been transferred through the ordered complex thermal trace. That distinction is the remaining issue.

## Complete canonical source

Retain all four original variables, the exact dependent fugacity, and the slow scalar radius:

\[
x=r_Ne^{i\theta_x},\qquad
r_N=e^{-\delta_N},\qquad
\delta_N=\frac1{\log(N+e)},\qquad
|u|=|v|=|p|=t\le\frac14,\qquad q=xuv/p.
\]

Write

\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)},\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]

Let \(Z_m\) be independent standard complex Gaussians and use the actual source convention

\[
a_m=\sqrt{mh_m}\,Z_m,\qquad
b_m=\sqrt{mh_m}\,\overline{Z_m}.
\tag{2}
\]

On \(\ell^2(\mathbb Z_{\ge0})\), put

\[
L_xe_j=x^je_j,\qquad
A=\sum_{m\ge1}\frac{a_m}{m}S^m,\qquad
A_x=\sum_{m\ge1}\frac{x^ma_m}{m}S^m,\qquad
B=\sum_{m\ge1}\frac{b_m}{m}(S^*)^m.
\]

The exact fixed-rank formula from [fermion-cluster-pressure.md](fermion-cluster-pressure.md) is

\[
I_N=(1-x)e^{-G}x^{-E_N}
\mathbb E\,[z^N]\det\left(1+zL_xe^Be^{A-A_x}\right),
\qquad E_N=\frac{N(N-1)}2.
\tag{3}
\]

The rank coefficient is taken before the Gaussian expectation. At every fixed rank, the complete field sums and Gaussian expectation are legitimate by the geometric physical source bound. No grand-rank Gaussian interchange is made here.

For the exponentially weighted field norm

\[
W_s=\sum_{m\ge1}(e^{sm}+1)\sqrt{|h_m|}\,|Z_m|,
\qquad s=\frac{\log2}{2},
\qquad L_N=\frac{\delta_N^2N}{64},
\]

the [central Gaussian theorem](gaussian-fermion-bound.md) evaluates the actual restriction \(W_s\le L_N\):

\[
D_N(x)I_N^{\mathrm{cen}}
=e^{-G}\prod_{m\ge1}(1-h_m)^{-1}
+O(e^{-cN/\log(N+e)}),
\qquad D_N(x)=\prod_{j=2}^N(1-x^j).
\tag{4}
\]

Its leading factor is uniformly bounded above and away from zero over all four phases. Define the exact original-cycle complement

\[
I_N^{\mathrm{out}}=I_N-I_N^{\mathrm{cen}}.
\tag{5}
\]

This is the complete Gaussian integral on \(W_s>L_N\). It is not an independently resummed source series.

## Evaluated signed tail on a unit-root arc

The full physical source satisfies

\[
C_h(t):=\sup_{\mathrm{physical\ phase}}\sum_{m\ge1}|h_m|
\le C(t):=\frac{6t}{(1-t)^3}.
\tag{6}
\]

Indeed one may sum
\[
|h_m|\le
\frac{4t^m+2t^{2m}}{(1-t^m)^2}.
\]

Since \(|1-x^m|\le m|1-x|\), the complete regular exponent and its singlet satisfy

\[
\sum_{m\ge1}\frac{|g_m|}{m}\le C(t)|1-x|.
\]

The exact scalar integral then gives the established full-index source-arc bound

\[
|I_N(x,u,v,p)|
\le
\frac{|1-x|}{(r_N;r_N)_N}
\exp\left[(N^2+1)C(t)|1-x|\right].
\tag{7}
\]

This is the complete index bound from [extensive-trace.md](extensive-trace.md), with no regular-source cutoff. At the present radius,

\[
\log(r_N;r_N)_N^{-1}\le\frac{\pi^2}{6\delta_N},
\qquad
\log^+|D_N(x)^{-1}|\le\frac{\pi^2}{6\delta_N}.
\tag{8}
\]

Equations (4), (5), (7), and (8) imply an actual estimate for the entire complementary signed Gaussian integral:

\[
\boxed{
\frac1{N^2}\log\left(
1+\sup_{\substack{|\theta_x|\le\eta\\
\theta_u,\theta_v,\theta_p}}
|I_N^{\mathrm{out}}|
\right)
\le
C(t)(\delta_N+\eta)
+O_t\left(\frac1{\delta_NN^2}\right)+o(1).
}
\tag{9}
\]

For the displayed bound use
\(|1-r_Ne^{i\theta_x}|\le\delta_N+|\theta_x|\).
The bounded central amplitude contributes only the scalar cost (8). All transverse phases and every physical source mode remain free.

In particular, for every \(\eta_N\to0\),

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\left(
1+\sup_{|\theta_x|\le\eta_N,\ \boldsymbol\theta_\perp}
|I_N^{\mathrm{out}}|
\right)=0.}
\tag{10}
\]

Equation (10) does not bound
\(\mathbb E[|\mathcal J_N|\mathbf1_{\{W_s>L_N\}}]\).
Its proof retains cancellation inside the full signed Gaussian complement by using the exact subtraction (5).

This region includes physically unstable first real modes. Fix \(0<t\le1/4\) and take

\[
u=v=it,\qquad p=t,\qquad q=-xt,\qquad
x=e^{-\delta+i\eta},\qquad
\delta=o(\eta),\qquad \eta\downarrow0.
\tag{11}
\]

The physical first-mode factor obeys

\[
K_1:=1-h_1
=\frac{(1-it)^2}{(1-t)(1+xt)}
\longrightarrow 1-\frac{2it}{1-t^2}.
\]

Consequently

\[
\operatorname{Re}(f_1-1)
=\frac{2t}{1-t^2}\eta-\delta
+O_t((\delta+\eta)^2)>0
\tag{12}
\]

for sufficiently small \(\eta\). For example, \(\eta_N=\sqrt{\delta_N}\) lies in (10) and satisfies (12). Thus the signed tail statement is not confined to points with nonpositive real mode energy.

There are also explicit fixed-arc pressure allowances. From (9),

\[
\begin{array}{c|c|c}
t&|\theta_x|\text{ bound}&
\text{upper pressure of }I_N^{\mathrm{out}}\\ \hline
2/9&1/1000&243/85750<0.003056\\
1/4&1/200&4/225<0.027
\end{array}
\tag{13}
\]

These are below the corresponding complete-pressure tolerances recorded in [scalar-pressure-tolerance.md](scalar-pressure-tolerance.md). The same caps apply after integrating this specified scalar arc in the original four-charge Cauchy formula, with the usual transverse Cauchy weight. They do not control its complementary scalar phases. The full-index phase region used in this argument was already available; the new consequence is its explicit transfer to the actual Gaussian complement (5).

## Antipodal cancellation of the complete complement

The parallel [antipodal signed-amplitude theorem](quarter-root-signed-amplitude.md) supplies a stronger consequence on

\[
x=-e^{-\delta_N+i\eta},\qquad
|\eta|\le\frac9{1600}\delta_N,
\qquad \delta_N=\frac1{\log(N+e)}.
\tag{13a}
\]

For every transverse phase and every physical source mode, its complete index satisfies

\[
D_N(x)I_N
=e^{-G}\prod_{m\ge1}(1-h_m)^{-1}
\left[1+
O\!\left(e^{-N\delta_N/16384+C/\delta_N}\right)
+O\!\left(e^{-N\delta_N}/\delta_N\right)\right].
\tag{13b}
\]

Subtracting the original-cycle central formula (4), rather than transporting a field cutoff between Gaussian contours, gives

\[
\boxed{
D_N(x)I_N^{\mathrm{out}}
=O\!\left(e^{-cN/\log(N+e)}\right)}
\tag{13c}
\]

for some fixed \(c>0\), uniformly on (13a) and the whole transverse torus. The \(O(\log N)\) logarithmic cost of \(D_N^{-1}\) can be absorbed into a smaller positive \(c\), so the same bound holds for \(I_N^{\mathrm{out}}\) itself.

This is an actual cancellation estimate for the entire unbounded original Gaussian complement \(W_s>L_N\). The antipodal theorem controls a differently organized full Gaussian integral; the exact common full index makes the subtraction legitimate without identifying its auxiliary field sectors. Its full-index amplitude and phase region belong to that theorem, and are not counted as an independent result here.

## Rank-independent current estimate

There is an all-field estimate directly on finite-rank occupation space. Let

\[
\mathcal H_N=\bigwedge^N\ell^2(\mathbb Z_{\ge0}),\qquad
\mathcal E_N=d\Gamma_N(D)-E_N,\qquad De_j=je_j.
\]

The excitation operator \(\mathcal E_N\) is nonnegative. For an analytic Toeplitz polynomial, or its convergent physical limit, define

\[
A(a)=\sum_{m\ge1}\frac{a_m}{m}S^m,\qquad
\mathsf A_N(a)=d\Gamma_N(A(a)),
\]
\[
Q(a)=\sum_{m\ge1}\frac{|a_m|^2}{m},
\qquad
R(a)=\sum_{m\ge1}\frac{|a_m|^2}{m^2}.
\tag{14}
\]

Then, for every rank and every finite-energy vector \(\psi\),

\[
\boxed{
0\le[\mathsf A_N(a)^*,\mathsf A_N(a)]
\le Q(a)\,\mathbf1,}
\tag{15}
\]
\[
\boxed{
\|\mathsf A_N(a)^*\psi\|^2
\le R(a)\langle\psi,\mathcal E_N\psi\rangle,\qquad
\|\mathsf A_N(a)\psi\|^2
\le R(a)\langle\psi,\mathcal E_N\psi\rangle
+Q(a)\|\psi\|^2.}
\tag{16}
\]

No restriction such as \(W_s=o(N)\) appears in these estimates.

For (15), identify the one-particle space with Hardy space on the circle. Multiplication by the analytic function
\(a(z)=\sum_m a_mz^m/m\)
has the exact self-commutator

\[
[A(a)^*,A(a)]
=H_{\overline a}^{\,*}H_{\overline a}\ge0,\qquad
\operatorname{Tr}[A(a)^*,A(a)]=Q(a).
\tag{17}
\]

Here \(H_{\overline a}\) is its Hankel operator into the negative Hardy modes. Second quantization preserves the commutator. For a positive trace-class one-particle operator \(K\), the fermionic occupation constraint gives

\[
0\le d\Gamma_N(K)\le(\operatorname{Tr}K)\mathbf1.
\]

Applying this to (17) proves (15). The same argument and the Hankel factorization give the polarized bound

\[
\boxed{
\|[\mathsf A_N(b)^*,\mathsf A_N(a)]\|
\le\sqrt{Q(a)Q(b)}.}
\tag{18}
\]

Indeed \(\|d\Gamma_N(K)\|\le\|K\|_1\) for every trace-class \(K\), while
\(\|H_{\overline b}^{\,*}H_{\overline a}\|_1
\le\|H_{\overline b}\|_2\|H_{\overline a}\|_2\).

For (16), map the occupation wedge basis to the orthonormal Schur basis with at most \(N\) rows. The lowering current \(d\Gamma_N((S^*)^m)\) is the restriction of the full bosonic annihilation current
\(\alpha_m=m\partial_{p_m}\).
Removing a rim hook cannot increase the number of rows, so this subspace is invariant under every \(\alpha_m\). On the full symmetric-function Fock space,

\[
\sum_{m\ge1}\|\alpha_m\psi\|^2
=\langle\psi,\mathcal E_N\psi\rangle.
\]

Weighted Cauchy–Schwarz proves the first estimate in (16). Adding the self-commutator (15) proves the second. Polynomial truncation followed by the summable physical limit gives the stated infinite-source version.

## The physical Dirichlet budget

Choose a square root

\[
\sqrt{h_m}=c_m+id_m,\qquad c_m,d_m\in\mathbb R.
\]

For the fields (2), write the positive and negative currents as

\[
\mathsf A_N=\mathsf C_N+i\mathsf D_N,\qquad
\mathsf B_N=\mathsf C_N^*+i\mathsf D_N^*,
\]

where \(\mathsf C_N\) has analytic coefficients
\(\sqrt m\,c_m Z_m\), and \(\mathsf D_N\) has coefficients
\(\sqrt m\,d_m Z_m\).
Thus their sum separates into a Hermitian current and a skew-Hermitian current:

\[
\mathsf A_N+\mathsf B_N
=(\mathsf C_N+\mathsf C_N^*)
+i(\mathsf D_N+\mathsf D_N^*).
\]

The Hermitian current has the exact Dirichlet quantities

\[
\boxed{
Q_C=\sum_{m\ge1}\kappa(h_m)|Z_m|^2,\qquad
R_C=\sum_{m\ge1}\frac{\kappa(h_m)}m|Z_m|^2,\qquad
\kappa(h)=\frac{|h|+\operatorname{Re}h}{2}.}
\tag{19}
\]

The physical directional budget established in the parallel cycle analysis can also be checked directly. Put \(K_m=1-h_m\). At \(t\le1/4\),

\[
\frac9{25}\le|K_m|\le\frac{25}{9},\qquad
\cos(\arg K_m)\ge
\cos(4\arcsin(1/4))=\frac{17}{32}.
\]

For \(\rho=|K_m|\), the resulting bound on \(2\kappa(1-K_m)\) is

\[
\sqrt{1+\rho^2-\frac{17}{16}\rho}
+1-\frac{17}{32}\rho.
\]

This is convex in \(\rho\), so it is bounded by its endpoint values. Dividing by two, these values are

\[
\frac{8\sqrt{7471}+647}{1600},
\qquad
\frac{8\sqrt{7471}-137}{576},
\]

both strictly below \(31/32\), using \(\sqrt{7471}<173/2\). Therefore

\[
\kappa(h_m)\le\frac{31}{32},\qquad
\sum_m\kappa(h_m)\le\sum_m|h_m|\le C(t).
\tag{20}
\]

In particular, the exact all-mode quadratic budget is Gaussian-integrable:

\[
\boxed{
\mathbb E e^{Q_C}
=\prod_{m\ge1}(1-\kappa(h_m))^{-1}
\le e^{32C(t)}.}
\tag{21}
\]

This is an actual estimate for the Dirichlet quantity in (19). It is not yet an estimate for the canonical coefficient in (3).

## The unresolved thermal step

The second-quantized form of the fixed-field coefficient is

\[
[z^N]\det(1+zL_xe^Be^{A-A_x})
=\operatorname{Tr}_{\mathcal H_N}
\left[
x^{d\Gamma_N(D)}
e^{\mathsf B_N}
e^{\mathsf A_N-\mathsf A_{x,N}}
\right].
\tag{22}
\]

The thermal factor is complex at nonreal scalar phase, and the ordered exponentials in (22) are not the exponential of the Hermitian current appearing in (19). Their thermal intertwining is exact:

\[
x^{d\Gamma_N(D)}
d\Gamma_N(S^m)
=x^m d\Gamma_N(S^m)
x^{d\Gamma_N(D)}.
\tag{23}
\]

Retaining (23) is necessary to use the physical factor \(1-x^m\). Replacing the thermal factor by its modulus before the completion loses that cancellation.

For comparison, (16) gives only the form estimate

\[
\mathsf C_N+\mathsf C_N^*
\le\varepsilon\mathcal E_N+\frac{R_C}{\varepsilon}\mathbf1.
\tag{24}
\]

Using it in a positive Gibbs trace requires \(0<\varepsilon<\delta_N\), and produces

\[
\operatorname{Tr}_{\mathcal H_N}
e^{-\delta_N\mathcal E_N+\mathsf C_N+\mathsf C_N^*}
\le
e^{R_C/\varepsilon}
\prod_{j=1}^N(1-e^{-(\delta_N-\varepsilon)j})^{-1}.
\tag{25}
\]

The trace inequality follows from the quadratic-form bound and the min–max principle. Its Gaussian majorant is unusable in the present limit. For example, at the legal real physical point

\[
x=r_N,\qquad u=v=t,\qquad p=-t,\qquad q=-r_Nt,
\]

one has
\[
\kappa(h_1)=h_1\longrightarrow\frac{4t}{(1+t)^2}>0.
\]

Consequently \(\mathbb E e^{R_C/\varepsilon}=\infty\) once
\(\varepsilon<\kappa(h_1)\), as every choice \(\varepsilon<\delta_N\) eventually is. This only disproves that particular positive energy completion as an integrable majorant. The original real physical point is confining, and (25) is not the actual ordered trace (22).

Thus the rank-independent commutator and Dirichlet bounds avoid a field cutoff, but do not yet give the required large-field estimate for the complex canonical trace. The missing statement must keep the scalar intertwining and the full source ordering while using the integrable weight (19), or estimate the completed signed Gaussian annulus by another mechanism.

The evaluated results for that complement are (9)–(13) on the unit-root arc and (13c) on the antipodal arc. Outside these phase regions, the complete annulus identified in [gaussian-connected-resummation.md](gaussian-connected-resummation.md) remains the unresolved contribution. No fixed-field estimate, separate spectral norm, or Gaussian completion above is promoted to a full signed-pressure theorem.
