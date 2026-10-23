# A necessary mesoscopic correction before interface matching

Date: 2026-10-23. The staged triangular cell array cannot be turned into an exact physical critical point by a purely microscopic displacement. At stage \(M\), its conditional lift mean contains a sawtooth of size \(M^{-1}\). The exact finite-rank moment equation shows that every correction of size \(o(M^{-2})\) leaves mean force at least \((1-o(1))/M\). In particular, the slowly staged array from batch 30 cannot be corrected by a displacement of size \(N^{-1+o(1)}\), regardless of how favorable its microscopic inverse might be.

The required additional mechanism is a smooth acoustic correction on scale \(M^{-2}\), followed by interface matching. Its continuum linear model has a logarithmically singular derivative at the block boundaries, which identifies an additional matching layer. This is an obstruction to a specific correction scheme, not to existence of triangular critical points.

A complete physical Newton solve from a joined four-/five-site array at \(N=40\) supplies a complementary finite-rank result: an exact critical point has been certified through the full optical/acoustic Schur factorization. Its displacement is macroscopic compared with the cell spacing, consistently with the obstruction below. The new deductions await separate independent review.

## Coarse stage law

Use the stage \(M\) of [the microscopic matching theorem](finite-beta-microscopic-triangular-matching-30.md). On
\(I_p=[p/M,(p+1)/M]\), set \(x_p=(p+1/2)/M\). Its coarse law is

$$
\int\varphi(r)\,d\mu_M(r)
=\sum_{p=0}^{M-1}\int_{I_p}
\bigl[(1-x_p)\varphi(x)+x_p\varphi(x-1)\bigr]dx.
\tag{1}
$$

It has mean zero and uniform folded measure. Its conditional additive lift mean is

$$
q_M(x)=x-x_p,\qquad x\in I_p.
\tag{2}
$$

For the moments \(a_m=\int e^{2\pi imr}d\mu_M\) and
\(b_m=\int r e^{2\pi imr}d\mu_M\), direct integration gives

$$
\boxed{
a_m=\mathbf1_{m=0},\qquad b_0=0,\qquad
b_m=
\begin{cases}
\displaystyle\frac1{2\pi im},&m\in M\mathbb Z\setminus\{0\},\\[4pt]
0,&m\notin M\mathbb Z.
\end{cases}}
\tag{3}
$$

For example, the distributional derivative of \(q_M\) on the circle is
\(1-M^{-1}\sum_{p=0}^{M-1}\delta_{p/M}\). Integration by parts proves (3), including its sign. The triangle has zero lift-weighted folded moments; the first unremoved coarse mode is precisely \(m=M\).

## Exact physical moment defect

For any trace-zero finite configuration off the divisors, let

$$
f_{N,i}=\frac1N\sum_{j\ne i}F_{\delta_N}(r_i-r_j),
\qquad
D_m(r)=\frac1{2\pi iN}\sum_i e^{2\pi imr_i}f_{N,i},
\quad\delta_N=\frac\beta{N^2}.
\tag{4}
$$

The [exact moment identity](finite-beta-real-limit-moment-rigidity-32.md) gives, for every positive integer \(m\),

$$
D_m=b_m+\left(1-\frac mN\right)a_m
+\sum_{k=1}^{m-1}a_ka_{m-k}+E_m.
\tag{5}
$$

Here \(E_m\) is the entire modular source contribution, equivalently

$$
E_m(\mu)=\frac1{2\pi i}
\iint e^{2\pi imr}S_{\delta_N}(r-s)\,d\mu(r)d\mu(s).
\tag{6}
$$

The self terms vanish because \(S_\delta(0)=0\). When a law has uniform folding, all source terms in the moment formula vanish except

$$
E_m=-mC_m(\delta_N)b_m.
\tag{7}
$$

In particular, evaluation of the right side of (5) on (1) gives the nonzero coarse defect

$$
\boxed{
D_M[\mu_M]
=\frac{1-MC_M(\delta_N)}{2\pi iM}.
}
\tag{8}
$$

