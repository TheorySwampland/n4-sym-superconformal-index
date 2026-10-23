# Complex activity of the coherent Whittaker source

Date: 2026-10-23. One fixed complex canonical activity gives exact-metric, certified damped-norm lower bounds above $8.66536\times10^{11}$ at rank four and $1.71268\times10^{44}$ at rank eight. A new coefficient theorem identifies the large-rank pressure that would turn this into a uniform-rank obstruction. A separately certified zero of the formal full-support density does not select the amplified activity: the corresponding negative-axis test fails, while a source near the positive axis amplifies. The next analytic target is a contributing complex equilibrium with a full exterior gap.

The entry was reread in full and the report's current continuation and completion assessment were reviewed. All calculations below retain the actual finite Whittaker density, its complex phase, and the bottom-part norm correction. The bounded computations used one core; the source, winding, and infinite-mode errors are stated in the linked certificates.

## Exact canonical target

Write

$$
p=\exp\left(-\frac{39}{510}-\frac{5\pi i}{102}\right),\qquad
\alpha_m=|1-p^m|^{-1},\qquad
A(z)=\exp\sum_{m\ge1}\frac{\alpha_mz^m}{m}.
$$

The complete coherent numerator is

$$
Z_N(u)=\mathcal T_{N,p}
\prod_{i=1}^N A(tZ_i)^N A(t/Z_i)^N,
\qquad t^2=u,\quad |u|<1.
\tag{1}
$$

Central invariance makes it independent of the square-root choice. If

$$
P_{N,d}(U)=[t^d]\prod_i A(tU_i)^N,
\quad
M_{N,d}=\mathcal T_{N,p}(P_{N,d}(U)P_{N,d}(U^{-1})),
$$

then $Z_N(u)=\sum_d M_{N,d}u^d$. The positive coherent norm is

$$
h_{N,d}=[x^d]A(x)^{N^2}.
$$

For $0<\eta<1$ and $|u|<\eta$, the [canonical bridge](whittaker-coherent-coefficient-saddle-34.md) proves

$$
\boxed{
\|\eta^{\mathsf D}D_N\|_+
\ge\frac{|Z_N(u)|}{A(|u|/\eta)^{N^2}}.
}
\tag{2}
$$

This inequality uses the exact target metric. It can also be read directly as a matrix element between two coherent Fock vectors whose source parameters are $t/\sqrt\eta$ and $\overline t/\sqrt\eta$. Their finite matrix element is (1), and both squared norms are $A(|u|/\eta)^{N^2}$.

Consequently one sufficient analytic target is

$$
\liminf_{N\to\infty}\frac1{N^2}\log|Z_N(u_0)|
>\log A(|u_0|/\eta)
\tag{3}
$$

at one fixed activity. The [same bridge](whittaker-coherent-coefficient-saddle-34.md) proves a uniform denominator saddle theorem and a sharper transfer from a differentiable phase-max canonical pressure to a homogeneous window with $d/N^2\to\rho$. These are proved implications; neither assumes that the numerator has a known pressure.

## Formal unrestricted branch

Put $\kappa_m=(1-p^m)^{-1}$. The stable unrestricted pairing of the coherent sources is exactly

$$
Z_N^{\rm stable}(u)=e^{N^2F_0(u)},\qquad
F_0(u)=\sum_{m\ge1}\frac{\overline\kappa_m u^m}{m}
=-\log(u;\overline p)_\infty.
\tag{4}
$$

Since $|\overline\kappa_m|=\alpha_m$, coefficientwise triangle majorization gives

$$
\bigl|[u^d]Z_N^{\rm stable}(u)\bigr|\le h_{N,d}.
\tag{5}
$$

In particular its canonical ratio in (2) is at most
$[A(|u|)/A(|u|/\eta)]^{N^2}<1$ for $u\ne0$. A winning asymptotic cannot come from this unrestricted branch, even at a complex coefficient saddle. The actual finite operator agrees with it only in degrees $d<N$.

The formal empirical-measure action is

