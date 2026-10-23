# Coherent coefficient saddle and canonical bridge

Date: 2026-10-23. The coherent denominator has a uniform all-rank local saddle theorem at every fixed positive degree density. The exact coherent numerator admits a canonical-to-homogeneous transfer that preserves absolute values after signing and the order of rank and window limits. The unrestricted Gaussian branch is bounded coefficientwise by the denominator and therefore cannot explain the large finite-rank coherent norms. These deductions specify what a different complex branch must establish; they do not prove such a branch dominates the actual numerator or establish a rank-growing damped norm.

The exploration entry and the current report continuation were read in full. This note complements the [batch-33 coherent determinant](whittaker-positive-gram-transfer-33.md), the [real-saddle source obstruction](one-nome-real-saddle-source-obstruction-33.md), and the separate batch-34 complex-activity and canonical-determinant investigations. No new rank-sequence job is used here.

## Observable

Fix the physical nome

\[
p=\exp\left(-\frac{3.9}{51}-\frac{5\pi i}{102}\right),
\qquad
\kappa_m=\frac1{1-p^m},\qquad \alpha_m=|\kappa_m|.
\]

Put

\[
A(z)=\exp L(z),\qquad
L(z)=\sum_{m\ge1}\frac{\alpha_mz^m}{m},\qquad n=N^2.
\]

All coefficients of \(A\) are positive. Let

\[
P_{N,d}(U)=[t^d]\prod_{i=1}^N A(tU_i)^N,
\qquad
h_{N,d}=[z^d]A(z)^n,
\]

\[
M_{N,d}=\mathcal T_{N,p}
\bigl(P_{N,d}(U)P_{N,d}(U^{-1})\bigr),
\qquad
Z_N(z)=\sum_{d\ge0}M_{N,d}z^d.
\tag{1}
\]

Here \(\mathcal T_{N,p}\) is the normalized finite Whittaker functional, with its complete phase and bottom-part norm correction. The coherent lower bound is

\[
\|D_N|_{\Lambda_d}\|_+\ge\frac{|M_{N,d}|}{h_{N,d}}.
\tag{2}
\]

At fixed rank, the generating function is also exactly

\[
Z_N(z)=\mathcal T_{N,p}
\prod_{i=1}^NA(\sqrt z\,U_i)^NA(\sqrt z/U_i)^N.
\tag{3}
\]

Central invariance removes unequal source degrees, making (3) single-valued and holomorphic for \(|z|<1\). Formula (3) and the exact affine determinant are representations of the same signed observable.

## Denominator theorem

For \(\rho>0\), there is a unique \(r=r(\rho)\in(0,1)\) solving

\[
\rho=rL'(r)=\sum_{m\ge1}\alpha_mr^m.
\tag{4}
\]

Define

\[
V(r)=\sum_{m\ge1}m\alpha_mr^m,
\qquad
H(\rho)=L(r)-\rho\log r.
\tag{5}
\]

For integers \(d=d_N\) with \(d/N^2\) in a fixed compact subset of \((0,\infty)\), let \(r_N=r(d/N^2)\). Then

\[
\boxed{
h_{N,d}=
\frac{A(r_N)^{N^2}r_N^{-d}}
{\sqrt{2\pi N^2V(r_N)}}
\bigl(1+O(N^{-2})\bigr).
}
\tag{6}
\]

The error is uniform on that compact density set. In particular, every sequence with \(d_N/N^2\to\rho>0\) satisfies

\[
\lim_{N\to\infty}N^{-2}\log h_{N,d_N}=H(\rho).
\tag{7}
\]

This is an unconditional statement about the exact denominator, not an assumed numerator saddle.

To prove (6), let independent Poisson variables \(Y_m\) have means \(\alpha_mr^m/m\), and put \(X=\sum_m mY_m\). Their total intensity is finite, and

\[
\mathbb E s^X=\frac{A(rs)}{A(r)},\qquad
\mathbb EX=\rho,\quad\operatorname{Var}X=V(r).
\]

For \(n=N^2\) independent copies,

\[
\Pr\{X_1+\cdots+X_n=d\}
=h_{N,d}\frac{r^d}{A(r)^n}.
\tag{8}
\]

The characteristic function has lattice span one because the mode-one intensity is positive. Its modulus is strictly below one away from integer multiples of \(2\pi\), uniformly when \(r\) stays in a compact subinterval of \((0,1)\). Near zero, its centered logarithm is \(-V(r)\theta^2/2+O(\theta^3)\), with all derivatives uniformly bounded. Fourier inversion, a Gaussian neighborhood, and an exponentially small complement prove the local central-limit expansion. At the tuned mean \(n\rho=d\), the first odd correction integrates to zero, yielding relative error \(O(n^{-1})\). Equations (6)–(7) follow.

