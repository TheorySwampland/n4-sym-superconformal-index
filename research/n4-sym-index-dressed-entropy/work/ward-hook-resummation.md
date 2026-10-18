# Complete hook trace and endpoint resummation

This note records an exact all-parameter hook trace representation and complete endpoint resummations at \(q=u=0\) and \(q=0,u=1\). At the origin, it proves the exact grand-fugacity degree and leading coefficient for every hook, including the full column. The column generating function has a single Lambert-series representation. These are analytic derivations, not numerical observations; they await independent review. They do not settle the strict-radius character hypothesis in [ward-physical-character.md](ward-physical-character.md), equation (17).

## Convention

For \(d\geq1\) and \(0\leq b\leq d-1\), write

\[
X_{d,b}(\xi;q,u)
=X_{(d-b,1^b)}(\xi;q,u),
\qquad
\dim(d-b,1^b)=\binom{d-1}{b}.
\]

Let \(L\) be symmetric-function degree and let
\(\mathsf K_\mu p_\nu=\chi^\mu(\nu)p_\nu\).
The hook character identity is

\[
\sum_{b=0}^{d-1}t^b\chi^{(d-b,1^b)}(\nu)
=\frac{1}{1+t}\prod_{m\geq1}
\bigl(1-(-t)^m\bigr)^{N_m(\nu)}.
\tag{1}
\]

At the origin, conjugation by the Hall-unitary involution \(Jp_m=-p_m\) leaves every character trace unchanged and turns the Ward operator into

\[
\mathcal R_\xi=(1-\xi)(1-\xi B_0)^{-1},
\qquad B_0s_\lambda=s_{(0,\lambda)}.
\tag{2}
\]

The vacuum is fixed by both \(B_0\) and \(\mathcal R_\xi\).

## All-parameter normal ordering

Let

$$
A_m=h^m\bigl(1-(-t)^m\bigr),\qquad
\Psi_Ap_m=A_mp_m,\qquad
Z_A=\prod_{m\geq1}(1-A_m)^{-1},
$$

and set

$$
\mathcal H(h,t;\xi,q,u)
=\sum_{d\geq1}\sum_{b=0}^{d-1}
h^dt^bX_{d,b}(\xi;q,u).
$$

Equation (1), including its vacuum adjustment, gives the exact identity

$$
1+(1+t)\mathcal H=\operatorname{Tr}_{\Lambda}(\Psi_A\mathsf R_\xi).
\tag{A1}
$$

The alphabet is the virtual rank \(1|1\) alphabet \(h-(-ht)\). Its only nonzero Schur values in positive degree are

$$
s_{(d-b,1^b)}[h-(-ht)]=(1+t)h^dt^b.
$$

Apply the arbitrary-activity Gaussian identity of [ward-gaussian.md](ward-gaussian.md) with \(b_m=-A_m\). Write

$$
M_m=(1-q^m)(1-u^m),\qquad
G=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}.
$$

Then

$$
\boxed{
1+(1+t)\mathcal H
=\frac{Z_A}{G}\sum_{N\geq0}\xi^N
\mathbb E_{U(N)}\exp\left[
\sum_{m\geq1}\frac1m
\left(1-\frac{M_m}{1-A_m}\right)
|\operatorname{Tr}U^m|^2
\right].
}
\tag{A2}
$$

Here Haar expectation is normalized to one and the equality is coefficientwise in \(h\) and \(\xi\). For each fixed \(h\)-degree the recombined expression has the established holomorphy of the finite Ward trace for strict parameter radii. Equation (A2) does not assert absolute convergence of the displayed grand-rank sum throughout the scalar domain below.

For the normal ordering, the extra covariance is \(-M_mA_m/(1-A_m)\). Adding it to the unperturbed Haar letter \(q^m+u^m-(qu)^m=1-M_m\) yields exactly the parenthesized letter in (A2). Thus the complete hook sum introduces no primitive-mode conversion cost or separate absolute Pieri sum. It does retain an interacting unitary integral.

The scalar factor has the natural coefficient-norm domain

$$
H(1+T)<1,\qquad |h|=H,\quad |t|=T,
$$

because \(\|A_m\|\leq H^m(1+T^m)\leq[H(1+T)]^m\). In particular,

$$
\|Z_A\|_{H,T}\leq\mathcal Z(H(1+T)).
\tag{A3}
$$

This is the scalar hook summation mechanism. Estimating the remaining interaction uniformly in the closing \(q,u\) radii is still the missing step.

## Frobenius-coordinate action