$$
\mathcal S_t(\mu)=
-\sum_{m\ge1}\frac{\kappa_m\mu_m\mu_{-m}}m
+\sum_{m\ge1}\frac{\alpha_m t^m(\mu_m+\mu_{-m})}m.
$$

Treating the moments as unrestricted complex variables yields

$$
\mu_{\pm m}=\omega_m t^m,
\qquad
\omega_m=\frac{1-p^m}{|1-p^m|}.
\tag{6}
$$

The corresponding full-support density on the original circle is the analytic function

$$
\mathcal H(t,\theta)=
1+2\sum_{m\ge1}\omega_m t^m\cos(m\theta).
\tag{7}
$$

Its action is (4). A zero of (7) describes a degeneracy of this formal density. It does not, by itself, identify a contributing contour or an exchange of dominant saddles in (1).

## Isolated complex density zero

At $\theta=0$, define

$$
F(t)=\mathcal H(t,0)
=\frac{1+t}{1-t}
+2\sum_{m\ge1}(\omega_m-1)t^m.
\tag{8}
$$

The [scalar certificate](whittaker-coherent-density-zero-34.py) proves that $F$ has exactly one zero in a disk of radius $10^{-30}$ centered at

$$
t_*\simeq
-0.00827941575071205233552529309337
+0.557619341588112721318543192579\,i.
$$

Thus the associated activity satisfies

$$
\boxed{
u_*=t_*^2\simeq
-0.310870781387987198719458333418
-0.009233524719292609264343998272\,i.
}
\tag{9}
$$

The activity disk radius is below $1.121\times10^{-30}$. Its modulus is approximately $0.31100787883833347635$, and its argument is approximately $-3.111899252390866755$.

The [saved certificate](whittaker-coherent-density-zero-34.json) also proves

$$
|\partial_t\mathcal H(t_*,0)|>1.6083,
\qquad
|\partial_\theta^2\mathcal H(t_*,0)|>0.9442.
\tag{10}
$$

The first angular derivative vanishes by symmetry. Hence this is a nondegenerate quadratic angular zero: locally its zero set has the form
$a(t-t_*)+b\theta^2+\text{higher terms}=0$, with $ab\ne0$. This conclusion concerns the analytic density (7).

For completeness, the certificate includes the entire mode tail. Let $q=|p|$, take $T=0.56$ and cutoff $M=160$, and use

$$
|\omega_m-1|\le\frac{2q^m}{1-q^m}.
$$

On $|t|\le T$, the omitted part of (8) is bounded by

$$
\frac{4(qT)^{M+1}}
{(1-q^{M+1})(1-qT)}<1.075\times10^{-45}.
\tag{11}
$$

The truncated residual and second-derivative remainder are combined with this bound in Rouché's theorem. On the radius-$10^{-30}$ boundary the linear term exceeds $1.6083\times10^{-30}$, while the complete error is below $1.075\times10^{-45}$. The same tail method and a derivative bound prove (10). The calculation used 320-bit Arb arithmetic, approximately $50$ MB, and $0.046$ seconds.

An exploratory complex-activity scan supplied the initial center; it did not prove that (9) is the globally nearest density zero. No such extremal claim is needed for the certificate.

## Actual phase test

The [canonical affine determinant](whittaker-coherent-canonical-sector-34.md) evaluates (1) with explicit source and winding tails. It keeps every affine sector and uses a finite auxiliary root-of-unity average that exactly extracts the truncated determinant's constant term.

At rank four set

$$
|u|=\frac{16}{25},\qquad
\eta=\frac67,
\qquad x=\frac{|u|}{\eta}=\frac{56}{75}.
$$

The first point, on the negative axis suggested by the phase of (9), satisfies

$$
\frac{|Z_4(-16/25)|}{A(56/75)^{16}}<0.001042.
\tag{12}
$$

The small raw midpoint is unresolved by the additive tail bound, so only this normalized upper bound is asserted. This failed amplification test is a direct warning against using a formal density zero as a dominance criterion.

The subsequent [32-phase certificate](whittaker-coherent-canonical-phase-scan-34.json) instead gives

