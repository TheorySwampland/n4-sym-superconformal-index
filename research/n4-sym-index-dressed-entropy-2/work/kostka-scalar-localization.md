# Scalar-localized Green coefficient bound

Date: 2026-10-28. Status: new analytic upper bound and quantified obstruction, awaiting independent review. The original signed coefficient entropy remains unresolved. No numerical study was used.

The [unit entry](../ENTRY.md), [authoritative input](../input/81-n4-sym-index-dressed-entropy.md), and [report](../output/report.md) were read in full. This note applies the Markdown style skill. It complements the [complete shape bound](fifth-root-shape-bound.md) by retaining the actual scalar-degree cutoff before estimating the Green polynomials.

For a partition of length $L$, the complete absolute Green-square coefficient prefix through scalar degree $A$ is at most

\[
\boxed{
\sum_{\nu\vdash D}\frac1{z_\nu}
\sum_{j=0}^{A}\left|[x^j]X_\nu^\lambda(x)^2\right|
\le\binom{A+L(L-1)}{L(L-1)}.
}
\tag{1}
\]

The bound is independent of $D=|\lambda|$ and of the full polynomial degree $n(\lambda)$, which can be cubic in gauge rank. It does not need a Weyl-group factorial. Its fixed-radius form gives an explicit complete physical shape estimate below.

Low scalar degree nevertheless retains positive quadratic entropy. Two constructions show this inside the benchmark-relevant region $D\le6N^2$, $L\le N$, $A\le5N^2$. In particular, for the rectangular family $\lambda_N=(5(N-1))^N$, the positive low-degree Kostka Gram has rate at least $\log(144/11)-3/2$. Thus scalar localization supplies a finite positive rate function, rather than a uniform subquadratic cost. These are bounds for auxiliary positive quantities; the physical signed trace still requires its cycle weights and cancellations.

## Convention

Use the Green-polynomial convention of the complete shape bound:

\[
Q'_\lambda(X;x)
=\sum_{\mu\vdash D}K_{\mu\lambda}(x)s_\mu(X)
=\sum_{\nu\vdash D}X_\nu^\lambda(x)\frac{p_\nu(X)}{z_\nu},
\]
\[
K_{\mu\lambda}(x)=\sum_{r\ge0}k_{\mu r}x^r,
\qquad
X_\nu^\lambda(x)=\sum_{r\ge0}A_r(\nu)x^r,
\qquad
A_r(\nu)=\sum_\mu k_{\mu r}\chi^\mu(\nu).
\tag{2}
\]

The coefficients $k_{\mu r}$ are nonnegative. Define

\[
T_\lambda(A)=\sum_\mu\sum_{r+s\le A}k_{\mu r}k_{\mu s},
\qquad
C_\lambda(A)=\sum_\nu\frac1{z_\nu}
\sum_{j=0}^A|[x^j]X_\nu^\lambda(x)^2|.
\tag{3}
\]

Character orthogonality implies the exact identity

\[
\sum_\nu\frac{X_\nu^\lambda(x)^2}{z_\nu}
=\sum_\mu K_{\mu\lambda}(x)^2,
\qquad T_\lambda(A)\le C_\lambda(A).
\tag{4}
\]

The direction of the inequality matters. The absolute Green prefix is not automatically bounded above by the truncated Kostka Gram. If $\mathbf k_r=(k_{\mu r})_\mu$, the direct upper estimate is

\[
C_\lambda(A)
\le\sum_{r+s\le A}\|\mathbf k_r\|_2\|\mathbf k_s\|_2,
\tag{5}
\]

whereas $T_\lambda(A)$ contains $\langle\mathbf k_r,\mathbf k_s\rangle$. This distinction persists when $r>A/2$ and $s<A/2$: the square $\|\mathbf k_r\|_2^2$ lies outside the Gram prefix. The proof below controls (5) directly.

## Raising estimate

For $L\ge2$, put $R=L(L-1)/2$. The type-$A$ raising identity is

\[
Q'_\lambda(X;x)
=\left(\prod_{1\le i<j\le L}(1-xR_{ij})^{-1}\right)s_\lambda(X),
\qquad
R_{ij}(\alpha)=\alpha+e_i-e_j.
\tag{6}
\]

