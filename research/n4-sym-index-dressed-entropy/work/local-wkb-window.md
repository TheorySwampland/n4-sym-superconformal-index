# Local complex asymptotic and coefficient window

An asymptotic formula for the full index on a complex open neighborhood does not by itself imply a local four-charge coefficient lower bound. This remains false when its logarithmic Hessian is positive definite, the coefficients are signed integers, the vacuum coefficient is one, and the support lies in the physical cone. The missing input can instead be expressed as a differentiable upper bound for the entire fugacity torus which meets the local phase value. That additional condition does imply the desired window rate, without a Hessian assumption or a previously established canonical pressure limit.

The counterexample below is an auxiliary sequence of generating functions. It is not a counterexample to the superconformal-index proposition.

## Setting

Put \(n=N^2\), and write
\[
f_N(z)=\sum_{a\in\mathbb Z^4}c_N(a)z^a,
\qquad
z_*=r e^{i\theta_*},\qquad r_j>0.
\]
The local asymptotic under consideration is
\[
f_N(z)=\exp\{nF(z)+o(n)\}
\tag{1}
\]
uniformly on a complex open neighborhood of \(z_*\), with a holomorphic logarithm there. A stronger version has a relative error \(1+O(e^{-cn})\). Define logarithmic derivatives by \(D_j=z_j\partial_{z_j}\), and suppose
\[
\alpha=DF(z_*)\in\mathbb R^4.
\tag{2}
\]
The suggested local coefficient rate is
\[
S_* = \operatorname{Re}F(z_*)-\alpha\cdot\log r.
\tag{3}
\]
For the index, the relevant support cone and convergence chamber are those in [envelope.md](envelope.md):
\[
C=\{a:a_i\ge0,\ a_i+a_4\ge0\ (i=1,2,3)\},
\]
\[
K=\{\beta:\beta_i>0,\ \beta_4>0,\ \beta_1+\beta_2+\beta_3-\beta_4>0\},
\qquad r=e^{-\beta}.
\]
The exact absolute majorant and the polynomial count of charges below a fixed multiple of \(n\) imply the norm equivalence in [toeplitz-norm.md](toeplitz-norm.md): locally uniformly for \(\beta\in K\),
\[
\frac1n\log A_N(\beta)
=\frac1n\log M_N(\beta)+o(1),
\tag{4}
\]
where
\[
A_N(\beta)=\sum_a|c_N(a)|e^{-\beta\cdot a},\qquad
M_N(\beta)=\max_\theta|f_N(e^{-\beta+i\theta})|.
\]
Equation (4) concerns the full torus. A local phase value is only a lower bound for either norm.

## Integer counterexample with positive Hessian

Let
\[
P(w)=5w^2-5w^3+2w^4,
\qquad
f_N(z)=1+\left[\prod_{j=1}^4P(2z_j)\right]^n,
\qquad
z_*=(1/2,1/2,1/2,1/2).
\tag{5}
\]
This point is in the physical convergence chamber: \(|x_i|=|y|=1/2\), while \(|q|=|x_1x_2x_3/y|=1/4\).

Since \(P(1)=2\), choose a sufficiently small polydisc \(U\) about \(z_*\) on which each \(P(2z_j)\) lies in the disk \(|w-2|<1/2\). Its logarithm has an unambiguous holomorphic branch agreeing with \(\log2\) at the center. Set
\[
F(z)=\sum_{j=1}^4\log P(2z_j).
\]
On this same fixed complex open neighborhood,
\[
f_N(z)=e^{nF(z)}\left[1+e^{-nF(z)}\right]
=e^{nF(z)}\left[1+O(e^{-cn})\right]
\tag{6}
\]
uniformly, because \(\inf_U\operatorname{Re}F\ge4\log(3/2)>0\). Thus the example satisfies a stronger hypothesis than (1).

At \(w=1\),
\[
P=2,\qquad DP=3,\qquad D^2P=7.
\]
Consequently,
\[
F(z_*)=4\log2,\qquad
DF(z_*)=(3/2,3/2,3/2,3/2),
\qquad
D_iD_jF(z_*)=\frac54\delta_{ij}.
\tag{7}
\]
The Hessian is positive definite, and the corresponding phase is a strict local maximum of \(\operatorname{Re}F\) on its radius torus. The target \(\alpha=(3/2)^4\) is strictly inside \(C\).

