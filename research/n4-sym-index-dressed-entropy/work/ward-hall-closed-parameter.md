# Closed Hall-parameter character trace

Date: 2026-10-20. At the closed Hall value $u=1$, the complete character trace has the exact specialization

$$
\boxed{
X_\mu(\xi;0,1)
=\sum_{\nu\vdash d}\chi^\mu(\nu)(1-\xi)^{\ell(\nu)}.
}
\tag{1}
$$

The exponent is the number of parts of the cycle partition, not the total degree. In particular, the row character already has exponentially growing grand-fugacity coefficient norm at this endpoint. Thus a closed-endpoint evaluation cannot give the strict-radius, degree-uniform prefactor used in the Hall character problem. These deductions await review.

## Derivation limit

Use the conjugated operator from [the Hall width reduction](ward-hall-width.md):

$$
D_u=\operatorname{CT}_z
\exp\left(\sum_{m\geq1}\frac{p_mz^m}{m}\right)
\exp\left(\sum_{m\geq1}(u^m-1)z^{-m}\partial_{p_m}\right),
\qquad D_1=I.
$$

Its first derivative at the closed parameter is the derivation

$$
L:=\left.\partial_uD_u\right|_{u=1}
=\sum_{m\geq1}m h_m\partial_{p_m}.
\tag{2}
$$

For $H(z)=\sum_{n\geq0}h_nz^n$, equation (2) gives

$$
LH(z)=H(z)(H(z)-1),
\qquad
L\left(1-H(z)^{-1}\right)=1-H(z)^{-1}.
$$

Since $H(z)^{-1}=\sum_{n\geq0}(-1)^ne_nz^n$, it follows that $Le_n=e_n$ for $n\geq1$. The derivation rule then gives $Le_\lambda=\ell(\lambda)e_\lambda$.

The complete conjugated Ward operator is $\mathcal R_\xi=F_{\xi,u}(D_u)$, where $F_{\xi,u}(v)=(\xi;u)_\infty/(\xi v;u)_\infty$. Its logarithm, interpreted coefficientwise in $\xi$ on each fixed degree, is

$$
\log\mathcal R_\xi
=-\sum_{m\geq1}\frac{\xi^m}{m}
\frac{I-D_u^m}{1-u^m}.
$$

Equation (2) implies $(I-D_u^m)/(1-u^m)\to L$. Hence the apparent singularity has the finite limit

$$
\boxed{
\mathcal R_\xi\big|_{u=1}
=\exp\bigl(\log(1-\xi)L\bigr),
\qquad
e_\lambda\longmapsto(1-\xi)^{\ell(\lambda)}e_\lambda.
}
\tag{3}
$$

This argument treats $F_{\xi,u}$ and $D_u$ together. Substituting $D_1=I$ into $F_{\xi,u}$ before taking its parameter limit would discard (3).

## Complete source

The operator in (3) is an algebra endomorphism, as is the plethystic source operator $\Psi_Ap_m=A_mp_m$. Modulo products of positive-degree generators, $\Psi_Ae_m=A_me_m$. Thus their composition, written in the polynomial generators $e_1,e_2,\ldots$, sends

$$
e_m\longmapsto(1-\xi)A_me_m
+\text{products of at least two generators}.
$$

On each finite homogeneous degree the matrix is triangular when monomials are ordered by their number of generators. The diagonal at $e_\nu$ is $(1-\xi)^{\ell(\nu)}A_\nu$. Taking the graded trace therefore gives

$$
\boxed{
\mathcal F_1(A)
=\prod_{m\geq1}\frac1{1-(1-\xi)A_m}
=\sum_\nu(1-\xi)^{\ell(\nu)}p_\nu[A].
}
\tag{4}
$$

The source is understood degreewise. Frobenius expansion of $p_\nu[A]$ proves (1). Conjugating the Ward operator by $Jp_m=-p_m$ does not change this trace, because $J$ commutes with the source and character operators.

## Endpoint growth

For the row character, every character value equals one. All coefficients of a fixed grand-fugacity degree have the same alternating sign, so for $\rho>0$,

$$
\boxed{
\|X_{(d)}(\xi;0,1)\|_\rho
=\sum_{\nu\vdash d}(1+\rho)^{\ell(\nu)}
\geq(1+\rho)^d.
}
\tag{5}
$$

Since $p(d)$ is subexponential in $d$, no finite degree-independent $A(\rho)$ can bound (5) by $A(\rho)p(d)$. This concerns the closed parameter $u=1$. It is consistent with the established strict-radius estimate at every $U<1$, whose prefactor is allowed to diverge as $U\uparrow1$. The limit in (1) is coefficientwise at fixed degree and does not make that estimate uniform at the closed endpoint.
