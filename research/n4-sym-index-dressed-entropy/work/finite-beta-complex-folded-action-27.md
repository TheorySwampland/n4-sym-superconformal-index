# Complete complex folded action and its Gaussian factor

Date: 2026-10-23. The positive-tilt logarithmic seam changes the complex period-transfer kernel by a universal sawtooth. Keeping this term gives an exact diagonal Fourier representation of the full triangular boundary action. After fixing mass and the trace, every nonconstant Fourier block is nondegenerate, with singular values comparable to the reciprocal frequency. The Gaussian factor of any finite Fourier section changes by a uniformly bounded, convergent product when the complete modular source is restored.

This is a theorem about the complete complex continuum action and its explicitly constructed finite-dimensional Gaussian contours. It does not identify those contours with a finite-rank eigenvalue cycle, prove existence of an exact critical configuration near the quantiles, or control the full signed physical integral. The new deduction awaits independent review.

## Physical logarithm and lift kernel

Keep the full pair factor, physical regulator interval $0\le\delta\le\beta/4$, and coefficients $S_\delta,C_m,V_m$ of [the exact affine pair form](finite-beta-affine-pair-normal-form.md). In particular,

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\delta_N=\frac{\beta}{N^2}.
$$

Write

$$
h_\delta(s)=\sum_{m\ge1}C_m
(e^{2\pi ims}-e^{-2\pi ims}),\qquad
v_\delta(s)=\sum_{m\ge1}V_m
(e^{2\pi ims}+e^{-2\pi ims}).
\tag{1}
$$

The notation here treats $h_\delta,v_\delta$ as periodic functions of the additive argument. Their full series converge normally in one common strip. The actual positive-tilt even logarithm is

$$
\begin{aligned}
K_{\delta,+}(s)={}&
2S_\delta-\frac{i\pi}{6}+i\pi s^2
+s h_\delta(s)+v_\delta(s)\\
&+2\log|2\sin\pi s|-2\pi i\lfloor|s|\rfloor,
\end{aligned}
\tag{2}
$$

as proved in [the boundary-force theorem](finite-beta-triangular-boundary-force-26.md). Its derivative includes the internal-vector contact term selected by a positive rigid tilt. Values at the integer logarithmic singularities are understood through locally integrable distributions.

For $-1<s<1$, put

$$
L_\delta(s)=2\pi i B_1(\{s\})+h_\delta(s),
\qquad B_1(x)=x-\frac12\quad(0<x<1).
\tag{3}
$$

This is an odd, one-periodic, bounded function with an imaginary jump at each integer. Direct substitution into (2) gives

$$
\begin{aligned}
K_{\delta,+}(s+1)-K_{\delta,+}(s)&=L_\delta(s),\\
K_{\delta,+}(s-1)-K_{\delta,+}(s)&=-L_\delta(s),
\qquad -1<s<1,\quad s\ne0.
\end{aligned}
\tag{4}
$$

For example, when $0<s<1$, the first difference is $i\pi+2\pi is+h_\delta(s)-2\pi i$; when $-1<s<0$, the seam difference in that formula is zero. Both give (3). The second identity follows in the same way or from evenness.

The Fourier series of the sawtooth gives

$$
\boxed{
L_\delta(s)=\sum_{m\ge1}\ell_m
(e^{2\pi ims}-e^{-2\pi ims}),\qquad
\ell_m=C_m-\frac1m=-\frac{\mathfrak a_m}{m},
\quad \mathfrak a_m=1-mC_m.
}
\tag{5}
$$