Write a nonempty partition in Frobenius coordinates as
\(\lambda=(a_1,\ldots,a_r\mid c_1,\ldots,c_r)\), with \(r\) its Durfee size. For every integer \(k\geq0\),

\[
B_0^k s_\lambda=
\begin{cases}
(-1)^{rk}s_{\lambda^{[k]}},&a_r\geq k,\\
0,&a_r<k,
\end{cases}
\qquad
\lambda^{[k]}=(a_i-k\mid c_i+k)_{i=1}^r.
\tag{3}
\]

Indeed, one application of Jacobi–Trudi straightening moves the leading zero past the first \(r\) rows. If the last arm is zero, straightening gives a repeated shifted row and the result vanishes. Otherwise the new partition is

\[
(\lambda_1-1,\ldots,\lambda_r-1,r,
\lambda_{r+1},\ldots),
\]

with sign \((-1)^r\). Its arms decrease by one and its legs increase by one. Iteration proves (3). Equivalently, the nonzero \(k\)-step image is

\[
\lambda^{[k]}=
(\lambda_1-k,\ldots,\lambda_r-k,
\underbrace{r,\ldots,r}_{k\text{ copies}},
\lambda_{r+1},\ldots).
\]

The top \(r\) rows lose exactly \(k\) cells each and all later rows weakly gain. Hence

\[
|\lambda|-|\lambda\cap\lambda^{[k]}|=rk.
\tag{4}
\]

## Hook multiplicity at the maximal power

The hook Jacobi–Trudi identity is

\[
s_{(d-b,1^b)}
=\sum_{j=0}^{b}(-1)^j h_{d-b+j}e_{b-j}.
\tag{5}
\]

For \(0\leq v\leq d\), the multiplicity of the induced character with Frobenius characteristic \(h_{d-v}e_v\) in \(S^\lambda\otimes S^\beta\) is