The rate is strictly concave:

\[
H'(\rho)=-\log r(\rho),\qquad
H''(\rho)=-\frac1{V(r(\rho))}<0.
\tag{9}
\]

It extends continuously to \(H(0)=0\).

## High-density denominator

Since \(\alpha_m-1=O(|p|^m)\),

\[
E(z)=(1-z)A(z)
=\exp\sum_{m\ge1}\frac{(\alpha_m-1)z^m}{m}
\]

is analytic and nonzero on \(|z|<|p|^{-1}\). Put

\[
c_0=\sum_{m\ge1}\frac{\alpha_m-1}{m},\qquad
c_1=\sum_{m\ge1}(\alpha_m-1),\qquad
c_2=\sum_{m\ge1}m(\alpha_m-1).
\]

As \(\rho\to\infty\), with \(q=\rho+1-c_1\), inversion of (4) gives

\[
1-r(\rho)=q^{-1}-c_2q^{-3}+O(q^{-4}),
\]

\[
\boxed{
H(\rho)=\log\rho+1+c_0
+\frac{1/2-c_1}{\rho}
+\frac{(c_1-c_1^2+c_2)/2-1/6}{\rho^2}
+O(\rho^{-3}).}
\tag{10}
\]

The companion [scalar diagnostic](whittaker-coherent-denominator-scalar-34.json) records numerical evaluations

\[
c_0\simeq6.69519307628,\quad
c_1\simeq7.64880436396,\quad
c_2\simeq-12.3025730083.
\]

It also gives \(r(10)\simeq0.786805724\), \(r(15)\simeq0.882884648\), and \(r(20)\simeq0.924172604\). These decimal evaluations are diagnostic; the proof of (6) and the asymptotic expansion do not depend on their certification. The sizeable shift \(c_1\) means that a pure Hall approximation at density \(\rho\) is quantitatively poor in the observed density range.

Equation (10) concerns the denominator only. It does not justify interchanging the fixed-rank large-degree limit of the coherent numerator with a quadratic-rank limit.

## Exact canonical criterion

Fix \(0<\eta<1\), with the physical choice \(\eta=6/7\), and define

\[
\mathcal R_N(\eta)=\sup_{d\ge0}
\eta^d\frac{|M_{N,d}|}{h_{N,d}}.
\]

For every \(0<x<1\) and every phase \(\phi\), the triangle inequality gives

\[
\boxed{
\mathcal R_N(\eta)
\ge\frac{|Z_N(\eta x e^{i\phi})|}{A(x)^{N^2}}.
}
\tag{11}
\]

Indeed, \(|M_{N,d}|\le\mathcal R_N\eta^{-d}h_{N,d}\), and the positive denominator sum is exactly \(\sum_d h_{N,d}x^d=A(x)^{N^2}\). Thus an all-rank estimate

\[
\liminf_NN^{-2}\log|Z_N(u)|
>L(|u|/\eta),\qquad |u|<\eta,
\tag{12}
\]

would prove positive quadratic growth of the damped actual operator norm. No coefficientwise complex saddle is needed for this implication. A numerical finite-rank value or a formal action is not an estimate of the form (12).

## Phase maximum and absolute coefficient pressure

There is a rigorous converse at exponential accuracy. Define

\[
Q_N(x)=\max_{\phi}|Z_N(xe^{i\phi})|,
\qquad
W_N(x)=\sum_{d\ge0}|M_{N,d}|x^d.
\]

The established [entire Whittaker norm bound](one-nome-whittaker-norm-obstruction-32.md) has constants \(C_p,K_p<\infty\), independent of \(N,d\), such that

\[
|M_{N,d}|\le C_pe^{K_pN^2}h_{N,d}.
\tag{13}
\]

Explicitly one may take

\[
C_p=|(p;p)_\infty|^{-1},\quad
K_p=\sum_m\frac{|\alpha_m-1|}{m}
+\sum_m\frac{(\Re(1-\kappa_m))_+}{m}.
\]

Consequently, for every fixed \(0<x<1\), there is a finite \(R_x\) such that

\[
\boxed{Q_N(x)\le W_N(x)
\le\sqrt{R_xN^2+1}\,Q_N(x)+C_pe^{-N^2}.}
\tag{14}
\]

The constants can be chosen uniformly for \(x\) in a compact subinterval of \((0,1)\).

