# Grand Ward trace and fermion representation

The normalized grand Haar function has two exact representations that preserve arbitrary mode sources: an average of Borodin–Okounkov gap determinants, and a normalized thermal trace of the $q$-Whittaker width operator. Neither removes the operation outside the fermion determinant. A positive Hermitian determinantal process on the original eigenangles is ruled out by its rank variance. Separately, a direct comparison proves a degree-exponential diagonal bound with a parameter-independent base on the positive real $(q,u)$ slice. It does not prove the joint parameter Wiener bound or connected estimate (13) of [ward-connected-diagonal.md](ward-connected-diagonal.md). The derivations below have not received independent review.

## Normalization

Use

$$
\begin{aligned}
Z_N(\mathbf c)&=\mathbb E_{U(N)}\exp\left(\sum_{m\ge1}c_m\frac{|p_m|^2}{m}\right),\\
Z(\xi;\mathbf c)&=\sum_{N\ge0}\xi^N Z_N(\mathbf c),\\
F_N(\mathbf c)&=Z_N(\mathbf c)\prod_{m\ge1}(1-c_m),\\
F(\xi;\mathbf c)&=(1-\xi)\sum_{N\ge0}\xi^N F_N(\mathbf c).
\end{aligned}
\tag{1}
$$

The background and source deformation are

$$
M_m=(1-q^m)(1-u^m),\qquad
c_m=1-M_m,\qquad
c_m(\mathbf t)=\frac{c_m-t_m}{1-t_m}.
\tag{2}
$$

The same-cycle diagonal generating function is exactly

$$
D(\mathbf t)=\sum_{\nu}r_\nu\prod_m t_m^{n_m(\nu)}
=\frac{F(\xi;\mathbf c(\mathbf t))}{F(\xi;\mathbf c)}.
\tag{3}
$$

The target connected quantity for a multiindex $\mathbf j\ne0$ is

$$
\mathcal K_{\mathbf j}
=\left.\prod_mM_m^{j_m}\partial_{\mathbf c}^{\mathbf j}\log F(\xi;\mathbf c)\right|_{\mathbf c=\mathbf c(q,u)}.
\tag{4}
$$

All source identities below first hold formally. Positive-measure and analytic assertions are stated separately.

## Averaged gap determinant

Start with finitely many real sources $0\le c_m<1$. Let $a_m$ be independent circular complex Gaussians with $\mathbb E|a_m|^2=c_m/m$, and define

$$
\phi_a(z)=\exp\left(\sum_m(a_mz^m+\overline{a_m}z^{-m})\right),\qquad
D_N(\phi_a)=\det[(\phi_a)_{i-j}]_{i,j=0}^{N-1}.
$$