This uses the actual coefficient at the original regulator. The term \(V_m\) and every other harmonic cancel by uniform folding; they have not been truncated. The complete bound
\(|MC_M(\delta_N)|\le1.02(1/400)^M\) shows that the defect is asymptotic to \((2\pi iM)^{-1}\).

## Quantitative persistence under a small displacement

Let \(\widehat\mu_N\) be a trace-zero empirical law, with uniformly bounded coordinates \(|r_i|\le R\), maximum imaginary height \(h_N\), and Euclidean transport distance

$$
\epsilon_N=W_1(\widehat\mu_N,\mu_{M(N)}).
\tag{9}
$$

Assume \(1\le M(N)\le N\), \(M(N)h_N\to0\), and

$$
M(N)^2\epsilon_N\longrightarrow0.
\tag{10}
$$

The coordinates need only remain off the divisors; no lower pair-separation bound is used. For \(1\le m\le M\), transport gives

$$
|a_m|\le C_Rm\epsilon_N,
\qquad
|b_m-b_m[\mu_M]|\le C_Rm\epsilon_N.
\tag{11}
$$

The exponential factor \(e^{2\pi m h_N}\) is uniformly bounded under the height assumption. Consequently

$$
\left|\sum_{k=1}^{M-1}a_ka_{M-k}\right|
\le C_RM^3\epsilon_N^2.
\tag{12}
$$

For the source, the kernel in (6) has Lipschitz norm at most \(C_R(1+M)\) on a fixed smaller source strip. Normal convergence supplies a constant uniform in the original regulators. Transporting its two arguments therefore gives

$$
|E_M(\widehat\mu_N)-E_M(\mu_M)|
\le C_RM\epsilon_N.
\tag{13}
$$

The factor \(M/N\) in (5) introduces no independent error because \(a_M[\mu_M]=0\) and \(M\le N\). Equations (5), (8), and (11)–(13) prove

$$
\left|D_M(r)-\frac{1-MC_M(\delta_N)}{2\pi iM}\right|
\le C_R\bigl(M\epsilon_N+M^3\epsilon_N^2\bigr).
\tag{14}
$$

When \(M\to\infty\), (10) implies

$$
MD_M(r)\longrightarrow\frac1{2\pi i}.
\tag{15}
$$

Finally, the test in (4) has modulus at most \(e^{2\pi M h_N}\), so

$$
\boxed{
\liminf_{N\to\infty}
M(N)\frac1N\sum_i|f_{N,i}|\ge1.
}
\tag{16}
$$

In particular, no such sequence consists of exact physical critical points.

Apply this to the batch-30 array \(r^{(N)}\). Its distance from its own coarse stage law, rather than from the triangle, is

$$
W_1(\mu_N,\mu_M)
\le C\frac{B_M+ML}{N}=N^{-1+o(1)},
\qquad h_N\le N^{-1+o(1)}.
\tag{17}
$$

Every fixed power of its slowly increasing \(M\) is \(N^{o(1)}\). If a trace-zero displacement satisfies

$$
\|u_N\|_\infty=o(M(N)^{-2}),
\tag{18}
$$

then \(r^{(N)}+u_N\) obeys (9)–(10), and (16) rules out exact stationarity. This includes every putative correction of size \(N^{-1+o(1)}\). The obstruction comes from the retained coarse bulk mode, before any issue of singular microscopic Hessians.

## Continuum acoustic correction and its interface layer

The [complete triangular acoustic symbol](finite-beta-triangular-acoustic-jacobian-32.md) is

$$
\sigma_n=-4\pi^2n+2\pi i-4\pi inC_n+4\pi^2n^2V_n,
\qquad n\ge1,
\qquad\operatorname{Re}\sigma_n<-0.99\,(4\pi^2n).
\tag{19}
$$

Consider the continuum operator defined by this symbol. The force moments (8) correspond to the coarse force with positive-mode Fourier coefficient
\(-(1-nC_n)/n\) at \(n=kM\), its opposite at \(-n\), and zero elsewhere. Its exact linear correction is therefore

$$
u_M(x)=\sum_{k\ge1}
\frac{2i(1-kMC_{kM})}{kM\,\sigma_{kM}}
\sin(2\pi kMx).
\tag{20}
$$

