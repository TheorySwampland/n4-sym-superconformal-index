# Signed boundary repair at rank two

The naive rank-two fixed-point insertion becomes exact after adding an explicit signed boundary functional. For an arbitrary symmetric Laurent insertion, this functional depends on its negative Laurent part. Recombining it with the two fixed-point evaluations eliminates all inverse-parameter evaluations and gives a convergent formula using the positive Laurent projection instead. This applies to the complete hook insertion in [the all-parameter hook identity](ward-hook-resummation.md#all-parameter-normal-ordering), throughout its scalar analytic domain. It repairs the rank-two discrepancy in [the Gaussian Ward note](ward-gaussian.md#failure-of-a-naive-fixed-point-insertion); it does not assert a boundary-free formula at higher rank. This new derivation awaits independent review.

## Rank-two functional

Initially take nonzero distinct $q,u$ with $|q|,|u|<1$, and put

$$
\begin{gathered}
p=qu,\qquad M=(1-q)(1-u),\qquad G_1=\frac{1-p}{M},\\
\mathscr F(x)=\frac{(1-x)(1-px)}{(1-qx)(1-ux)},
\qquad K(x)=\mathscr F(x)\mathscr F(x^{-1}).
\end{gathered}
\tag{1}
$$

For $f(x)=f(x^{-1})$, define the original equal-radius functional by

$$
\mathcal I_2[f]=\frac{G_1^2}{2}\operatorname{CT}_{|x|=1}K(x)f(x).
\tag{2}
$$

This is the $U(2)$ Haar integral with unperturbed activity $q^m+u^m-(qu)^m$ and insertion $f(z_1/z_2)$. An arbitrary Laurent-polynomial source $F(z_1,z_2)$ reduces to this case by replacing it with

$$
f(x)=\frac12\operatorname{CT}_y
\bigl(F(xy,y)+F(y,xy)\bigr).
\tag{3}
$$

The scalar fixed-point weights are

$$
\begin{aligned}
w_q&=w_{(2)}
=\frac{(1-qu)(1-q^2u)}{(1-u/q)(1-q^2)M},\\
w_u&=w_{(11)}
=\frac{(1-qu)(1-qu^2)}{(1-q/u)(1-u^2)M},
\qquad G_2=w_q+w_u.
\end{aligned}
\tag{4}
$$

## Exact boundary functional

Suppose first that $f$ is a symmetric Laurent polynomial, or is holomorphic on $\mathbb C^*$. Then

$$
\boxed{
\mathcal I_2[f]
=w_qf(q)+w_uf(u)
 +G_1^2\operatorname*{Res}_{x=0}
\frac{K(x)f(x)}{x-1}\,dx.
}
\tag{5}
$$

The proof uses the elementary identity

$$
\frac{2x}{x-1}+\frac{2x^{-1}}{x^{-1}-1}=2.
\tag{6}
$$

Since $Kf$ is invariant under inversion, multiplying it by $2x/(x-1)$ leaves its constant term unchanged. The apparent pole at $x=1$ is canceled by the double zero of $K$. Thus

$$
\mathcal I_2[f]
=\frac{G_1^2}{2\pi i}
\int_{|x|=1}\frac{K(x)f(x)}{x-1}\,dx.
\tag{7}
$$

The only poles away from the insertion's origin singularity inside the contour are $q,u$, and direct residues give

$$
G_1^2\operatorname*{Res}_{x=q}\frac{K(x)}{x-1}\,dx=w_q,
\qquad
G_1^2\operatorname*{Res}_{x=u}\frac{K(x)}{x-1}\,dx=w_u.
\tag{8}
$$

This proves (5), including the boundary sign and normalization.

Write $f(x)=\sum_{n\in\mathbb Z}f_nx^n$, with $f_{-n}=f_n$, and expand at the origin

$$
H(x)=\frac{K(x)}{1-x}
=\frac{(1-qux)(1-x)(1-x/(qu))}
{(1-qx)(1-ux)(1-x/q)(1-x/u)}.
\tag{9}
$$

Then $H(0)=1$, and the boundary term in (5) is explicitly

$$
\boxed{
\mathcal B_2[f]
=-G_1^2\sum_{n\geq1}f_{-n}[x^{n-1}]H(x).
}
\tag{10}
$$

The sum is finite for a Laurent polynomial and converges absolutely for a source holomorphic on $\mathbb C^*$. More generally, (5) holds with the residue replaced by an inner contour whenever $f$ is holomorphic between that contour and the unit circle and the inner contour lies below both $|q|$ and $|u|$.

For $f=1$, the boundary vanishes. For the first marked insertion $f=2+x+x^{-1}$, only $f_{-1}=1$ contributes, giving

$$
\mathcal B_2[2+x+x^{-1}]=-G_1^2.
\tag{11}
$$

This is exactly the missing contribution in the recorded fixed-point counterexample.

## Recombined Laurent projection

The residue representation alone can introduce inverse-parameter evaluations outside the convergence annulus of an infinite insertion. Recombining its boundary first avoids this problem. Define

$$
f_+(a)=\sum_{n\geq1}f_na^n,
\qquad
f_0=\operatorname{CT}_{|x|=1}f(x).
\tag{12}
$$

For every symmetric $f$ holomorphic in an annulus containing the unit circle,

$$
\boxed{
\mathcal I_2[f]
=G_2f_0
 +(1-q^{-1})w_qf_+(q)
 +(1-u^{-1})w_uf_+(u).
}
\tag{13}
$$

Here $f_+$ is holomorphic in a disk of radius greater than one, so both evaluations converge throughout $|q|,|u|<1$. For example, it can be defined without any exterior continuation by

$$
f_+(a)=\frac1{2\pi i}\int_{|x|=1}
f(x)\frac{a}{x-a}\frac{dx}{x},\qquad |a|<1.
\tag{14}
$$

Equivalently, the complete functional is a single-circle Hardy projection:

$$
\boxed{
\mathcal I_2[f]
=\operatorname{CT}_{|x|=1}
f(x)\left[
G_2+(1-q^{-1})w_q\frac{q}{x-q}
 +(1-u^{-1})w_u\frac{u}{x-u}
\right].
}
\tag{14a}
$$

There is no additional factor of two: $\operatorname{CT}f(x)q/(x-q)=\sum_{n\geq1}f_nq^n=f_+(q)$. In particular, the combined limit $q=u=0$ gives $\mathcal I_2[f]=f_0-f_1$, agreeing with $K(x)=2-x-x^{-1}$ and the original prefactor $G_1^2/2=1/2$.

To prove (13), let $r_q=\operatorname{Res}_{x=q}K(x)\,dx/x$ and define $r_u$ similarly. The partial-fraction expansion of the inversion-invariant rational function $K$ gives

$$
[x^n]K(x)=r_qq^{|n|}+r_uu^{|n|}\quad(n\ne0),
\qquad [x^0]K=1+r_q+r_u,
\tag{15}
$$

in its annulus containing the unit circle. Moreover,

$$
G_1^2r_q=(1-q^{-1})w_q,
\qquad G_1^2r_u=(1-u^{-1})w_u,
\qquad \frac{G_1^2}{2}(1+r_q+r_u)=G_2.
$$

Substitution in (2) proves (13). Wherever all exterior evaluations exist, the equivalent boundary formula is

$$
\mathcal B_2[f]
=-w_q\bigl(f_+(q^{-1})+q^{-1}f_+(q)\bigr)
 -w_u\bigl(f_+(u^{-1})+u^{-1}f_+(u)\bigr).
\tag{16}
$$

Thus the exterior terms in the naive evaluations cancel exactly. Apparent poles at $q=u$ or zero parameters are removed only after combining the terms; (2) supplies their regular limits.

## Complete hook insertion

Use the hook activity from the linked note,

$$
A_m=h^m\bigl(1-(-t)^m\bigr),\qquad
c_m=\frac{(1-q^m)(1-u^m)A_m}{m(1-A_m)},
\qquad C_A=\sum_{m\geq1}c_m.
\tag{17}
$$

Its rank-two insertion is exactly

$$
f_A(x)=\exp\left[-\sum_{m\geq1}c_m(2+x^m+x^{-m})\right].
\tag{18}
$$

If $r_h=|h|(1+|t|)<1$, the exponent converges on $r_h<|x|<r_h^{-1}$. Therefore the recombined formula (13) applies throughout the scalar hook domain. The unrecombined residue formula (5) is directly analytic under the sufficient stronger condition $r_h<\min(|q|,|u|)$. Independently, (5) holds coefficientwise in $h$ everywhere: each fixed $h$-degree has a finite Laurent insertion and a finite boundary sum. Continuing individual fixed-point evaluations without the boundary is not justified.

The complete prefactor in the hook identity is retained. Writing $I_N(A)$ for its rank-$N$ unitary integral,

$$
\operatorname{Tr}(\Psi_A\mathsf R_\xi)
=Z_A G(\xi;q,u)^{-1}\sum_{N\geq0}\xi^NI_N(A),
\qquad I_0=1,\quad I_1=G_1e^{-C_A},\quad I_2=\mathcal I_2[f_A].
\tag{19}
$$

For example, the complete coefficient through the second rank is

$$
\boxed{
[\xi^2]\operatorname{Tr}(\Psi_A\mathsf R_\xi)
=Z_A\left(
\mathcal I_2[f_A]-G_1^2e^{-C_A}+G_1^2-G_2
\right).
}
\tag{20}
$$

No stable factor or lower-rank subtraction has been omitted.

The algebraic ordering step itself extends to every rank:

$$
\frac1{N!}\sum_{\sigma\in S_N}
N!\prod_{i<j}(1-z_{\sigma(j)}/z_{\sigma(i)})^{-1}=1.
\tag{21}
$$

This is the Vandermonde alternant identity, and its diagonal poles cancel against the kernel's double zeros. It provides an ordered residue representation, but its higher-rank boundary strata still need to be retained and organized. Equations (5), (10), and (13) give that organization completely only at rank two. They are signed identities and supply no absolute spectral estimate.