For the proof, choose \(x<x'<1\). The tail above degree \(RN^2\) obeys

\[
\sum_{d>RN^2}|M_{N,d}|x^d
\le C_p\exp\{N^2[K_p+L(x')-R\log(x'/x)]\}.
\]

Choose \(R\) making the bracket at most \(-1\). Cauchy–Schwarz on the remaining \(RN^2+1\) coefficients and Parseval bound that prefix by \(\sqrt{RN^2+1}\,Q_N(x)\). Since \(M_{N,0}=1\), also \(Q_N(x)\ge1\). This proves (14).

Thus a sharp phase maximum of the actual canonical numerator cannot occupy an exponentially narrow phase set that invalidates its comparison with the absolute homogeneous coefficient pressure. The statement retains the signs inside every \(M_{N,d}\).

## Exposed-density transfer

Suppose the actual canonical limit

\[
\mathcal P(\tau)=\lim_{N\to\infty}
N^{-2}\log Q_N(e^\tau),\qquad \tau<0,
\tag{15}
\]

exists on an open interval, and is differentiable at \(\tau_0\), with

\[
\rho=\mathcal P'(\tau_0)>0.
\]

These are hypotheses to be proved for the actual integral. By (14), \(\mathcal P\) is also the limit of \(N^{-2}\log W_N(e^\tau)\), hence is convex. Then the complete homogeneous window has the all-rank rate

\[
\boxed{
\lim_{\epsilon\downarrow0}\liminf_{N\to\infty}
\frac1{N^2}\log
\sum_{|d/N^2-\rho|<\epsilon}|M_{N,d}|
=
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}
\frac1{N^2}\log
\sum_{|d/N^2-\rho|<\epsilon}|M_{N,d}|
=\mathcal P(\tau_0)-\rho\tau_0.
}
\tag{16}
\]

For each fixed \(\epsilon>0\), differentiability allows a sufficiently small fixed positive or negative tilt \(\delta\) for which the weights outside the indicated window have a strict Chernoff gap. For example the upper tail has exponent relative to the total tilted sum bounded by

\[
\mathcal P(\tau_0+\delta)-\mathcal P(\tau_0)
-\delta(\rho+\epsilon)<0.
\]

The lower tail is analogous. Thus the tilted window carries the whole pressure at every sufficiently large rank. Removing its factor \(e^{\tau_0d}\), then shrinking \(\epsilon\), proves (16). No subsequence selection is used.

Combining the uniform denominator theorem with (16) gives the sharper weighted result

\[
\boxed{
\lim_{\epsilon\downarrow0}\liminf_{N\to\infty}
\frac1{N^2}\log
\max_{|d/N^2-\rho|<\epsilon}
\left(\eta^d\frac{|M_{N,d}|}{h_{N,d}}\right)
=
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}
\frac1{N^2}\log
\max_{|d/N^2-\rho|<\epsilon}
\left(\eta^d\frac{|M_{N,d}|}{h_{N,d}}\right)
=\mathcal P(\tau_0)-\rho\tau_0-H(\rho)+\rho\log\eta.
}
\tag{17}
\]

The number of degrees in a fixed window is only \(O(N^2)\), so replacing its sum by its maximum costs no quadratic exponent. A positive right-hand side proves a fixed-density obstruction to the proposed rank-uniform damped norm bound. It remains an operator obstruction, not a positive pressure theorem for the signed physical index.

## Gaussian branch obstruction

The unrestricted stable Whittaker pairing of the same coherent sources is exactly

\[
Z_N^{\mathrm{stable}}(z)
=\exp\{N^2F_0(z)\},
\qquad
F_0(z)=\sum_{m\ge1}\frac{\overline\kappa_m z^m}{m}
=-\log(z;\overline p)_\infty.
\tag{18}
\]

For example, in the power-sum basis the coherent source coefficient is \(N^{\ell(\nu)}\alpha_\nu/z_\nu\). Pairing its two copies against the stable bilinear norm multiplies by \(z_\nu/\kappa_\nu\); the resulting cycle weight is \(\alpha_m^2/\kappa_m=\overline\kappa_m\), proving (18).

Since \(|\overline\kappa_m|=\alpha_m\), coefficientwise triangle majorization gives

\[
\boxed{\bigl|[z^d]e^{N^2F_0(z)}\bigr|\le h_{N,d}
\quad\text{for every }N,d.}
\tag{19}
\]

Hence the unrestricted branch has coherent ratio at most one, even before degree damping. This is stronger than a comparison at one real fugacity. No choice of complex fugacity or formal coefficient saddle of that branch can overcome (19).

The formal full-support density has moments

\[
u_{\pm m}=\frac{1-p^m}{|1-p^m|}z^{m/2},
\]

and its action is (18). At fixed homogeneous density, its fugacity saddle must solve

\[
\rho=zF_0'(z)=\sum_m\overline\kappa_m z^m,
\tag{20}
\]

which is generally complex. The denominator saddle (4) is real and different. A density zero found while varying real positive \(z\) is therefore only a canonical transition candidate, not automatically a transition on the constrained homogeneous saddle.