All coefficients are integers, the vacuum coefficient is one, and the exact support satisfies
\[
\operatorname{supp}c_N
\subset\{0\}\ \cup\
\{a\in\mathbb Z^4:2n\le a_j\le4n\text{ for every }j\}.
\tag{8}
\]
In particular the support lies in \(C\), and for every fixed \(0<\epsilon<1/2\),
\[
\sum_{\|a/n-\alpha\|_\infty<\epsilon}|c_N(a)|=0
\qquad\text{for every }N.
\tag{9}
\]
The local rate with the question's added one is zero, whereas (3) would give
\[
S_*=10\log2>0.
\tag{10}
\]

The example has coarse exponential bounds on every fixed radius. In fact its alternating coefficient signs give the exact absolute norm
\[
\sum_a|c_N(a)|r^a
=1+\left[\prod_{j=1}^4
\left(20r_j^2+40r_j^3+32r_j^4\right)\right]^n.
\tag{11}
\]
At \(r=(1/2)^4\), this is \(1+12^{4n}\), and the same value is attained by the torus maximum at \(z=(-1/2)^4\). The local phase has pressure \(4\log2\), while the full positive norm has pressure \(4\log12\).

The conclusion is about the insufficiency of unspecified \(e^{O(n)}\) global bounds. Equation (11) is not asserted to obey every numerical upper majorant specific to the exact index, and the sequence (5) does not satisfy its matrix-integral definition. A numerical majorant can help only through an additional comparison, such as the matching condition proved below.

## Prescribed local phase

The obstruction is not restricted to the particular local function in (7). The constructive lemma in [local-wkb-construction.md](local-wkb-construction.md) applies to any prescribed holomorphic \(F\) near a point in \((\mathbb C^*)^4\).

Choose nested polydiscs \(P_r\Subset P_R\) around that point which avoid the coordinate hyperplanes, and an integer vector \(k\) with \(k_j>\alpha_j+\epsilon\). Form
\[
H_n(z)=z^{-nk}e^{nF(z)}.
\]
Truncating its Taylor series about \(z_*\) to degree \(L n\) in each variable, for a sufficiently large fixed \(L\), produces a polynomial \(q_n\) such that
\[
z^{nk}q_n(z)=e^{nF(z)}[1+O(e^{-cn})]
\quad\text{on }P_r.
\tag{12}
\]
Every exponent of the left side has \(a_j\ge nk_j\), and its weighted absolute coefficient norm is \(e^{O(n)}\) on every fixed radius. Thus an entire prescribed local holomorphic germ, including all its derivatives, is compatible with an empty target window.

The construction note also preserves integer real coefficients and a vacuum equal to one. At a nonreal point of the punctured unit polydisc, an explicit polynomial selector combines the approximation with its coefficientwise conjugate, remaining exponentially accurate on the original patch and making every coefficient real. Its degree remains \(O(n)\), its norm remains \(e^{O(n)}\), and its support stays above the same coordinatewise lower degree. Choosing \(k\) sufficiently large then makes rounding the coefficients to integers exponentially negligible on the local patch. The vacuum is retained by approximating \(e^{nF}-1\) in the high-degree block and adding one. This applies to an arbitrary prescribed holomorphic \(F\) at such a nonreal point; a real interpolation point instead requires the corresponding reality condition. Choosing every \(k_j>0\) puts the nonvacuum support inside \(C\). These extensions still assert only coarse exponential global bounds with construction-dependent constants, not a specified numerical index majorant.

## Why a local extraction does not suffice

For (5), write \(a_n=n\alpha\) along the even-\(N\) subsequence, so its components are integral. The local inverse Fourier integrand satisfies
\[
F(z_*e^{i\theta})-i\alpha\cdot\theta
=4\log2-\frac58\|\theta\|_2^2+O(\|\theta\|_2^3).
\tag{13}
\]
The integral over a sufficiently small fixed box around \(\theta=0\) therefore has the ordinary nonzero Gaussian saddle asymptotic
\[
\int_{[-\delta,\delta]^4}
f_N(z_*e^{i\theta})e^{-ia_n\cdot\theta}
\frac{d^4\theta}{(2\pi)^4}
\sim
\frac{16^n}{(2\pi n)^2(5/4)^2}.
\tag{14}
\]
Nevertheless the integral over the full torus is \(c_N(a_n)z_*^{a_n}=0\). The complementary phase region cancels (14). A valid local saddle calculation is not a lower bound for an exact coefficient.

