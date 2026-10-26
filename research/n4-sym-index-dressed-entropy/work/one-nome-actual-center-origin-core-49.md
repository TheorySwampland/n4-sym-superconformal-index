# Actual Gaussian value of the center origin core

Date: 2026-10-27. Batch 49, baseline `2c8e695`. The exploration entry was reread in full. The complete physical center integral over the fixed disk $0\le r\le1/20$, on the constant-phase part of the actual transported cycle, has normalized signed value

$$
\boxed{\mathcal I_N^{\mathrm{origin}}=1+O(N^{-1}).}
\tag{1}
$$

This uses the new stable-bath local-density theorem and the existing complete origin bound. The proof keeps the finite-rank Haar measure, the exact constraint $P_1=0$, the coarea factor $N^2-|P_2|^2$, and every physical bath mode. It does not replace the shape measure by a Gaussian on a fixed center disk. Gaussian behavior is used only at $c=e^{i\phi}v/N$, uniformly through $v=O(\sqrt{\log N})$; the remaining part of the origin disk is controlled by the actual total-variation estimate.

The unnormalized trace-form partition function receives $B_\infty/(1-f_1)+O(N^{-1})$ from this disk. The remaining center region is still present. In particular, (1) alone does not establish the limit or pressure of the full physical index. The derivation awaits separate review.

## Source, normalization, and actual cycle

Use the physical parameters

$$
p_*=e^{-13/170-5\pi i/102},\qquad q_*=p_*^{50},\qquad
\xi=ie^{-13/10},
$$
$$
f_k=1-\frac{(1-\xi^k)^3}{(1-p_*^k)(1-q_*^k)},\qquad
g=f_1,\qquad C_{\rm st}=\prod_{k\ge1}(1-f_k),
\qquad B_\infty=\prod_{k\ge2}(1-f_k)^{-1}.
\tag{2}
$$

Thus

$$
\boxed{C_{\rm st}B_\infty=1-g.}
\tag{3}
$$

The normalized target is $R_N=C_{\rm st}Z_N$, where

$$
Z_N=\mathbb E_{\mathrm{CUE}(N)}
\exp\left(\sum_{k\ge1}\frac{f_k}{k}|P_k|^2\right).
$$

Choose the complete profile $\psi_{47}$ from [the origin analysis](one-nome-origin-all-shape-bound-47.md). It is constant at

$$
\phi=\arctan(2/3),\qquad e^{2i\phi}=\frac{5+12i}{13},
\tag{4}
$$

through radius $0.36$. It joins the known pole-free boundary profile farther out and gives an exact cycle for the same full physical integral. Only its constant portion $r\le1/20$ is used below.

Write

$$
d\sigma_N(w)=(N^2-|P_2(w)|^2)\delta^{(2)}(P_1(w))\,d\mu_N(w).
\tag{5}
$$

The exact centered insertion is

$$
\mathcal C_N(c)=C_{\rm st}(1-c^2)^{-2}e^{N^2S(c)}
\int e^{H_N(w)+D_N(c;w)}\,d\sigma_N(w),
\tag{6}
$$

where

$$
H_N=\sum_{k\ge2}\frac{f_k}{k}|P_k|^2,
\qquad
S(c)=\log(1-c^2)+\sum_{m\ge1}\frac{f_mc^{2m}}m,
$$
$$
D_N(c;w)=N\sum_{k\ge2}L_k(c)(P_k+P_{-k})
+\sum_{k,l\ge2}\left[K_{kl}(c)-\frac{f_k}{k}\delta_{kl}\right]P_kP_{-l}.
\tag{7}
$$

These are the full coefficients of the exact center transport. Terms containing $P_1$ vanish on the constraint in (5). Equation (6) is an identity for the actual Haar functional; it does not omit the finite-rank restriction.

For $0<R\le1/20$, define its normalized origin period

$$
\mathcal I_N^{\mathrm{origin}}(R)
=2\pi e^{2i\phi}\int_0^R r\,\mathcal C_N(re^{i\phi})\,dr.
\tag{8}
$$

The factor $2\pi$ is the common physical rotation, and $e^{2i\phi}r\,dr$ is the exact center Jacobian on this plateau.

## Local density input and the exact coarea perturbation

The [stable-bath local-density theorem](one-nome-stable-bath-local-density-49.md) gives

$$
q_N(0):=\mathbb E\left[e^{H_N}\delta^{(2)}(P_1)\right]
=\frac{B_\infty}{\pi}+O(e^{-\gamma N}),\qquad \gamma>0.
\tag{9}
$$