The actual finite operator equals the identity on stable degrees \(d<N\); consequently its coherent coefficients agree with (18) there. The observed large coherent ratios are necessarily finite-rank effects that become nonuniform beyond that range. Any winning asymptotic must retain a different complex saddle, a support/contour transition, or an equivalent nonperturbative finite-rank contribution. Formula (19) does not identify which of these occurs.

## Conditional allocation and the Hall reference

There is an exact probabilistic description of the homogeneous coherent polynomial, although the Whittaker functional applied to it remains complex. For any \(0<r<1\), take independent integer variables \(K_1,\ldots,K_N\) with

\[
\mathbb E s^{K_i}=\left(\frac{A(rs)}{A(r)}\right)^N.
\]

Then

\[
\boxed{\frac{P_{N,d}(U)}{h_{N,d}}
=\mathbb E\left[\prod_iU_i^{K_i}\,\middle|\,
\sum_iK_i=d\right].}
\tag{21}
\]

Conditioning removes \(r\), so the representation is exact at any convenient tilt. In particular the modulus is at most one on the unitary torus. Equation (21) isolates the allocation fluctuations retained by homogeneous extraction; it does not turn the complete numerator into a positive integral.

At the Hall point \(p=0\), one has \(A_0(z)=(1-z)^{-1}\) and

\[
h^{(0)}_{N,d}=\binom{N^2+d-1}{d},\qquad
\mu_{N,d}(dU)=\frac{|P^{(0)}_{N,d}(U)|^2}{h^{(0)}_{N,d}}\,dU.
\tag{22}
\]

This is a probability measure. The Schur Cauchy identity proves \(M^{(0)}_{N,d}=h^{(0)}_{N,d}\), because the coherent evaluation alphabet has exactly \(N\) variables and lies in the Hall restriction range.

For \(d/N^2\to\rho>0\), this positive reference measure concentrates at quadratic exponential speed, up to center rotation, on the Poisson profile with moments

\[
u_m=t^m,\qquad t=\sqrt{\frac{\rho}{1+\rho}}.
\tag{23}
\]

Indeed, its canonical mixture is the center average of the circular Jacobi density \(|\det(1-tU)|^{-2N}\), with partition function \((1-t^2)^{-N^2}\). The Haar equilibrium energy completes exactly to

\[
-\sum_{m\ge1}\frac{|u_m-t^m|^2}{m}
+\sum_{m\ge1}\frac{t^{2m}}m,
\]

whose unique maximizing measure is the positive Poisson density. The standard Haar empirical-measure Laplace principle used in the linked real-saddle note supplies a strict quadratic gap outside any neighborhood of that profile. Choose the canonical activity \(t_N^2=d/(N^2+d)\), which tends to \(\rho/(1+\rho)\). The degree distribution is negative binomial, and its probability at the tuned degree \(d\) is only polynomially small by (6). The equilibrium gap is uniform for these activities in a compact neighborhood, so conditioning on that degree preserves it.

This reference has Poisson tails rather than an automatically valid Gaussian point-clump expansion. An exact center-invariant check is

\[
\mathbb E_{\mu_{N,d}}|\operatorname{Tr}U|^2
=N^2\frac{h^{(0)}_{N,d-1}}{h^{(0)}_{N,d}}
+1-\frac{h^{(0)}_{N,d-N}}{h^{(0)}_{N,d}},
\tag{24}
\]

where a negative-degree coefficient is zero. To obtain (24), the unaveraged canonical measure is the unitary Möbius image of Haar measure, and its trace moment is \(N^2t^2+1-t^{2N}\). This follows by expanding the Möbius map in Haar power sums and using \(\mathbb E|\operatorname{Tr}V^k|^2=\min(k,N)\). Multiplying by \((1-t^2)^{-N^2}\) and extracting \((t^2)^d\) proves (24). In particular,

\[
N^{-2}\mathbb E_{\mu_{N,d}}|\operatorname{Tr}U|^2
\longrightarrow\frac{\rho}{1+\rho}<1
\]

at every finite density. Thus replacing the homogeneous reference by a scalar unitary configuration is not uniform on the desired quadratic degree scale.

## Continuation criterion

The remaining analytic obligation is the actual signed numerator pressure, with its contributing contour and competing terms controlled. A useful sufficient target is (12) at one fixed complex activity; a sharper target is a phase-max pressure satisfying the hypotheses of (15)–(17). The formal Gaussian action cannot meet either winning coefficient criterion by (19). The real-equilibrium compensation theorem also remains in force, but does not cover a genuine complex equilibrium or the homogeneous selection above.

The fixed-rank large-degree coherent limit and the finite-rank certificates motivate these targets. They do not establish them. No claim of a rank-growing damped norm, a signed-index phase, or a counterexample to the original four-charge window equality is made here.