The same issue appears with a Gaussian wave packet. Let \(K_{n,\lambda}\) be the periodized Gaussian whose Fourier coefficients are
\[
\widehat K_{n,\lambda}(b)=e^{-\|b\|_2^2/(2n\lambda)},\qquad\lambda>0.
\]
Then the exact transform is
\[
\begin{aligned}
T_{N,\lambda}(a_n)
&=\int_{\mathbb T^4}f_N(z_*e^{i\theta})
e^{-ia_n\cdot\theta}K_{n,\lambda}(\theta)
\frac{d^4\theta}{(2\pi)^4}\\
&=\sum_a c_N(a)z_*^a
e^{-\|a-a_n\|_2^2/(2n\lambda)}.
\end{aligned}
\tag{15}
\]
This transform is not supported on a charge window. If the absolute coefficient pressure is bounded above by \(H\), the contribution outside a Euclidean window of radius \(\epsilon\) in \(a/n\) is bounded only by
\[
\exp\left\{n\left[H-\frac{\epsilon^2}{2\lambda}+o(1)\right]\right\}.
\tag{16}
\]
If the whole-torus modulus has pressure at most \(G\), while the known phase neighborhood has angular radius \(\delta\), its omitted phase region is bounded by
\[
\exp\left\{n\left[G-\frac{\lambda\delta^2}{2}+o(1)\right]\right\}.
\tag{17}
\]
The harmless Gaussian normalization and fixed-dimensional volume factors have logarithm \(o(n)\). Increasing \(\lambda\) suppresses (17) but weakens (16). To make both elementary estimates smaller than a local value \(e^{nL}\), one needs
\[
\frac{\lambda\delta^2}{2}>G-L,
\qquad
\frac{\epsilon^2}{2\lambda}>H-L.
\tag{18}
\]
When both pressure gaps are positive, these conditions cannot hold for arbitrarily small \(\epsilon\): they require \(\epsilon\delta>2\sqrt{(G-L)(H-L)}\). This is a limitation of the proposed leakage estimate, not an assertion that no other localization can work. The exact counterexamples establish that some additional global information really is necessary.

## Matching torus upper theorem

Here is a sufficient condition suited to the exact signed index. It requires only one phase lower bound and an upper bound at nearby radii.

Fix \(\beta\in K\), put \(r=e^{-\beta}\), and write
\[
A_N(t)=\sum_a|c_N(a)|r^a e^{t\cdot a},\qquad
M_N(t)=\max_\theta|f_N(r e^{t+i\theta})|.
\tag{19}
\]
Assume the support and coarse bounds needed for (4), uniformly on a neighborhood of \(t=0\). Suppose a real function \(G\), differentiable at zero, obeys
\[
\limsup_{N\to\infty}\frac1n\log M_N(t)\le G(t)
\quad\text{for all sufficiently small real }t,
\tag{20}
\]
and one phase supplies the matching lower bound
\[
\liminf_{N\to\infty}\frac1n\log|f_N(z_*)|
\ge G(0)=L.
\tag{21}
\]
Set \(\alpha=\nabla G(0)\). Then
\[
\boxed{
s_-(\alpha)=s_+(\alpha)=L+\beta\cdot\alpha.
}
\tag{22}
\]
No sign condition is imposed on the coefficients. No nondegenerate Hessian, unique phase maximum, or canonical pressure limit away from zero is required.