Here generalized Schur functions are defined by Jacobi–Trudi with $h_j=0$ for $j<0$. The product acts on the label before Schur straightening; it is not an iteration of already-straightened linear operators. This precise symmetric-function identity and convention are given in [Désarménien–Leclerc–Thibon, Sections 2–3, equation (11)](https://www.mat.univie.ac.at/~slc/opapers/s32leclerc.pdf#page=5). The corresponding root-system raising and Kostant formulas are proved in [Nelsen–Ram, Theorem 3.4](https://arxiv.org/pdf/math/0401298#page=22), with the same statement available in [Ram's author-hosted text](https://math.soimeme.org/~arunram/Preprints/KFPMSFFormulaeForKFP.html).

The coefficient of $x^r$ on the right is a sum over nonnegative root multiplicities $(m_{ij})$ with $\sum_{i<j}m_{ij}=r$. There are

\[
c_R(r)=\binom{r+R-1}{R-1}
\]

such choices. Every resulting generalized Schur function straightens to zero or to one signed Schur function. Consequently, before using any dominance or shape information,

\[
\boxed{
\sum_\mu k_{\mu r}\le c_R(r),
\qquad
\|\mathbf k_r\|_2\le c_R(r).
}
\tag{7}
\]

The same conclusion follows by taking the Schur coefficient norm, even without using positivity until the final identification. One root-multiplicity choice contributes at most one unit to that norm. Thus no additional factor $L!$ is incurred by straightening.

Apply character orthogonality and Cauchy–Schwarz in the cycle variable:

\[
\sum_\nu\frac{|A_r(\nu)A_s(\nu)|}{z_\nu}
\le
\left(\sum_\nu\frac{|A_r(\nu)|^2}{z_\nu}\right)^{1/2}
\left(\sum_\nu\frac{|A_s(\nu)|^2}{z_\nu}\right)^{1/2}
=\|\mathbf k_r\|_2\|\mathbf k_s\|_2.
\tag{8}
\]

Equations (5), (7), and the generating function $\sum_r c_R(r)x^r=(1-x)^{-R}$ now give

\[
C_\lambda(A)
\le\sum_{r+s\le A}c_R(r)c_R(s)
=\binom{A+2R}{2R},
\tag{9}
\]

which is (1). For $L=0$ or $1$, take $c_0(0)=1$, $c_0(r)=0$ for $r>0$; both sides of (9) equal one.

The argument also proves the fixed-radius estimate, for every $0<\rho<1$,

\[
\boxed{
C_\lambda(\rho):=
\sum_\nu\frac1{z_\nu}\sum_{j\ge0}
|[x^j]X_\nu^\lambda(x)^2|\rho^j
\le(1-\rho)^{-L(L-1)}.
}
\tag{10}
\]

The previous complete-cycle estimate supplies the independent bound

\[
C_\lambda(\rho)
\le (1+LD)\binom{D+L^2-1}{L^2-1}
\tag{11}
\]

when $L\ge1$, by using the $L\times L$ contingency-table bound. The minimum of (10) and (11) can therefore be used in every application below.

## Quadratic rate

Define

\[
\Phi(a,b)=(a+b)\log(a+b)-a\log a-b\log b,
\]

with $0\log0=0$. If $A_N/N^2\to a\ge0$ and $L_N/N\to\theta\in[0,1]$, (9) gives

\[
\limsup_N\frac1{N^2}\log C_{\lambda_N}(A_N)
\le\Phi(a,\theta^2).
\tag{12}
\]

If also $D_N/N^2\to d$, the full contingency estimate gives

\[
\boxed{
\limsup_N\frac1{N^2}\log C_{\lambda_N}(A_N)
\le\min\{\Phi(a,\theta^2),\Phi(d,\theta^2)\}.
}
\tag{13}
\]

The factors polynomial in $L,D$ disappear at this scale. For full macroscopic length, $\theta=1$, write $h(a)=\Phi(a,1)$. Thus the new cutoff replaces the old area cost $h(d)$ by at most $h(a)$ when $a<d$. It remains finite when $n(\lambda_N)=\Theta(N^3)$.

## Exact physical source norm

Keep the complete physical source and the original charge relation,

\[
q=xuv/p,\qquad
g=(1-x)h,\qquad
h=\frac{u+v-uv-q}{(1-p)(1-q)}-\frac p{1-p}.
\tag{14}
\]

For its original-charge series use

\[
\|F\|_{\rho,t}
=\sum_{a,b,c,d}|[x^au^bv^cp^d]F|\rho^a t^{b+c+d},
\qquad0<\rho,t<1.
\tag{15}
\]

The exact norm is

\[
\boxed{
\mathcal G(\rho,t):=\|g\|_{\rho,t}
=\frac{(3+4\rho+\rho^2)t+(1-2\rho-\rho^2)t^2}
{(1-t)(1-\rho t)}.
}
\tag{16}
\]

Here is a direct coefficient derivation, including the scalar cancellations before the norm.

* The sectors $b-c=1$ and $b-c=-1$ together contribute $2(1+\rho)t/((1-t)(1-\rho t))$.
* For $b=c=B\ge1$ and $d=-B$, the scalar factor in $h$ is $-x^B$. Its contribution after multiplying by $1-x$ is $(1+\rho)\rho t/(1-\rho t)$.
* For $b=c=B\ge1$ and $d\ge-B+1$, that factor is $-x^{B-1}-x^B$. Multiplication gives $-x^{B-1}+x^{B+1}$, so these coefficients contribute $(1+\rho^2)t^2/((1-t)(1-\rho t))$.
* The $b=c=0$ sector contributes $(1+\rho)t/(1-t)$.

These disjoint original-charge sectors sum to (16). In particular,

\[
\mathcal G(1,t)=\frac{8t-2t^2}{(1-t)^2},
\qquad
\mathcal G(0,t)=\frac{3t+t^2}{1-t},
\qquad
\mathcal G(\rho,t)\ge3t.
\tag{17}
\]

All coefficients in the norm series are nonnegative integers. Selecting the diagonal terms in an $m$-fold product therefore proves

\[
\|g_m\|_{\rho,t}
=\mathcal G(\rho^m,t^m)
\le\mathcal G(\rho,t)^m.
\tag{18}
\]

The complete singlet exponential obeys

\[
\|e^{-G}\|_{\rho,t}\le e^{\mathcal C(\rho,t)},
\qquad
\mathcal C(\rho,t)=\sum_{m\ge1}\frac{\mathcal G(\rho^m,t^m)}m<\infty.
\tag{19}
\]

No source mode or derivative sector is removed in these formulas.

## Complete shape estimate

The exact SU shape term from the previous bound is

\[
\mathcal J_{N,\lambda}
=\frac{1-x}{b_\lambda(x)(x;x)_{N-L}}e^{-G}
\sum_{\nu\vdash D}\frac{X_\nu^\lambda(x)^2}{z_\nu}g_\nu.
\tag{20}
\]

Its scalar denominator has exactly $N$ factors, counted with multiplicity. Hence (10), (18), and (19) give

\[
\boxed{
\|\mathcal J_{N,\lambda}\|_{\rho,t}
\le(1+\rho)(1-\rho)^{-N}e^{\mathcal C(\rho,t)}
(1-\rho)^{-L(L-1)}\mathcal G(\rho,t)^D.
}
\tag{21}
\]

The factor $(1-\rho)^{-L(L-1)}$ may be replaced by the minimum with the right side of (11). The scalar denominator and SU factor have only subquadratic logarithms at every fixed $\rho,t$.

For a sequence of shapes with $D/N^2\to d$, $L/N\to\theta$, and an original coefficient window at $\alpha$, let $H=\alpha_2+\alpha_3+\alpha_4$. The resulting upper estimator is

\[
E_{d,\theta}(\alpha;\rho,t)
=-\alpha_1\log\rho-H\log t
-\theta^2\log(1-\rho)+d\log\mathcal G(\rho,t).
\tag{22}
\]

It bounds the local added-one coefficient rate by $\max\{0,E_{d,\theta}\}$. It also bounds any selected sum with the same limiting shape parameters: there are only $\exp[O(N)]$ partitions of $D=O(N^2)$. For bounded shape intervals, take the corresponding supremum in $d,\theta$.

Using (11) replaces the third term in (22) by

\[
\min\{-\theta^2\log(1-\rho),\Phi(d,\theta^2)\}.
\tag{23}
\]

For the complete four-charge Gaussian norm at fixed localization strength $\kappa$, the same estimate gains only

\[
\frac{(\log\rho)^2+3(\log t)^2}{4\kappa},
\tag{24}
\]

by completing the square in all four Cauchy weights. Thus the fixed-radius estimate controls the whole charge tail as well as a bounded window.

## Positive obstruction

The [harmonic construction](kostka-harmonic-obstruction.md) proves, for every integer $t_0\ge1$,

\[
\lambda_N=(t_0(N-1))^N,\qquad
D_N=A_N=t_0N(N-1),
\]
\[
\boxed{
\liminf_N\frac1{N^2}\log T_{\lambda_N}(A_N)
\ge\log\frac{4(t_0+1)^2}{2t_0+1}-\frac32>0.
}
\tag{25}
\]

Its proof uses harmonic separation for the adjoint polynomial ring, one explicit $V_{t_0\delta_N}\otimes V_{t_0\delta_N}^*$ component, and a Chebyshev–Vandermonde bound on the dimensions of its bounded highest weights. All losses from counting weights and invariant monomials are subquadratic. It also produces actual individual low-degree Kostka coefficients of positive quadratic rate.

For $t_0=5$, equations (4), (12), and (25) give the concrete bracket

\[
\log\frac{144}{11}-\frac32
\le\liminf_N\frac1{N^2}\log T_{\lambda_N}(A_N)
\le\limsup_N\frac1{N^2}\log C_{\lambda_N}(A_N)
\le6\log6-5\log5.
\tag{26}
\]

An independent [fermionic construction](kostka-fermionic-obstruction.md) supplies nonrectangular shapes with $D_N/N^2\to5$, length at most $N$, and

\[
\liminf_N\frac1{N^2}\log T_{\lambda_N}(5N^2)
\ge\frac14\log14.
\tag{27}
\]

One explicit admissible configuration produces the full lower bound. In both constructions the full relevant Kostka degree is cubic, the retained scalar degree is quadratic, and $N^{-2}\log M_{\lambda_N}\to\infty$. They survive the previously excluded low-area and small-multinomial conditions.

These lower bounds concern $T_\lambda$ and the unweighted Green norm $C_\lambda$. Cycle-dependent physical factors $g_\nu$ still carry their signs. The bounds are not lower bounds on (20), on the complete SU index, or on an original four-charge window.

## Estimator boundary

The new quadratic upper bound does not by itself suppress the surviving rectangular benchmark family. At $\alpha_*=(5,3,3,0)$, $d=5$, $\theta=1$, equations (17) and (22) give

\[
E_{5,1}(\alpha_*;\rho,t)
\ge5\log3-5\log\rho-\log(1-\rho)-\log t.
\]

Minimizing the last scalar expression and using $-\log t\ge0$ proves

\[
\boxed{
\inf_{0<\rho,t<1}E_{5,1}(\alpha_*;\rho,t)
\ge5\log3+6\log6-5\log5
>8.19
>\frac{\pi\sqrt{15}}2.
}
\tag{28}
\]

The minimum in the scalar part occurs at $\rho=5/6$. The same lower bound holds after using the improvement (23): the infimum of $-5\log\rho+\min\{-\log(1-\rho),h(5)\}$ is still $h(5)$. Thus this conclusion includes optimization of both physical radii and selection of the better of the raising and full-contingency estimates.

Equation (28) is a limitation of this explicit upper estimator, not a lower bound on any physical coefficient. Sharper positive estimates with the actual cycle weights remain possible. The complete scalar/rank operator resummation pursued in [scalar-green-pressure.md](scalar-green-pressure.md) is a separate route because it assembles the shape kernel before estimating its physical source. The new results identify what it must retain: low scalar support removes the artificial cubic degree cost, but it does not erase the quadratic multiplicity already present in the retained Green/Kostka factors.