Its uniform version for exponentially decaying stable diagonal bath families also gives a rank-independent bound at zero after a fixed small positive weighted-energy insertion. More explicitly, one can choose fixed $R_1>1$ and $\epsilon>0$ such that, with

$$
A(w)=\sum_{k\ge2}\frac{R_1^{-k}}{k}|P_k(w)|^2,
$$

the positive weighted densities needed for

$$
\mathbb E\left[(1+A+|P_2|^2)e^{\operatorname{Re}H_N+\epsilon A}
\delta^{(2)}(P_1)\right]
$$

are uniformly bounded in $N$. A slightly larger fixed insertion absorbs the displayed polynomial factors. Stability is preserved because the physical higher modes satisfy $\operatorname{Re}f_k<21/100$ and the inserted coefficients decay exponentially.

The [coarea perturbation calculation](centered-bath-perturbation-49.md) proves directly from the full analytic center kernel that

$$
|D_N(c;w)|\le C(|c|+N|c|^2)(1+A(w))
\tag{10}
$$

for all sufficiently small fixed $|c|$. The absence of mode one is essential: the linear center source on the constrained space starts at $c^2$. Inserting (10) under the actual positive weighted density, and using $0\le N^2-|P_2|^2\le N^2$, gives

$$
\boxed{
\frac1{N^2}\int e^{H_N+D_N(c)}\,d\sigma_N
=\frac{B_\infty}{\pi}
+O\left(|c|+N|c|^2+N^{-2}+e^{-\gamma N}\right)
}
\tag{11}
$$

whenever $|c|+N|c|^2$ is sufficiently small. The term $N^{-2}$ is the exact $|P_2|^2$ correction in the coarea factor. No first-mode Gaussian integration has been substituted for the delta constraint.

## Uniform microscopic center profile

Put

$$
a=(1-g)e^{2i\phi},\qquad d=\operatorname{Re}a>\frac{26}{5}.
\tag{12}
$$

The lower bound is the existing complete physical first-mode enclosure. Near zero,

$$
S(c)=(g-1)c^2+O(c^4),\qquad (1-c^2)^{-2}=1+O(c^2).
\tag{13}
$$

Fix $K>0$ and take $c=e^{i\phi}v/N$, $0\le v\le K\sqrt{\log N}$. Equations (6), (11), and (13), with the normalization (3), give the uniform estimate

$$
\boxed{
\begin{aligned}
\left|\frac{\mathcal C_N(e^{i\phi}v/N)}{N^2}
-\frac{1-g}{\pi}e^{-av^2}\right|
\le C_K e^{-dv^2}\left[
\frac{v+v^2}{N}+\frac{1+v^4}{N^2}+e^{-\gamma N}
\right].
\end{aligned}
}
\tag{14}
$$

For sufficiently large $N$, the $O(v^4/N^2)$ scalar remainder is uniformly small on this entire interval, so it changes the prefactor in (14) only by a fixed constant. The exponential decay is the physical complex scalar $e^{-av^2}$; the bath normalization in its coefficient retains its phase.

## Signed evaluation of the shrinking core

For $0\le V\le K\sqrt{\log N}$, substitute $r=v/N$ in the exact center integral. Its leading term is

$$
2\pi e^{2i\phi}\int_0^V v\frac{1-g}{\pi}e^{-av^2}\,dv
=1-e^{-aV^2}.
\tag{15}
$$

The error in (14) is integrable against $v\,dv$ on the whole positive axis because $d>0$. Hence

$$
\boxed{
\mathcal I_N^{\mathrm{origin}}(V/N)
=1-e^{-aV^2}+O(N^{-1}),
\qquad V\le K\sqrt{\log N},
}
\tag{16}
$$

with a uniform error. At $V_N=\sqrt{\log N}$, this becomes

$$
\mathcal I_N^{\mathrm{origin}}(V_N/N)
=1-N^{-a}+O(N^{-1})=1+O(N^{-1}).
\tag{17}
$$

The complex power means $N^{-a}=\exp(-a\log N)$; its modulus is below $N^{-26/5}$. This evaluates the signed core, rather than merely bounding its total variation.

## From the microscopic core to the fixed origin disk

The [complete origin interval estimate](one-nome-origin-all-shape-certificate-48.md) proves, on this same constant-phase cycle,

$$
\int|\Phi(re^{i\phi},re^{i\phi};w)|\,d\sigma_N(w)
\le C N^4e^{-(18/5)N^2r^2},\qquad 0\le r\le1/20.
\tag{18}
$$

The fixed physical normalization can be included in $C$. Integrating the exact center measure over $V_N/N\le r\le1/20$ gives