To prove this, (4) and (20) give the same upper bound for \(n^{-1}\log A_N(t)\). Also \(A_N(0)\ge|f_N(z_*)|\), so
\[
\frac1n\log A_N(0)\longrightarrow L.
\tag{23}
\]
For a fixed \(\epsilon>0\), differentiability allows sufficiently small \(u>0\) in each coordinate direction such that
\[
G(\pm u e_j)\le L\pm u\alpha_j+\frac12u\epsilon.
\]
Positivity of the absolute coefficient sum then yields
\[
\sum_{\pm(a_j/n-\alpha_j)\ge\epsilon}|c_N(a)|r^a
\le e^{-nu(\pm\alpha_j+\epsilon)}A_N(\pm u e_j)
\le e^{n[L-u\epsilon/2+o(1)]}.
\tag{24}
\]
There are only eight such tails. Subtracting their sum from (23) proves
\[
\frac1n\log\sum_{\|a/n-\alpha\|_\infty<\epsilon}|c_N(a)|r^a
\longrightarrow L.
\tag{25}
\]
Inside this window, multiplication by \(r^{-a}=e^{\beta\cdot a}\) changes the scaled logarithm by a quantity between \(\beta\cdot\alpha-\epsilon\|\beta\|_1\) and \(\beta\cdot\alpha+\epsilon\|\beta\|_1\). Taking the two rank limits and then \(\epsilon\downarrow0\) gives (22). For the index the vacuum makes \(L\ge0\), and \(\beta\cdot\alpha\ge0\) for \(\alpha\in C\), so the added one in the definition does not change the result.

If the local complex asymptotic (1) is available, let
\[
\phi(t)=\operatorname{Re}F(z_*e^t).
\]
Then \(G(t)\ge\phi(t)\), since the full torus maximum is at least this one phase value. If \(G(0)=\phi(0)\), their difference has a local minimum at zero. Differentiability therefore forces
\[
\nabla G(0)=\nabla\phi(0)=\operatorname{Re}DF(z_*).
\tag{26}
\]
When (2) holds, the charge selected by (22) is exactly the local saddle charge. Thus a differentiable torus upper bound touching the local WKB phase closes the coefficient-window step.

## Finite tilt certificate

A fixed-window lower bound needs even less. Let a phase lower bound have rate \(L\). For a fixed \(\epsilon>0\) and target \(\alpha\), suppose that for every coordinate and sign there is a positive \(u\) and a torus pressure upper bound \(U(\pm u e_j)\) satisfying
\[
U(\pm u e_j)-u(\pm\alpha_j+\epsilon)<L.
\tag{27}
\]
The argument (24) makes the entire exterior weighted absolute mass exponentially smaller than the phase value. Hence the interior weighted mass has lower rate at least \(L\), and its unweighted lower rate is at least
\[
L+\beta\cdot\alpha-\epsilon\|\beta\|_1.
\tag{28}
\]
This statement does not require an upper bound at zero or a differentiable envelope. Those stronger hypotheses provide (27) for every \(\epsilon>0\) and the matching upper rate. It identifies eight quantitative tilted-radius comparisons which would suffice after an actual full-index phase asymptotic has been proved.

## Equal-angular restriction

The equal-angular relation is \(y^2=x_1x_2x_3\). On one local branch, write
\[
y=\sigma\exp\left[\frac12(\log x_1+\log x_2+\log x_3)\right],
\qquad \sigma\in\{1,-1\}.
\]
The restriction sees only the three projected charges
\[
B_i=2a_i+a_4,
\tag{29}
\]
with signed fiber sums carrying the factor \(\sigma^{a_4}\). It does not resolve the direction \((-1,-1,-1,2)\). For example, \((x_1x_2x_3)^n\) and \(y^{2n}\) have identical equal-angular restrictions and different four-charge supports, both in \(C\).

Thus even a matching canonical result on that three-dimensional complex slice can only address projected charge information. A four-charge application of (20)–(27) requires independent real radius tilts in all four directions. A complex open neighborhood is needed to discuss all four derivatives of the local phase, but the counterexample shows that this openness alone does not supply the global torus comparisons.

## Consequence for the research task

A complete small-Cardy full-index asymptotic would be a substantial canonical result. The next coefficient step is not automatic from local analyticity or a nondegenerate saddle. One sufficient next target is a differentiable whole-torus upper bound, valid under four independent radius tilts, whose value meets the local phase. Alternatively, the eight strict inequalities (27) prove any specified fixed window. The known coarse majorants provide finiteness and norm equivalence; their possible gap above the local phase is exactly the missing comparison in this route.