This is a calculation in the continuum acoustic model, not an assertion that (20) already inverts the finite-rank matrix on a growing high-frequency band. The coefficient bounds imply

$$
\|u_M\|_\infty<\frac{0.085}{M^2}.
\tag{21}
$$

Away from the block boundaries, its derivative has the explicit leading singularity

$$
\boxed{
u_M'(x)=\frac{i}{\pi M}\log\bigl(2|\sin\pi Mx|\bigr)
+\mathcal R_M(x),
\qquad \|\mathcal R_M\|_\infty<\frac{0.1}{M^2}.
}
\tag{22}
$$

Indeed, replacing \(\sigma_n\) by \(-4\pi^2n\) and \(1-nC_n\) by one gives
\(-i(2\pi^2M^2)^{-1}\sum_{k\ge1}\sin(2\pi kMx)/k^2\). Differentiation uses
\(\sum_{k\ge1}\cos(k\theta)/k=-\log(2|\sin(\theta/2)|)\). The derivative of the difference is absolutely summable. Using (19), its Gaussian part is at most \(1/(12\cdot0.99 M^2)\); the entire modular part is bounded by

$$
\frac1{M^2}
\left[\frac{4.32}{0.99\pi}+\frac{1.02}{0.99\pi^2}\right]
\frac{1/400}{1-1/400}.
\tag{23}
$$

Their sum is below \(0.1/M^2\), as enclosed by the [arithmetic program](finite-beta-mesoscopic-newton-obstruction-33.py) and [saved result](finite-beta-mesoscopic-newton-obstruction-33.json).

Thus the displacement scale predicted by the acoustic model agrees with the rigorous obstruction (18), but its derivative is not uniformly small through a sharp block boundary. A successful nonlinear construction must incorporate a smooth acoustic adjustment and resolve its interface layer. Sparse-forcing bounds alone do not remove this retained bulk mode or its logarithmic derivative.

## The concrete four-/five-site join

For the joined geometry used in [the different-density Schur certificate](finite-beta-two-density-schur-certificate-33.md), the first half of the folded circle has color fraction \(1/2\), and the second half has color fraction \(3/5\). Trace centering adds \(1/20\) to the coarse additive lifts. With

$$
p(x)=\frac12+\frac1{10}\mathbf1_{[1/2,1]}(x),
\qquad q(x)=x-p(x)+\frac1{20},
\tag{24}
$$

its folded first lift moment is

$$
b_1=e^{\pi i/10}\int_0^1 q(x)e^{2\pi ix}dx
=e^{\pi i/10}\frac{4/5}{2\pi i}.
\tag{25}
$$

The same full-source identity gives, for every sequence differing from that repeated joined array by \(o(1)\),

$$
\liminf_{N\to\infty}\frac1N\sum_i|f_{N,i}|
\ge\frac45|1-C_1(0)|
\ge\frac{19949}{25000}=0.79796.
\tag{26}
$$

Here ranks run through multiples of forty and the nondivisor condition is retained. Consequently, a stationary sequence in this fixed two-density layout cannot stay at vanishing distance from its initial positions. Its initial full Jacobian can be well conditioned while this obstruction persists.

The [complete physical Newton program](finite-beta-density-interface-newton-33.py) and [saved coordinates](finite-beta-density-interface-newton-33.json) start at that join at \(N=40\), retaining \(\delta_{40}\) and using 32 modes with a geometric tail bound. The independent interval step in the Schur certificate establishes an exact trace-zero critical point near the resulting center, with every omitted source mode enclosed. The candidate's maximum displacement from the join is \(0.1306712\), or \(5.22685\) in microscopic units; its maximum imaginary height is \(0.1440949\). These are floating diagnostics of the saved center, enlarged by at most \(10^{-10}\) for the certified point.

The finite-rank construction demonstrates that the different-density optical block and its acoustic Schur complement can both be inverted and that the complete nonlinear equation has a nearby zero at the computed center. It does not give a microscopic correction of the original joined array. Equations (16) and (26) explain why such a correction was the wrong target before the coarse acoustic adjustment. No all-rank triangular stationary sequence or physical-cycle contribution is asserted.
