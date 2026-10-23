# Complete source contraction on the commensurate slice

Date: 2026-10-23. Removing the exactly evaluable pure-vector reference turns the complete physical source into a trace-class diagonal operator throughout the $L=50$ spin-pressure wedge. At the target $\theta=1.3$, its degree tail has the explicit bound $300(6/7)^{D+1}$. This is a constructive estimate for every source mode, with no Fourier truncation. It does not by itself bound the complex $q$-Whittaker operator, which combines a partition-length cutoff with a bottom-part norm correction, and therefore does not yet prove confinement of the full signed index. The deductions await independent review.

The entry was reread in full. The physical slice and the unresolved signed-pressure target are [the one-nome calculation](one-nome-bethe-cancellation-30.md) and [the spin wedge](spin-pressure-wedge-30.md).

## Reference and source

Fix $L=50$ and write

$$
r=e^{-\theta},\qquad P=e^{-\theta/17},\qquad Q=P^{50},
$$
$$
p=Pe^{-5\pi i/102},\qquad q=p^{50},\qquad x=ir,
\qquad pq=x^3=-ir^3.
\tag{1}
$$

The exact single-letter modes are

$$
f_m=1-\frac{(1-x^m)^3}{(1-p^m)(1-q^m)}.
$$

Use the pure-vector reference $f_m^{(0)}=-p^m/(1-p^m)$. Its $SU(N)$ integral is exactly one; it is the zero-scalar specialization of [Spiridonov–Vartanov, equations (45)–(46)](https://arxiv.org/html/1005.4196v2#S6). Direct subtraction gives

$$
f_m=f_m^{(0)}+\frac{h_m}{1-p^m},\qquad
\boxed{h_m=\frac{3x^m-3x^{2m}-q^m(1-p^m)}{1-q^m}.}
\tag{2}
$$

The factor $1-p^m$ is the stable $q$-Whittaker power-sum norm factor. Thus $h_m$, rather than the much larger $f_m$, is the diagonal source in that reference representation. No term in (2) has been discarded.

## Contraction throughout the wedge

For $m=1$, the phase $x=ir$ gives

$$
|3x-3x^2|=3r\sqrt{1+r^2}.
$$

Consequently

$$
|h_1|\le B_1(\theta):=
\frac{3r\sqrt{1+r^2}+Q(1+P)}{1-Q}.
\tag{3}
$$

For every $m\ge2$,

$$
|h_m|\le B_m(\theta):=
\frac{3r^m+3r^{2m}+Q^m(1+P^m)}{1-Q^m}
\le B_2(\theta).
\tag{4}
$$

Both $B_1$ and $B_2$ decrease with $\theta$. At $\theta_0=49/40=1.225$,

$$
B_1(\theta_0)=0.9983005531\ldots<1,\qquad
B_2(\theta_0)=0.2828152156\ldots<0.283.
\tag{5}
$$

Therefore

$$
\boxed{\theta\ge49/40\quad\Longrightarrow\quad
\sup_{m\ge1}|h_m|<1,\qquad \sum_{m\ge1}|h_m|<\infty.}
\tag{6}
$$

In particular this covers the entire prescribed spin-pressure wedge, since $\tau_{\rm spin}=1.2356508869\ldots>49/40$. It also includes both $\theta=1.3$ and the confined control $\theta=2$.

The first inequality in (5) has a square-root-free rational certificate. Let $D=1-Q(2+P)$. At $\theta_0$ the certificate verifies $D>0$ and

$$
D^2-9r^2(1+r^2)
\in(0.003039600507103183,\,0.003039600507103184).
\tag{7}
$$

This is exactly the strict inequality needed in (3).

## Weighted trace norm

Let $\Lambda=\bigoplus_{d\ge0}\Lambda_d$ be the symmetric-function Fock space with any fixed positive diagonal power-sum norm, and define

$$
\mathsf H_h p_\nu=h_\nu p_\nu,\qquad
h_\nu=\prod_mh_m^{n_m(\nu)},\qquad
\mathsf D p_\nu=|\nu|p_\nu.
\tag{8}
$$

Because the normalized power sums form an orthonormal basis, its trace norm is exactly

$$
\|\rho^{\mathsf D}\mathsf H_h\|_1
=\sum_\nu\rho^{|\nu|}|h_\nu|
=\prod_{m\ge1}(1-\rho^m|h_m|)^{-1}
\tag{9}
$$

whenever the product converges. Formula (6) proves this at $\rho=1$. The following stronger bounds hold at the two benchmark points:

| $\theta$ | $|h_1|$ | $\rho$ | Certified weighted trace norm |
| --- | ---: | ---: | ---: |
| $13/10$ | $0.85049499970156\ldots$ | $7/6$ | $<300$ |
| $2$ | $0.41009781494164\ldots$ | $12/5$ | $<160$ |

Here is a direct all-mode proof. For $m\ge2$, put $a_m=\rho^mB_m$. Replacing $1-Q^m$ by $1-Q^2$ gives

$$
a_m\le
\frac{3(\rho r)^m+3(\rho r^2)^m+(\rho Q)^m+(\rho QP)^m}{1-Q^2}.
\tag{10}
$$

All four bases are less than one at the displayed points. Thus $a_m\le a_2$, and

$$
\sum_{m\ge2}a_m\le S:=
\frac1{1-Q^2}
\left[
\frac{3(\rho r)^2}{1-\rho r}
+\frac{3(\rho r^2)^2}{1-\rho r^2}
+\frac{(\rho Q)^2}{1-\rho Q}
+\frac{(\rho QP)^2}{1-\rho QP}
\right].
\tag{11}
$$

The certificate gives

| $\theta$ | $a_2$ upper bound | $S$ upper bound | $|h_1|$ certified bound |
| --- | ---: | ---: | ---: |
| $13/10$ | $0.327173509205$ | $0.470793381032$ | $851/1000$ |
| $2$ | $0.322373710183$ | $0.474892416106$ | $411/1000$ |

In both cases $a_2<1/3$ and $S<12/25$. Hence

$$
\prod_{m\ge2}(1-\rho^m|h_m|)^{-1}
\le \exp\left(\frac S{1-a_2}\right)
<e^{18/25}<\frac{21}{10}.
\tag{12}
$$

Multiplication by the first-mode factor gives respectively

$$
\frac{21/10}{1-(7/6)(851/1000)}
=\frac{12600}{43}<300,
$$
$$
\frac{21/10}{1-(12/5)(411/1000)}
=\frac{2625}{17}<160.
\tag{13}
$$

Thus, for every integer $D\ge0$,

$$
\boxed{\sum_{|\nu|>D}|h_\nu|
\le300(6/7)^{D+1}\quad(\theta=1.3),}
\tag{14}
$$

and

$$
\boxed{\sum_{|\nu|>D}|h_\nu|
\le160(5/12)^{D+1}\quad(\theta=2).}
\tag{15}
$$

These bounds are on the complete diagonal source and retain its first-mode phase cancellation. Replacing the first chiral contribution by $3r+3r^2$ would lose the useful margin.

## Certificate

Run [the rational certificate](one-nome-source-contraction-31.py) with

```sh
uv run python research/n4-sym-index-dressed-entropy/work/one-nome-source-contraction-31.py
```

Every asserted inequality uses exact rational interval arithmetic. Exponentials use a Taylor polynomial with a rigorous remainder; $\pi$ uses Machin's arctangent identity with alternating remainders. Decimal output is outward-rounded after the assertions.

For the sharper first-mode estimate, use $q=Qe^{-23\pi i/51}$ and $pq=-ir^3$ to write

$$
|h_1|^2=
\frac{(3r^2-Qc)^2+(3r-r^3+Qs)^2}
{1-2Qc+Q^2},\qquad
c=\cos(23\pi/51),\quad s=\sin(23\pi/51).
\tag{16}
$$

The certified enclosures are

$$
|h_1|^2\in
(0.723341744517364562,\,0.723341744517364563)
\quad(\theta=1.3),
$$
$$
|h_1|^2\in
(0.168180217819904618,\,0.168180217819904619)
\quad(\theta=2).
\tag{17}
$$

## Precise remaining estimate

Equations (9), (14), and (15) do not bound the complex $q$-Whittaker operator implementing the finite-variable norm. They give a quantitative target for the missing estimate.

The [complete Whittaker trace](one-nome-whittaker-trace-31.md) identifies the degree-preserving operator explicitly: take $\mathsf P_N=D_N$ from its equation (3), with cutoff $d_N=N$. It is a weighted finite-rank operator, rather than an idempotent orthogonal projector. Suppose

$$
\|\mathsf P_N|_{\Lambda_d}\|\le C\kappa^d
\quad\text{uniformly in }N,d,
\qquad 1\le\kappa<\rho.
\tag{18}
$$

Then the actual trace difference obeys

$$
\left|\operatorname{Tr}(\mathsf P_N\mathsf H_h)
-\operatorname{Tr}\mathsf H_h\right|
\le(C+1)\|\rho^{\mathsf D}\mathsf H_h\|_1
\left(\frac\kappa\rho\right)^{d_N}.
\tag{19}
$$

This follows degree by degree from the trace-norm inequality, followed by (9). At $\theta=1.3$, a degree-exponential bound with base strictly below $7/6$ would therefore suffice for convergence when $d_N\to\infty$. Uniform boundedness of the entire operator would be stronger than necessary. At $\theta=2$, the available base is $12/5$.

Alternatively, an entire-space bound $\|\mathsf P_N\|=e^{o(N^2)}$ would give a zero upper quadratic rate for the corresponding full trace. A matching nonzero asymptotic would still require a lower bound or convergence argument. Neither operator bound is established here. The phase-sensitive source estimate removes one concrete analytic obstacle, while leaving the global finite-rank cancellation problem explicit.