\[
M_v(\lambda,\beta)
=\sum_{\substack{\eta\vdash d-v\\\nu\vdash v}}
c^\lambda_{\eta,\nu}
c^\beta_{\eta,\nu'}.
\tag{6}
\]

This follows from restriction to \(S_{d-v}\times S_v\), Frobenius reciprocity, and the fact that tensoring an \(S_v\) irreducible with the sign representation conjugates its partition. Any nonzero summand requires \(\eta\subseteq\lambda\cap\beta\). Equations (5)–(6) imply the hook selection rule

\[
g_{(d-b,1^b),\lambda,\beta}>0
\quad\Longrightarrow\quad
d-|\lambda\cap\beta|\leq b.
\tag{7}
\]

Take \(b\geq1\) and \(\beta=\lambda^{[b]}\). By (4) and (7), a nonzero contracted trace requires \(rb\leq b\), hence \(r=1\). Therefore

\[
\lambda=(a+1,1^c),\qquad
a+c+1=d,\qquad a\geq b,
\qquad
\beta=(a-b+1,1^{c+b}).
\]

The common diagram is
\(\eta_0=(a-b+1,1^c)\), of size \(d-b\). For \(v<b\), every term in (6) vanishes because its required common diagram has size \(d-v>d-b\). For \(v=b\), the only common diagram of the required size is \(\eta_0\). The skew diagram \(\lambda/\eta_0\) is a horizontal row of \(b\) boxes, whereas \(\beta/\eta_0\) is a vertical column of \(b\) boxes. Consequently

\[
c^\lambda_{\eta_0,\nu}=\mathbf1_{\nu=(b)},
\qquad
c^\beta_{\eta_0,\nu'}=\mathbf1_{\nu=(b)},
\]

so \(M_b=1\). The lower terms in (5) vanish, proving

\[
g_{(d-b,1^b),\lambda,\lambda^{[b]}}=1.
\tag{8}
\]

There are exactly \(d-b\) admissible hooks: \(c\) ranges from (0) to \(d-b-1\). Each contributes the sign \((-1)^b\) from (3). Thus

\[
\operatorname{Tr}_{\Lambda_d}
\bigl(\mathsf K_{(d-b,1^b)}B_0^b\bigr)
=(-1)^b(d-b).
\tag{9}
\]

For \(k>b\), equations (4) and (7) make the trace zero. Applying (2) gives the exact result

\[
\boxed{
\deg_\xi X_{d,b}(\xi;0,0)=b+1,
\qquad
[\xi^{b+1}]X_{d,b}(\xi;0,0)
=(-1)^{b+1}(d-b)
}\qquad(1\leq b\leq d-1).
\tag{10}
\]

The boundary \(b=d-1\) is included: only the source row \((d)\) survives, its image is the column \((1^d)\), the common diagram is \((1)\), and the multiplicity is one. For \(b=0\), the separate scalar formula is \(X_{d,0}(\xi;0,0)=(1-\xi)p(d)\).

## Complete column generating function

Let \(X_{\varnothing}=1\) and define

\[
\mathcal C(h;\xi)
=1+\sum_{d\geq1}h^dX_{(1^d)}(\xi;0,0).
\]

Kronecker multiplication by the sign representation is the Schur involution \(\omega s_\lambda=s_{\lambda'}\). Thus \(\operatorname{Tr}(h^L\omega B_0^k)\) only retains partitions satisfying \(\lambda^{[k]}=\lambda'\). In Frobenius coordinates, this is exactly \(a_i=c_i+k\). Choosing a finite subset of distinct nonnegative legs \(c_i\), with sign \((-1)^{rk}\), gives

\[
\operatorname{Tr}(h^L\omega B_0^k)
=\prod_{j\geq0}\bigl(1+(-1)^k h^{2j+k+1}\bigr).
\]

Therefore

\[
\boxed{
\mathcal C(h;\xi)
=(1-\xi)\sum_{k\geq0}\xi^k
\prod_{j\geq0}\bigl(1+(-1)^k h^{2j+k+1}\bigr).
}
\tag{11}
\]

Grouping by the Durfee size \(r\) gives a single Lambert series:

\[
\boxed{
\mathcal C(h;\xi)
=1+(1-\xi)\sum_{r\geq1}
\frac{h^{r^2}}
{(h^2;h^2)_r\bigl(1-\xi(-h)^r\bigr)}.
}
\tag{12}
\]

For this reduction, distinct legs contribute \(h^{r(r-1)}/(h^2;h^2)_r\), while the \(r\) diagonal cells and the arm shift contribute \(h^{r(k+1)}\). The remaining \(k\)-sum is geometric. Both formulas are formal in \(h\); they also converge absolutely for \(|h|,|\xi|<1\).

## Complete hook generating function

Define

\[
A_m=h^m\bigl(1-(-t)^m\bigr),
\qquad Z_A=\prod_{m\geq1}(1-A_m)^{-1},
\qquad T_0=Z_A.
\]

For \(k\geq1\), put

\[
T_k=\frac{Z_A}{k!}\operatorname{CT}_{z_1,\ldots,z_k}
\left[
\prod_{i\ne j}(1-z_i/z_j)
\exp\left(
-\sum_{m\geq1}\frac{A_m}{m(1-A_m)}
p_m(z)p_m(z^{-1})
\right)
\right].
\tag{13}
\]

Every expression is well defined coefficientwise in \(h\). The exact full hook generator is

\[
\boxed{
\sum_{d\geq1}\sum_{b=0}^{d-1}
h^dt^bX_{d,b}(\xi;0,0)
=\frac{1-\xi}{1+t}
\left[Z_A-1+\sum_{k\geq1}\xi^k(T_k-1)\right].
}
\tag{14}
\]

To derive it, realize \(B_0\) as the constant term of the ordinary Bernstein vertex. Normal ordering \(k\) vertices produces \(\prod_{i<j}(1-z_j/z_i)\). Symmetrizing this factor gives \(k!^{-1}\prod_{i\ne j}(1-z_i/z_j)\). The one-oscillator trace

\[
\operatorname{Tr}\bigl(A^N e^{\alpha a^\dagger}e^{\beta a}\bigr)
=(1-A)^{-1}\exp\!\left(\frac{A\alpha\beta}{1-A}\right)
\]

then yields (13), because the normal vertex has \(\alpha\beta=-p_m(z)p_m(z^{-1})/m\). Equation (1), followed by (2), gives (14); subtracting one removes the vacuum.

This is a finite representation at each hook tail: by (4) and (7),

\[
T_k-1=O(t^k),
\qquad
[t^k](T_k-1)
=(-1)^k\frac{h^{k+1}}{(1-h)^2}\quad(k\geq1).
\tag{15}
\]

Thus extracting \(t^b\) from (14) only requires \(k\leq b\). The \(k\geq2\) constant term retains a genuine interaction; no determinant reduction of that interaction is asserted.

## Hall endpoint at one

At \(q=0,u=1\), the power-sum diagonal is

\[
d_\nu(\xi;0,1)=(1-\xi)^{\ell(\nu)}.
\tag{16}
\]

For example, this follows by passing to the ordinary Hall–Littlewood realization, where \(P_\lambda(X;1)=m_\lambda(X)\) and the eigenvalue is \((1-\xi)^{\ell(\lambda)}\). The power-to-monomial transition is triangular in partition length, so its diagonal has the displayed value. Generic equality of power-sum diagonals extends to this endpoint by polynomial continuity even though a plethystic conjugation of the full modified operator can become singular.

Using (1) and summing independent part multiplicities yields the Euler product

\[
\boxed{
\sum_{d\geq1}\sum_{b=0}^{d-1}
h^dt^bX_{d,b}(\xi;0,1)
=\frac{1}{1+t}
\left[
\prod_{m\geq1}
\frac{1}{1-(1-\xi)h^m(1-(-t)^m)}-1
\right].
}
\tag{17}
\]

This endpoint cannot itself obey the proposed degree-uniform \(p(d)\) bound: for \(\rho>0\),

\[
X_{d,0}(-\rho;0,1)
=\sum_{\nu\vdash d}(1+\rho)^{\ell(\nu)}
\geq(1+\rho)^d.
\]

The divergence is already scalar. In fact the elementary character bound gives

\[
\|X_{d,b}(\xi;0,1)\|_\rho
\leq\binom{d-1}{b}
X_{d,0}(-\rho;0,1).
\tag{18}
\]

Thus the endpoint has no additional tail penalty after normalization by its own scalar majorant. Since the strict-radius hypothesis explicitly permits a prefactor diverging as \(U\uparrow1\), the scalar endpoint divergence does not refute it.

## Consequence for the proposed estimate

At the origin, the signed partial-permutation property of \(B_0\) gives the already established full bound

\[
\|X_{d,b}(\xi;0,0)\|_\rho
\leq\frac{1+\rho}{1-\rho}
p(d)\binom{d-1}{b}.
\tag{19}
\]

Hence the proposed character estimate holds there with \(B=1\), for every hook and indeed every irreducible shape. Equations (10)–(18) provide exact endpoint structure and expose no counterexample to the strict-radius hypothesis. They do not provide a bound for all strict Hall radii, or for two independent nonzero Macdonald parameters.


## Direct Gaussian limitation

The virtual rank \(1|1\) specialization does not by itself make the twist a free-fermion Gaussian. Put \(\Psi_t p_m=(1-(-t)^m)p_m\), without the homogeneous factor \(h^L\). In degree two,

$$
\Psi_t s_{(2)}=(1+t)s_{(2)}+t(1+t)s_{(1,1)},
\qquad
\Psi_t s_{(1,1)}=t(1+t)s_{(2)}+(1+t)s_{(1,1)}.
\tag{20}
$$

The Schur basis is the wedge occupation basis in the ordinary charged free-fermion realization. A charge-preserving quadratic Gaussian which commutes with energy has a one-particle symbol commuting with the one-particle energy operator. The mode energies are distinct, so that symbol is diagonal, and its exterior action is diagonal in the Schur basis. Equation (20) therefore excludes this direct realization of the generic hook twist. This statement does not exclude a larger auxiliary space, a sum of Gaussian operators, or an interacting determinant identity. It only rules out treating the twist itself as a single energy-preserving quadratic Gaussian.

A related operator-level obstruction explains why real-axis Hall contraction would not automatically provide a uniform complex-parameter operator bound. In the Bernstein realization,

$$
D_u=\sum_{r\geq0}u^rB_rh_r^\perp,
\qquad
\left.\frac{dD_u}{du}\right|_{u=0}=B_1h_1^\perp.
\tag{21}
$$

For odd \(L\geq3\), take the staircase \(\lambda=(L,L-1,\ldots,1)\), of degree \(d=L(L+1)/2\). The vector \(h_1^\perp s_\lambda\) is the sum of its \(L\) distinct corner removals. Bernstein straightening gives \(B_1s_\nu=s_{(1,\nu)}\); this vanishes exactly when one shifted row \(\nu_i-i\) equals one. Before removal the staircase shifted rows are even. Exactly one corner removal creates the value one; the other \(L-1\) images are distinct signed Schur vectors. Hence

$$
\|B_1h_1^\perp s_\lambda\|_{\rm Hall}=\sqrt{L-1}.
\tag{22}
$$

Consequently \(D_u\) cannot be a locally uniformly bounded holomorphic family on the full Hall completion around \(u=0\). More explicitly, finite-degree Cauchy extraction gives, for every fixed \(U>0\),

$$
\sup_{|u|=U}\|D_u|_{\Lambda_d}\|_{\rm Hall}
\geq U\sqrt{L-1},\qquad d=L(L+1)/2.
\tag{23}
$$

This only obstructs a degree-independent full-operator bound. It does not obstruct subexponential operator norms, and it does not refute the contracted character estimate, which can preserve cancellations absent from a full-operator norm.