The sawtooth series converges in every finite $L^p$ space and pointwise away from the seam. The physical coefficient bound in [the folded response theorem](finite-beta-folded-boundary-response-26.md#uniform-nonconstant-inverse) is

$$
2\sum_{m\ge1}|mC_m|<0.005063.
\tag{6}
$$

In particular every $\mathfrak a_m$ is nonzero, uniformly in the entire regulator interval, and $|\ell_m|$ is uniformly comparable to $m^{-1}$. The derivative of (3) is

$$
L_\delta'=D_\delta-2\pi i\sum_{k\in\mathbb Z}
\delta_{\rm D}(s-k),
\tag{7}
$$

which explains the diagonal identity term in the completed force operator. Its omission would change the complex action.

## Exact folded action

Let a complex $L^2$ density on $(-1,1)$ be written on two branches as

$$
f_0(x)=\mu(x),\qquad f_{-1}(x)=\mu(x-1),
\qquad 0<x<1.
$$

Define the folded mass, integer lift moment, and physical first-moment density by

$$
\rho=f_0+f_{-1},\qquad
\kappa=-f_{-1},\qquad
\nu=x\rho+\kappa.
\tag{8}
$$

Thus

$$
f_0=(1-x)\rho+\nu,\qquad
f_{-1}=x\rho-\nu,\qquad
\int_{-1}^1s\mu(s)\,ds=\int_0^1\nu(x)\,dx.
\tag{9}
$$

The triangular density has $\rho=1$ and $\nu=0$. Fix total mass one and the determinant-one continuum trace:

$$
\int_0^1\rho=1,\qquad \int_0^1\nu=0.
\tag{10}
$$

Summing the four branch pairs using (4) proves

$$
\mathcal S_\delta(\mu)
=\frac12\iint K_{\delta,+}(x-y)\rho(x)\rho(y)\,dx\,dy
+\int\kappa(x)(L_\delta*\rho)(x)\,dx.
\tag{11}
$$

The base difference $x-y$ is in $(-1,1)$, so its explicit seam term in (2) is zero. Oddness of $L_\delta$ gives

$$
\int x\rho(x)(L_\delta*\rho)(x)\,dx
=\frac12\iint(x-y)L_\delta(x-y)\rho(x)\rho(y)\,dx\,dy.
\tag{12}
$$

Consequently, with a genuinely periodic even kernel,

$$
\begin{aligned}
P_\delta(s)
&=K_{\delta,+}(s)-sL_\delta(s)\\
&=2S_\delta-i\pi B_2(\{s\})
+v_\delta(s)+2\log|2\sin\pi s|,\qquad
B_2(x)=x^2-x+\frac16,
\end{aligned}
\tag{13}
$$

the entire action is

$$
\boxed{
\mathcal S_\delta(\rho,\nu)
=\frac12\iint P_\delta(x-y)\rho(x)\rho(y)\,dx\,dy
+\int\nu(x)(L_\delta*\rho)(x)\,dx.
}
\tag{14}
$$

For $s<0$, evenness verifies the same formula (13). Alternatively, (4) makes $K_{\delta,+}(s)-sL_\delta(s)$ periodic on the base difference interval. Both kernels in (14) are integrable on the circle; the logarithmic kernel is also square integrable. Thus these formulas define continuous bilinear forms on $L^2$, and their proof extends from bounded smooth densities by approximation. No conjugation of the complex densities is taken.

The nonconstant Fourier coefficients of $P_\delta$ are

$$
\boxed{
E_m=V_m-\frac1m-\frac{i}{2\pi m^2},
\qquad m\ge1.
}
\tag{15}
$$

Indeed $B_2$ has coefficients $1/(2\pi^2m^2)$, while $2\log|2\sin\pi s|$ has coefficients $-1/m$. Its constant Fourier coefficient is exactly $2S_\delta$.

Let $f=\rho-1$. Conditions (10), the zero means of $L_\delta$, and (14) now give the exact quadratic identity

$$
\boxed{
\mathcal S_\delta(1+f,\nu)-S_\delta
=\frac12\int f(P_\delta*f)+\int\nu(L_\delta*f),
\qquad \int f=\int\nu=0.
}
\tag{16}
$$

There are no cubic or higher density terms to discard. This does not eliminate nonlinearities in a separate parametrization by moving eigenvalues or support endpoints.

## Nondegenerate complex Fourier block

For one positive frequency $m$, use complex amplitudes

$$
f=A\cos(2\pi mx)+B\sin(2\pi mx),\qquad
\nu=C\cos(2\pi mx)+D\sin(2\pi mx).
$$

Its contribution to (16) is

$$
q_m=\frac{E_m}{4}(A^2+B^2)
+\frac{i\ell_m}{2}(AD-BC).
\tag{17}
$$

Set $a=(A,B)^{\mathsf T}$, $b=(C,D)^{\mathsf T}$ and
$J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$.
For $q_m=\tfrac12(a,b)^{\mathsf T}\mathsf H_m(a,b)$,

$$
\boxed{
\mathsf H_m=
\frac12
\begin{pmatrix}
E_m I_2&i\ell_m J\\
-i\ell_m J&0
\end{pmatrix},
\qquad
\det\mathsf H_m=\frac{\ell_m^4}{16}.
}
\tag{18}
$$

This is a complex symmetric Hessian, rather than a Hermitian matrix. The zero lift-lift block does not create a zero mode: the mixed block is invertible. Equations (5)–(6) already bound its inverse.

More precisely there are positive constants $c,C$, independent of $m$ and $\delta$ in the full regulator interval, such that

$$
\boxed{
\frac c m\le\sigma_{\min}(\mathsf H_m)
\le\sigma_{\max}(\mathsf H_m)\le\frac C m.
}
\tag{19}
$$

The normally convergent modular formula gives $|V_m|\le C_0r^m/m$ for some fixed $r<1$; hence $m|E_m|$ is uniformly bounded. Meanwhile $m|\ell_m|$ is bounded above and below by (6). These facts give the upper bound for $m\mathsf H_m$. Solving its two block equations first for $a$ and then for $b$ gives a uniform inverse, proving the lower bound. Thus the smallest singular value of a section containing frequencies one through $M$ is at least $c/M$.

The real-part Hessian in [the earlier folded calculation](finite-beta-triangular-folded-hessian.md) remains indefinite and has exponentially weak mixed coefficients at high frequency. It is a different operator: the leading sawtooth in (3) is purely imaginary and disappears upon taking real parts. The present result retains exactly the term that supplies complex nondegeneracy.

## Explicit Gaussian contour

There is a bounded linear change of variables with determinant one,

$$
b'=b+\frac{iE_m}{2\ell_m}Ja,
\qquad
q_m=\frac{i\ell_m}{2}a^{\mathsf T}Jb'.
\tag{20}
$$

Its norm and inverse norm are uniform by (19). Put
$\omega_m=i\ell_m/|\ell_m|$, which has modulus one. The real four-plane parametrized by $u,v\in\mathbb R^2$ through

$$
a=\frac{u+iv}{\sqrt2},\qquad
Jb'=-\overline{\omega_m}\frac{u-iv}{\sqrt2}
\tag{21}
$$

obeys

$$
q_m=-\frac{|\ell_m|}{4}(|u|^2+|v|^2).
\tag{22}
$$

The complex Jacobian from $(u,v)$ to $(a,b)$ has modulus one. Thus this is an explicit descending Gaussian plane, with a nonzero holomorphic integral. Its orientation can be transported continuously as the complete modular source is turned on from zero; (6) prevents a determinant crossing.

For a section with $M$ modes and exponent $N^2\sum_{m=1}^M q_m$, denote this oriented Gaussian integral by $Z_{M,N}^{\rm quad}$. Equation (22) gives

$$
\boxed{
|Z_{M,N}^{\rm quad}|
=\left(\frac{4\pi}{N^2}\right)^{2M}
\prod_{m=1}^M|\ell_m|^{-2}
=\left(\frac{4\pi}{N^2}\right)^{2M}(M!)^2
\prod_{m=1}^M|\mathfrak a_m|^{-2}.
}
\tag{23}
$$

In particular, for any $M=O(N)$ its logarithm is $O(N\log N)$ in absolute value. This statement concerns the displayed density-mode integral and its specified volume form. It does not count the modes of the original eigenvalue integral.

## Complete modular Gaussian ratio

Let $Z_{M,N}^{\rm bare}$ be the same Gaussian construction with $C_m=V_m=0$ and with the transported orientation just described. The exact ratio is

$$
\boxed{
\frac{Z_{M,N}^{\rm quad}}{Z_{M,N}^{\rm bare}}
=\prod_{m=1}^M(1-mC_m)^{-2}.
}
\tag{24}
$$

The $V_m$ terms drop out of the Hessian determinant through the unit-determinant shear (20). This includes all source modes present in the chosen section, rather than a small-source expansion of their integral.

Write $b=\sum_{m\ge1}|mC_m|<0.005063/2$. The logarithm chosen from zero satisfies

$$
\sum_{m\ge1}|\log(1-mC_m)|
\le\frac{b}{1-b}.
\tag{25}
$$

Therefore (24) converges absolutely and uniformly in the regulator interval to a nonzero factor

$$
\boxed{
\mathfrak G_\delta=\prod_{m\ge1}(1-mC_m)^{-2},
\qquad
|\log\mathfrak G_\delta|\le\frac{2b}{1-b}<0.00508.
}
\tag{26}
$$

In particular $|\mathfrak G_\delta-1|<0.0051$. Normal convergence also gives $\mathfrak G_{\delta_N}\to\mathfrak G_0$ with error $O(N^{-2})$. The [Arb program](finite_beta_complex_folded_action.py) and [certificate](finite_beta_complex_folded_action.json) enclose $\mathfrak G_0$ by a finite product and an explicit geometric tail. They certify only this Fourier Gaussian ratio.

The certified value is

$$
\mathfrak G_0
=0.999953224108900316113917973433074
-0.004559384646674202202379243146305\,i,
\tag{27}
$$

with error below $10^{-33}$ in each displayed component. Twelve modes suffice; the bound on the omitted product is below $9.03\times10^{-35}$.

## Physical connection still required

This calculation removes a possible quadratic loss from the determinant of the completed complex density Hessian. The apparent exponential weakness of the real transfer block does not persist in that complex determinant. Every nonconstant mass/trace-preserving Fourier mode has a controlled Gaussian plane, and the complete modular correction to its Gaussian product is bounded independently of the section size.

It remains necessary to construct a compatible finite-rank coordinate map and measure, handle the discrete branch occupation and endpoints, prove that the relevant eigenvalue contour reaches the chosen planes, and control its complement. Complex density amplitudes are not automatically legal eigenvalue contour coordinates. In particular, the Gaussian product here cannot be multiplied into the pointwise action of [the quantile construction](finite-beta-triangular-quantile-configuration.md) to claim a physical asymptotic. The moving-endpoint compatibility condition and the full signed connection problem remain in force.
