# A uniform vacuum estimate for the actual cubic

## Result and scope

Use the ordinary unitary vacuum $\mathcal N=4$ superconformal OPE with its Ward solution and protected one-variable data as specified below. The argument uses no conjecture on the unprotected gap, no planar approximation and no thermal supersymmetry.

Let $O_N$ be the Hermitian unit-normalized cubic of [#117](../input/problem.md). Inside a unit radial sphere form the vacuum pair
$$
v_N(t)=(2t)^6 O_N(te) O_N(-te)|0\rangle,\qquad |e|=1,\quad 0<t<1.
$$
With $q_{E,N}$ the nonnegative radial weights, including descendants, write
$$
X_N(\rho)=\|v_N(\sqrt\rho)\|^2=\sum_E q_{E,N}\rho^E,\qquad q_{0,N}=1.
$$
The following bounds hold with a common finite constant for every $N\ge3$ and in particular at $\lambda_N=\sqrt N$:
$$
\boxed{\displaystyle
X_N(\rho)\le C(1-\rho)^{-12},\qquad
\sum_{L\le E<L+1}q_{E,N}\le C(1+L)^{11}\quad(L\ge0).
}
\tag{1}
$$
These bounds control the vacuum part of the [finite-rank norm comparison](https://arxiv.org/abs/2609.31309v3) without a large-$N$ factorization assumption. The thermal exterior is a different vector. Its pairing with this family of states remains to be bounded. This note is a paper derivation subject to review.

## Vacuum input

Here $z,\bar z$ are independent four-point cross-ratio variables, $u=z\bar z$, $v=(1-z)(1-\bar z)$. They are unrelated to the thermal time of #117. We use the following published representation-theoretic inputs.

* [Dolan–Osborn, hep-th/0412335v4](https://arxiv.org/abs/hep-th/0412335v4), §§2–3 and Appendix A, give the superconformal expansion, null-multiplet cancellation, threshold recombination and the $p=3$ free data. We use their conventions for $Y_{nm}$, $b_{n,\ell}$ and the coefficient $A_{nm,t\ell}$ of an exchanged superprimary of dimension $\ell+2t$.
* [Alday–Bissi, 1404.5864v1](https://arxiv.org/abs/1404.5864v1), §2 and the color factors, and [Bissi–Manenti–Vichi, 2010.15126v1](https://arxiv.org/abs/2010.15126v1), §§2–4 and the chiral algebra appendix, provide the three-component crossing problem, protected data and finite-rank normalization. Only their analytic inputs are used. No numerical spectrum, uniqueness of a dynamically protected operator, or truncation enters.
* The vacuum radial series is the positive one in [Hogervorst–Rychkov, 1303.1111v2](https://arxiv.org/abs/1303.1111v2), §3, with the Dolan–Osborn spin sign taken out explicitly. It also follows by projecting the reflected pair onto conformal energy and $SO(4)$ spin.

For null $SO(6)$ polarizations let $\mathcal G$ denote the $3333$ correlator stripped of the $12,34$ two-point factors. Its Ward form is
$$
\mathcal G=k+\mathcal G_{\hat f}+s\,\mathcal H,\qquad
s=\prod_{\xi=z,\bar z}(1-\alpha\xi)(1-\bar\alpha\xi),\quad
\sigma=\alpha\bar\alpha,\quad \tau=(1-\alpha)(1-\bar\alpha).
$$
The product uses both occurrences even on the diagonal. The protected part $k,\hat f$ is fixed by the free Wick answer. Its three color coefficients after unit normalization are
$$
1,\qquad a=\frac9{N^2-1},\qquad b=\frac{18(N^2-12)}{(N^2-4)(N^2-1)}.
\tag{2}
$$
They stay bounded. The remaining part is a degree-one polynomial in $\sigma,\tau$, with basis $Y_{00}=1$, $Y_{10}=3(\sigma-\tau)$, $Y_{11}=3(\sigma+\tau)-1$.

Each contribution to $\mathcal H$ from a long block in representation $[n-m,2m,n-m]$ is a coefficient times
$$
Y_{nm}\,u^{-2}(-1)^\ell g_{\Delta+4,\ell}(z,\bar z).
$$
Here $g$ is the ordinary equal-external-dimension scalar block in positive radial convention, retaining the factor $2^{-\ell}$ of Dolan–Osborn. Their ordinary block including the prefactor $u^{(d-\ell)/2}$ is $(-1)^\ell g_{d,\ell}$. Superconformal unitarity imposes $\Delta\ge\ell+2n+2$ and $\ell\equiv n+m\bmod 2$. Above threshold each coefficient is nonnegative.

### Threshold convention

One can use the positive expansion of Alday–Bissi. To make the role of short data explicit, the following choice also works. Keep the terms below threshold fixed, and subtract $-b_{0,\ell+1}/4$ from the raw singlet threshold coefficient of $\mathcal H$. Leave the two $n=1$ threshold coefficients raw. These choices leave nonnegative coefficients.

Indeed the subthreshold coefficients in the conventions of Dolan–Osborn satisfy
$$
A_{00,0\ell}=-b_{1,\ell},\quad A_{10,0\ell}=-b_{2,\ell},
\quad A_{11,1\ell}=-A_{10,0\,\ell+1}/4,
\quad A_{11,0\ell}=A_{10,1\ell}=0 .
$$
After cancellation of nonunitary multiplets the fixed terms outside the long sum contribute only the identity, a term $b_{0,\ell+1}\mathcal C_{00,\ell}/4$ and diagonal $\mathcal C_{n+1\,n+1,\ell-2}$, with their low-spin short replacements. Here $\mathcal C_{nm,\ell}$ denotes the semishort block in the $nm$ notation. At threshold the observable part of a long block decomposes as
$$
\mathcal A^{2n+\ell+2}_{nm,\ell}
=\mathcal C_{nm,\ell}+
\frac{n+2}{4(2n+3)}\,\mathcal C_{n+1\,m,\ell-1}.
$$
Accordingly the coefficient of $\mathcal C_{00,\ell}$ is $A_{00,1\ell}+b_{0,\ell+1}/4$. The coefficient of $\mathcal C_{20,\ell-1}$ for odd $\ell$ is $3A_{10,2\ell}/20$, and that of $\mathcal C_{21,\ell-1}$ for even $\ell$ is $3A_{11,2\ell}/20$. For $\ell=0$ in the last formula, $\mathcal C_{21,-1}$ is a positive multiple of $\mathcal B_{31}$. The indicated multiplets receive no other source in this expansion. Their physical squared coefficients are nonnegative. This avoids making any inference about whether a semishort recombines as the coupling changes.

Call the terms set aside in $\mathcal H$ here $\mathcal H_{\rm fix}$. They and their derivatives of fixed finite order are bounded uniformly in $N$ near $z=\bar z=1/2$. Indeed each $b_{n,\ell}$ in the $p=3$ formulas of Dolan–Osborn §3 is bounded by $C(1+\ell)^k 2^{-\ell}$ for fixed $k$, by (2) and the central binomial coefficient. For their blocks of fixed twist, the hypergeometric formula in Appendix A has a factor $(-z/2)^\ell$ times $\vphantom{F}{}_2F_1(h,h;2h;z)$ with $h=\ell+O(1)$. The Euler integral on $|z|\le 3/5$ bounds the latter by $(1-|z|)^{-h}$. The other hypergeometric factor has fixed parameters. The divided difference at $z=\bar z$ is removable, so Cauchy estimates on a smaller bidisk prove normal convergence including the needed derivatives. The protected rational solution has the same uniformity, with the apparent diagonal poles canceled. Equivalently one can compare with the free theory at the same $N$, whose $\mathcal H$ itself is a fixed linear combination of three rational functions with coefficients (2).

## A positive crossing functional

Define $S,A,T$ by
$$
u^{-3}(\mathcal H-\mathcal H_{\rm fix}) =
S-Y_{10}\frac A6+Y_{11}\frac T6 .
$$
The three functions are sums with nonnegative coefficients of $u^{-5}g_{\Delta+4,\ell}$ in the $00,10,11$ channels respectively. The minus sign on $A$ accounts for odd spin. Let $f_\pm=(f(z,\bar z)\pm f(1-z,1-\bar z))/2$.

Crossing says that the following vector has the same value as in the free theory at the same rank, with identical subtractions:
$$
\mathcal V =
\begin{pmatrix}
(S+5T/6)_-\\
((T-A)/6)_-\\
(S-A/2-2T/3)_+
\end{pmatrix}.
\tag{3}
$$
For a direct check, on the difference of the two theories the fixed terms cancel. The remaining normalized polynomial transforms by $R\mapsto\tau R(\sigma/\tau,1/\tau)$ combined with $u\leftrightarrow v$, since $s$ transforms with $\tau^{-2}$. This swaps the constant and $\tau$ coefficients and fixes the $\sigma$ coefficient. Taking the two symmetric and one antisymmetric combinations gives (3). Its right hand side has uniformly bounded derivatives at the symmetric point by the preceding estimates.

Write $z=(1+y+w)/2$, $\bar z=(1+y-w)/2$. Define
$$
D=\partial_y^3-\partial_y\partial_w^2-10\partial_y,\qquad
B=\partial_y^2-3\partial_w^2+10,\qquad
\mathcal L=\big(6D-2\partial_y,\ -30D+84\partial_y,\ 37-5B\big)\big|_{y=w=0}.
\tag{4}
$$
No truncation in dimension or spin is needed to show
$$
\mathcal L\mathcal V\ \ge\ \frac14(S+A+T)(1/2,1/2).
\tag{5}
$$

For this purpose let $\rho(z)=(1-\sqrt{1-z})/(1+\sqrt{1-z})$, $\rho_1=\rho(z),\,\rho_2=\rho(\bar z)$. A positive radial summand, up to its constant weight, is
$$
K_{\nu j} = u^{-5}(\rho_1\rho_2)^{\nu/2}
\frac{1}{j+1}\sum_{k=0}^j(\rho_1/\rho_2)^{(j-2k)/2}.
$$
The average is the normalized four-dimensional Gegenbauer polynomial. At descendant level $n'$ we have $\nu=\Delta+4+n'$, $j\le\ell+n'$. Thus $\nu\ge j+6$ in $S$, $\nu\ge j+8$ in $A,T$, and $\nu\ge9$ in $A$ because its primary has odd spin. The series and their derivatives converge normally at the evaluation point. Indeed slightly increasing the positive radius absorbs every fixed polynomial in $\nu,j$. The absolute primary sum is controlled by the vacuum OPE in the finite-dimensional $R$ channels at a slightly larger radius, and the shifted equal-external blocks have the same radial exponential scale. The latter follows from the hypergeometric quadratic transformation
$$
z^h{}_2F_1(h,h;2h;z)=(4\rho)^h{}_2F_1(1/2,h;h+1/2;\rho^2)
$$
whose last series is bounded by $(1-|\rho|^2)^{-1/2}$ for $h>0$. Taking the diagonal limit costs at most a polynomial in $\nu$.

Put $r=\sqrt2\,\nu-10$, $Q=2j(j+2)/3$. Dividing the derivatives at the origin by $K_{\nu j}(0,0)$ gives
$$
\partial_y\mapsto r,\qquad B\mapsto r^2+r-3Q,\qquad
D\mapsto(r-1)(r^2-Q).
$$
Indeed, the first three derivatives of $\log\rho((1+y)/2)$ there are $\sqrt2,-\sqrt2/2,7\sqrt2/4$. The average of $(j-2k)^2$ is $j(j+2)/3$. The two pure second derivatives of $K$ divided by $K$ are $r^2+5-r/2$ and $5-r/2+Q$, and differentiating once more gives the cubic expression in (4). The parity projections in (3) act trivially on their corresponding derivatives. Substitution gives the three multipliers
$$
\begin{aligned}
P_S&=6r^3-11r^2-7r+37+(21-6r)Q,\\
P_A&=5r^3-\tfrac52r^2-\tfrac{23}2r-\tfrac{37}2-(5r+\tfrac52)Q,\\
P_T&=(10r^2+47r-74-30Q)/3 .
\end{aligned}
\tag{6}
$$

All decimals below denote exact rationals. In $S$, $r\ge-1.52$. For $r\le3.5$ drop the nonnegative $Q$ term. On $[-1.52,0]$ the minimum of the resulting cubic occurs at an endpoint by its derivative, with values $18043/15625$ and $37$. On $[0,1]$ it is at least $19$, and at $r=1+t$ for $t\ge0$ it is $25-11t+7t^2+6t^3\ge25-121/28$. For $r\ge3.5$ use $Q\le(r+1.52)(r+4.35)/3$. For $A,T$ use $Q\le(r-1.31)(r+1.52)/3$. These upper bounds follow from $j\le\nu-6$ or $j\le\nu-8$, respectively. The resulting lower polynomials are
$$
\begin{array}{c|c|l}
 & t\ge0&\text{lower bound}\\ \hline
S&r-3.5&4t^3+1313t^2/50+28843t/500+135\\
A&r-2.72&10t^3/3+1411t^2/60+136771t/3000+3227/12500\\
T&r-1.31&449t/30+1577/1000 .
\end{array}
$$
In particular each multiplier exceeds $1/4$. Positivity of all radial weights proves (5).

## Return to the local probe

Equations (3)–(5) bound each of $S,A,T$ at the symmetric point independently of the rank. The fixed part is uniformly bounded there. Upon restoring the polarization prefactors this bounds every coefficient of the full homogeneous polarization polynomial. In taking the Hermitian component one does not divide by a vanishing polarization contraction. One first restores $(t_1\cdot t_2\,t_3\cdot t_4)^3$ and then evaluates multilinearly on the unit charged polarizations and their conjugates. The charged two-point function has unit coefficient and the real combination is $(C_3+C_3^\dagger)/\sqrt2$. Thus the normalized identical-scalar vacuum function $\mathcal G_O(x,x)$ is bounded at $x=1/2$ uniformly.

Radial positivity makes $\mathcal G_O(x,x)$ nondecreasing on $0<x<1$. Crossing gives $\mathcal G_O(x,x)=[x/(1-x)]^6\mathcal G_O(1-x,1-x)$. For the antipodal pair $x=4\rho/(1+\rho)^2$ and $X_N(\rho)=\mathcal G_O(x,x)$. These facts prove the first inequality in (1).

For the second, set $\rho=e^{-s}$, $\Re s>0$. In a fixed small neighborhood of zero in that half-plane, crossed-channel analyticity gives
$$
X_N(e^{-s})=\sinh^{-12}(s/2)\,X_N(\tanh^2(s/4)).
\tag{7}
$$
The second argument takes the lift inherited from real $s>0$. The identity follows from $x=\operatorname{sech}^2(s/2)$ and $\rho(1-x)=\tanh^2(s/4)$. The absolute value of the last factor is bounded by its positive-radius sum, so $|X_N(e^{-s})|\le C |s|^{-12}$ with $C$ uniform. For $L$ large set $a=1/L$ and choose a fixed small $h>0$ so that $a+i[-2h,2h]$ is in this neighborhood. The kernel $K(y)=(\sin(hy)/(hy))^2$ has bounded Fourier transform supported on $[-2h,2h]$ and is bounded below by a positive constant on $[-1,1]$. Positivity and Fourier inversion give
$$
\sum_{L\le E<L+1} q_{E,N}
\le C\sum_E q_{E,N}e^{-aE} K(E-L)
\le C'\int_{-2h}^{2h}|a+it|^{-12}\,dt
\le C''L^{11}.
$$
Bounded $L$ is covered by any fixed radius in (1). This argument applies to the positive vacuum weights only.

For the thermal cut of diameter $r_0\in(r_b,1)$ and in the notation of Komargodski §4, the consequence is
$$
|H_N^\gamma(z_b)-1|
\le C\big[1-(r_b/r_0)^2\big]^{-6}\sqrt{F_N(r_0)-1}.
$$
At fixed $r_0$ the only uncontrolled factor here is thermal. The result does not show that this full exterior norm has polynomial size. It may discard the cancellation needed for #117.

[Exact algebra check](check_vacuum.py) verifies the derivatives, crossing matrix and rational polynomial bounds. Run `uv run --no-project --with sympy==1.14.0 python work/check_vacuum.py` from the unit root. It checks neither the physics inputs nor the full proof.