Gaussian integration and the unitary Toeplitz identity give $Z_N(\mathbf c)=\mathbb E_aD_N(\phi_a)$. This is the Hubbard–Stratonovich representation used in [Murthy, §3](https://arxiv.org/pdf/2202.06897).

Write $\phi_a=\phi_{a,-}\phi_{a,+}$, where the factors contain the negative and positive Fourier powers respectively, and put $b_a=\phi_{a,-}/\phi_{a,+}$. On $\ell^2(\mathbb Z_{\ge0})$, set

$$
H(b_a)_{ij}=(b_a)_{i+j+1},\qquad
Q_N=\mathbf1_{\{N,N+1,\ldots\}},\qquad
K_N(a)=Q_NH(b_a)H(b_a)^*Q_N.
$$

The [Borodin–Okounkov formula](https://arxiv.org/abs/math/9907165), in the paired-conjugate case, is

$$
D_N(\phi_a)=\exp\left(\sum_m m|a_m|^2\right)\det(1-K_N(a)).
\tag{5}
$$

Indeed, the usual second Hankel factor is $H(\widetilde{b_a^{-1}})=H(b_a)^*$ because $|b_a|=1$ on the circle. Thus $K_N$ is a positive contraction and its gap determinant lies in $[0,1]$. The fermionic Fredholm expansion also appears as [Murthy, Theorem 4.1](https://arxiv.org/pdf/2202.06897).

Absorb the exponential in (5) into the Gaussian density. If

$$
v_m=\frac{c_m}{1-c_m},\qquad
\mathbb E_v|a_m|^2=\frac{v_m}{m},
$$

the elementary one-mode change of variance gives

$$
\boxed{
F_N(\mathbf c)=\mathbb E_v\det(1-K_N(a)),\qquad
F(\xi;\mathbf c)=(1-\xi)\sum_{N\ge0}\xi^N\mathbb E_v\det(1-K_N(a)).
}
\tag{6}
$$

For $0\le\xi<1$, the last expression is an expectation over an independent geometric rank and the Gaussian field. At the positive real background, the variances decay exponentially, so truncation in the modes extends (6) to all modes. The bound by one supplies domination for the normalized gap determinant and the rank sum. Complex source identities can instead be read as formal Gaussian contraction identities; a complex covariance is not a positive probability measure.

The actual marker deformation has a particularly simple effect:

$$
\boxed{
v_m(\mathbf t)=\frac{c_m(\mathbf t)}{1-c_m(\mathbf t)}
=\frac1{M_m}-1-\frac{t_m}{M_m}.
}
\tag{7}
$$

At $0<q,u<1$,

$$
v_m(0)=\sum_{\substack{i,j\ge0\\(i,j)\ne(0,0)}}(q^iu^j)^m.
\tag{8}
$$

Equation (7) linearizes the marker dependence of the covariance, but the logarithm needed in (4) remains the logarithm of the averaged determinant in (6). Replacing it by the average logarithm, or replacing the averaged determinant by the determinant of an averaged kernel, is not an identity. In particular, Wick's theorem for the conditional fermion state does not by itself give the required connected bound after the Gaussian and rank averages.

## Width trace

There is also a source-preserving reduction to a single thermal trace. Let $P_\lambda,Q_\lambda$ be dual $q$-Whittaker bases, define

$$
w_m=\frac{c_m-q^m}{1-q^m},\qquad
\Psi_{\mathbf w}p_\nu=\left(\prod_mw_m^{n_m(\nu)}\right)p_\nu,\qquad
\mathsf Q_\xi P_\lambda=\xi^{\lambda_1}P_\lambda.
$$

Contract the restricted Cauchy identity of [Imamura–Mucciconi–Sasamoto, Theorem 1.1 and Remark 1.2](https://arxiv.org/html/2106.11913v2#S1.SS1) with covariance $c_m-q^m=(1-q^m)w_m$. The $q$-Whittaker scalar product supplies precisely the factor $1-q^m$. The result is

$$
Z_N(\mathbf c)
=\sum_{\lambda_1\le N}
\frac{\langle P_\lambda,\Psi_{\mathbf w}Q_\lambda\rangle_{q,0}}
{(q;q)_{N-\lambda_1}}.
\tag{9}
$$

The periodic skew-Schur contraction behind (9) is the same one recorded in [ward-kernel.md](ward-kernel.md). Summing $N$ uses

$$
\sum_{N\ge\lambda_1}\frac{\xi^N}{(q;q)_{N-\lambda_1}}
=\frac{\xi^{\lambda_1}}{(\xi;q)_\infty},
$$

and therefore

$$
Z(\xi;\mathbf c)=\frac{\operatorname{Tr}(\Psi_{\mathbf w}\mathsf Q_\xi)}{(\xi;q)_\infty}.
\tag{10}
$$

Normalize the oscillator trace by

$$
\mathcal H_\xi(\mathbf w)
=\frac{\operatorname{Tr}(\Psi_{\mathbf w}\mathsf Q_\xi)}{\operatorname{Tr}\Psi_{\mathbf w}},\qquad
\operatorname{Tr}\Psi_{\mathbf w}=\prod_m(1-w_m)^{-1}.
$$

Since $1-c_m=(1-q^m)(1-w_m)$, equation (10) yields

$$
\boxed{
F(\xi;\mathbf c)
=\frac{(q;q)_\infty}{(\xi q;q)_\infty}\mathcal H_\xi(\mathbf w).
}
\tag{11}
$$

At the background $w_m=u^m$, the source is $u^D$, so

$$
\operatorname{Tr}(u^D\mathsf Q_\xi)
=\sum_\lambda u^{|\lambda|}\xi^{\lambda_1}
=\frac1{(\xi u;u)_\infty},\qquad
\mathcal H_\xi((u^m)_m)=\frac{(u;u)_\infty}{(\xi u;u)_\infty}.
\tag{12}
$$

This recovers the exact vacuum product. Since the change from $\mathbf c$ to $\mathbf w$ is linear, all repeated derivatives are included in

$$
\boxed{
\mathcal K_{\mathbf j}
=\left.\prod_m(1-u^m)^{j_m}\partial_{\mathbf w}^{\mathbf j}\log\mathcal H_\xi(\mathbf w)\right|_{w_m=u^m}.
}
\tag{13}
$$

Thus the explicit factors $1-q^m$ cancel before any estimate is attempted. For one repeated mode, normalization of the oscillator trace subtracts $(r-1)!$:

$$
\mathcal K_{r\mathbf e_m}
=(1-u^m)^r\left.\partial_{w_m}^r\log\operatorname{Tr}(\Psi_{\mathbf w}\mathsf Q_\xi)\right|_{w_m=u^m}-(r-1)!.
$$

The marker map itself is nonlinear:

$$
w_m(\mathbf t)=\frac{u^m-t_m}{1-t_m},\qquad
D(\mathbf t)=\frac{\mathcal H_\xi(\mathbf w(\mathbf t))}{\mathcal H_\xi((u^m)_m)}.
\tag{14}
$$

For example, $\partial_{t_m}^2\log D|_0=\mathcal K_{2\mathbf e_m}-2\mathcal K_{\mathbf e_m}$. Such extra terms arise from repeated marker derivatives, not from the independent $c$-derivatives in (13).

The periodic Schur determinant theorem does not turn (10) directly into a source-free fermion determinant. Its determinantal process uses charge mixing; see [Betea–Bouttier, §§2–4](https://arxiv.org/html/1807.09022v2). Grand rank summation here produces the width weight $\xi^{\lambda_1}$. Summing a rank cutoff and mixing the fermionic charge are different operations.

## Rank variance obstruction

For $0<\xi,q,u<1$, the original grand Haar measure is positive. Its rank generating function is

$$
\mathbb E t^N
=\frac{G(\xi t;q,u)}{G(\xi;q,u)}
=\prod_{a\in\mathcal A}\frac{1-\xi a}{1-\xi at},\qquad
\mathcal A=\{1,q,q^2,\ldots,u,u^2,\ldots\}.
\tag{15}
$$

The multiset convention retains coincident letters. Therefore $N$ is distributed as a sum of independent geometric variables with parameters $\xi a$, and

$$
\operatorname{Var}N-\mathbb EN
=\sum_{a\in\mathcal A}\frac{(\xi a)^2}{(1-\xi a)^2}>0.
\tag{16}
$$

For a Hermitian determinantal point process with trace-class correlation kernel $0\le K\le1$, the total number of points is a sum of independent Bernoulli variables; see [Hough–Krishnapur–Peres–Virág](https://arxiv.org/abs/math/0503110). Hence its variance is $\operatorname{Tr}K(1-K)\le\operatorname{Tr}K$. Equation (16) proves that the grand eigenangle process is not an ordinary positive Hermitian determinantal process whose point count equals $N$.

This obstruction concerns the original point count. It does not exclude an auxiliary fermion model with a boundary observable, a mixture, a signed representation, or a determinant identity for an individual scalar trace.

The vacuum makes the distinction concrete. Let $\alpha,\beta$ be independent partitions with probabilities $(q;q)_\infty q^{|\alpha|}$ and $(u;u)_\infty u^{|\beta|}$. Then

$$
F(\xi;\mathbf c(q,u))=\mathbb E\xi^{\ell(\alpha)+\ell(\beta)},\qquad
F_N(\mathbf c(q,u))=\mathbb P\{\ell(\alpha)+\ell(\beta)\le N\}.
\tag{17}
$$

Thermal partitions have a fermionic interpretation, but (17) weights a sum of boundary observables. The formula alone does not identify the transverse insertions $X_m$ with fermion occupation observables.

## Positive real slice bound

There is an analytic diagonal bound that requires neither determinant representation. Fix

$$
0\le q,u<1,\qquad |\xi|\le\rho<1,\qquad 0<s<1,\qquad |t_m|\le s^m.
$$

For each mode, $0<M_m\le1$ and

$$
\operatorname{Re}\frac1{1-t_m}\ge\frac1{1+s^m},\qquad
\operatorname{Re}c_m(\mathbf t)\le d_m:=1-\frac{M_m}{1+s^m},\qquad 0\le d_m<1.
\tag{18}
$$

Haar character orthogonality gives stable moment domination for nonnegative activities:

$$
Z_N(\mathbf d)
=\sum_\lambda\frac{d_\lambda}{z_\lambda}
\sum_{\substack{\mu\vdash|\lambda|\\\ell(\mu)\le N}}\chi^\mu(\lambda)^2
\le\sum_\lambda d_\lambda
=\prod_m(1-d_m)^{-1}.
\tag{19}
$$

Since $X_m\ge0$, equations (18)–(19) imply, uniformly in $N$,

$$
|Z_N(\mathbf c(\mathbf t))|
\le Z_N(\mathbf d)
\le\prod_m\frac{1+s^m}{M_m}.
$$

The product converges for every strict real $q,u,s$. The grand sum is now absolutely and locally uniformly convergent. Multiplying by $\prod_m|1-c_m(\mathbf t)|=\prod_mM_m/|1-t_m|$ cancels every $M_m$ in this bound and gives

$$
\boxed{
|F(\xi;\mathbf c(\mathbf t))|
\le\frac{1+\rho}{1-\rho}\prod_{m\ge1}\frac{1+s^m}{1-s^m}.
}
\tag{20}
$$

This upper bound is independent of $q,u$. The background has no zeros on $|\xi|\le\rho$, and its explicit product yields

$$
\frac1{|F(\xi;\mathbf c(q,u))|}
\le\prod_{m\ge1}\frac{(1+\rho q^m)(1+\rho u^m)}{M_m}.
$$

Consequently, define the finite prefactor

$$
B(\rho,q,u,s)
=\frac{1+\rho}{1-\rho}
\prod_{m\ge1}\frac{1+s^m}{1-s^m}
\prod_{m\ge1}\frac{(1+\rho q^m)(1+\rho u^m)}{(1-q^m)(1-u^m)}.
\tag{21}
$$

Multivariable Cauchy extraction, using only the finitely many modes of $\nu$, proves

$$
\boxed{
|r_\nu(\xi;q,u)|\le B(\rho,q,u,s)s^{-|\nu|}
\quad (0\le q,u<1,\ |\xi|\le\rho).
}
\tag{22}
$$

Thus any fixed $s<1$ gives a parameter-independent exponential base on the positive real slice. A slightly larger strict $\xi$ circle also converts (22) into a Wiener bound in $\xi$ alone. The proof does not control the joint absolute coefficient norm in $q,u$: for complex $q,u$, the real-positive comparison in (18) is unavailable. It also gives an upper bound on $D$, not a zero-free marker polydisk for $D$; therefore it does not imply a corresponding fixed-radius bound on $\log D$ or equation (13) of [ward-connected-diagonal.md](ward-connected-diagonal.md).

## Remaining estimate

The width trace (13) specifies a source-preserving target after all Gaussian scalar factors cancel. The averaged determinant (6) supplies an exact conditional free-fermion representation, while (16) excludes replacing the original positive grand eigenangle process by a single Hermitian determinantal process. The positive-real result (22) confines the remaining diagonal difficulty to controlling complex parameter coefficients. A proof of the desired joint Wiener bound must retain that cancellation across complex $q,u$, or directly bound the connected normalized width trace with one parameter-dependent prefactor.