$$
\boxed{
\operatorname{TV}(V_N/N\le r\le1/20)
\le C'N^2e^{-(18/5)V_N^2}
=O(N^{-8/5}).
}
\tag{19}
$$

The same bound applies with any fixed upper radius $R\in(0,1/20]$ for all sufficiently large $N$. Equations (17)--(19) prove the actual fixed-disk signed limit

$$
\boxed{
\mathcal I_N^{\mathrm{origin}}(R)=1+O(N^{-1}),
\qquad 0<R\le1/20\text{ fixed}.
}
\tag{20}
$$

Only the shrinking core used the local-density theorem. The rest of the disk was estimated by the exact finite-rank centered-shape bound, not by continuation of a Gaussian approximation to fixed center radius.

For the unnormalized trace-form integral, divide by $C_{\rm st}$:

$$
\boxed{
Z_N^{\mathrm{origin}}(R)
=\frac1{C_{\rm st}}+O(N^{-1})
=\frac{B_\infty}{1-g}+O(N^{-1}).
}
\tag{21}
$$

This identifies the required normalization without dropping the stable bath or its phase.

## Signed origin part of the finite rank correction

The same argument controls the origin part of the finite constrained correction, rather than only the original period. On $0\le r\le1/20$, the complete Hermitian quadratic operator satisfies $\mathsf H\le(7/20)I$ by the existing certificate. The centered Gaussian contraction is therefore an ordinary convergent Gaussian integral on this interval. Its modulus is bounded by its real-part Gaussian integral, whose rate is at most

$$
\operatorname{Re}S+\frac{\|\tau\|^2}{1-7/20}
\le-\frac{18}{5}r^2.
\tag{22}
$$

The exact scalar action from [the signed Gaussian calculation](conformal-dirichlet-signed-gaussian-46.md) is $-c^2/a(c)$, with a rank-independent nonzero prefactor. Comparing its modulus with (22), or taking the logarithmic large-rank limit at fixed $c$, gives

$$
\operatorname{Re}\frac{c^2}{a(c)}\ge\frac{18}{5}r^2,
\qquad c=re^{i\phi},\quad0\le r\le1/20.
\tag{23}
$$

The centered determinant is nonzero because its Hermitian real part is strictly positive. Thus the exact Gaussian origin integral at every fixed $R\in(0,1/20]$ is one plus an exponentially small endpoint term. This conclusion uses the already proved operator interval; it does not transfer the batch-46 profile certificate to a different phase.

Let $\mathcal I_N^{\mathrm{lin,origin}}(R)$ be the actual finite constrained projection from [the linear Fourier cutoff](centered-haar-linear-fourier-cutoff-48.md), formed for the present constant-phase origin interval. That proof uses only a fixed upper radius below one and the image-circle height bound $Y\le49/100$; both hold here. Its annulus construction and error estimate therefore apply with the same definitions of the complete physical coefficients. With arbitrary target exponent $\eta>0$,

$$
|\mathcal I_N^{\mathrm{lin,origin}}(R)
-\mathcal I_N^{\mathrm{origin}}(R)|=O(e^{-\eta N^2}).
$$

Subtract its exact Gaussian origin reference and denote the result by $\Delta_N^{\mathrm{lin,origin}}(R)$. Equations (20), (22)--(23), and the finite-projection error prove

$$
\boxed{\Delta_N^{\mathrm{lin,origin}}(R)=O(N^{-1}),
\qquad 0<R\le1/20\text{ fixed}.}
\tag{24}
$$

This is a signed estimate of the actual finite correction on a nonzero fixed center interval. Its retained Laurent degree remains $O(N^2)$ and its Fourier radius remains $O(N)$. It places no bound on the correction over the uncompleted middle-center region.

## Remaining full-index statement

Let $\mathcal I_N^{\mathrm{outside}}$ be the exact contribution from $r>1/20$ on the complete $\psi_{47}$ cycle. Then the actual normalized physical index obeys

$$
\boxed{R_N=1+\mathcal I_N^{\mathrm{outside}}+O(N^{-1}).}
\tag{25}
$$

Thus an $o(1)$ bound on the remaining complete center contribution would imply $R_N\to1$. A complete negative-rate cover, together with the already controlled boundary, would be sufficient. Such a cover is not supplied by this note, and the remaining contribution is not discarded.

The finite native and constrained projections remain approximations to the same endpoint. Their earlier exponentially small errors may be added to (25), but they are not used to replace finite-rank Haar moments by Gaussian moments in the core calculation. No rank scan, old certificate rerun, or independent review was used here.