$$
\boxed{
866536237074.8146
<\frac{|Z_4(u_0)|}{A(56/75)^{16}}
<866536237074.8169,
\qquad
u_0=\frac{16}{25}e^{-i\pi/16}.
}
\tag{13}
$$

The positive-axis point already exceeds $1.3477\times10^{11}$. Equation (13) is the strongest sampled point, rather than a proved continuous phase maximum. It directly implies

$$
\|(6/7)^{\mathsf D}D_4\|_+>8.66536\times10^{11}.
$$

The scan used one core, approximately $40.4$ MB, and $4.19$ seconds. Its source and winding cutoffs were selected before evaluation; their complete normalized error is below $0.001042$. The new lower bound uses the exact kernel directly and does not require identifying a dyadic trial polynomial with the exact coherent coefficient.

## Large-rank interpretation

The fixed activity $u_0$ in (13) is now an explicit candidate for (3). A bounded [rank-eight evaluation](whittaker-coherent-canonical-rank-eight-34.json) at precisely the same activity gives:

| Rank $N$ | Certified lower bound on $|Z_N(u_0)|/A(56/75)^{N^2}$ | Certified lower bound on its logarithm divided by $N^2$ |
| --- | --- | --- |
| 4 | $8.66536\times10^{11}$ | $1.71798$ |
| 8 | $1.71268\times10^{44}$ | $1.59143$ |

In particular,

$$
\boxed{\|(6/7)^{\mathsf D}D_8\|_+>1.71268\times10^{44}.}
\tag{14}
$$

The rank-eight planner selected source radius $R=0.9$, $J=2991$ source terms, winding cutoff $K=46$, and $369$ auxiliary determinant samples. Its complete normalized truncation error is below $0.001705$. The successful 768-bit calculation took $3.41$ seconds and approximately $40.6$ MB on one core.

The initial generic interval power-series exponential lost coefficient accuracy at rank eight. The final evaluator instead computes $d_n=c_n|t|^n$ from the positive recurrence

$$
nd_n=N\sum_{m=1}^n\alpha_m|t|^m d_{n-m},\qquad d_0=1,
$$

and evaluates the moments with unit-modulus phase factors. This removes the inverse-series interval inflation; the reported rank-eight bound uses only the successful enclosure and the unchanged analytic tail formula. No rank-twelve job was started.

These two ranks test the same fixed canonical branch. Their positive scaled values are evidence for the proposed continuation target, but do not establish an all-rank limit or a positive limiting pressure.

Two shortcuts are already excluded by the [canonical determinant analysis](whittaker-coherent-canonical-sector-34.md). First, the zero-winding Toeplitz sector changes the exact pressure germ at order $u$: the complete affine correction begins with $-N^2p\,u/|1-p|^2$. Some nonzero winding configurations have total nome energy one at every rank, so factors involving $p^N$ do not justify discarding them. Second, fixed-rank scalar localization is nonuniform at quadratic source degree. In the Hall reference, the Möbius-transformed trace has variance $1-(d/(d+N^2))^N$, which tends to one at $d=\rho N^2$; replacing the residual phase by its scalar value is not justified on that scale.

The [coefficient theorem](whittaker-coherent-coefficient-saddle-34.md) settles the positive normalization and preserves all-rank coefficient-window limits once a canonical pressure is known. The remaining analytic task is to construct a contributing complex equilibrium for the complete source at $u_0$, control its transported phase, and prove an exterior gap for the rest of the original contour. Neither the formal density zero nor the finite-rank amplification supplies those conditions. No rank-growing damped-norm theorem or conclusion about the signed physical index is asserted here.

The conditional [quadratic Gaussian continuation theorem](finite-beta-quadratic-gaussian-continuation-34.md) provides a relevant next tool: exact equilibrium transport and uniform regularity and coercivity of the pulled-back positive gas give a nonzero Gaussian phase factor without a small-imaginary-phase assumption. The associated [endpoint Ward bound](finite-beta-core-endpoint-ward-34.md) makes the endpoint correction to normalized pressure $O(N^{-1})$. Applying these results to (1) still requires their analytic hypotheses and the full-circle exterior estimate; the current coherent certificates do not verify them.
