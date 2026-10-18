# Contracted character in the highest Hall band

At the Hall–Littlewood boundary $q=0$, contraction with a symmetric-group character removes the exponential degree loss from every fixed number of highest grand-fugacity coefficients. The highest coefficient is a fake-degree polynomial. The next coefficient is a polynomial quotient of three branching sums of fake degrees, each with coefficient norm equal to the dimension of the contracted representation. A finite near-column Hall–Littlewood block extends the polynomial degree bound to every fixed distance from the top. Consequently, any fixed number of highest coefficients together satisfies a bound by a constant times that dimension at every fixed grand-fugacity radius less than one, uniformly in the external degree and in the second Macdonald parameter throughout the closed unit disc. This is a new derivation awaiting independent review; it does not control a number of layers growing with the external degree.

## Convention

For $\nu\vdash d$, retain the Ward diagonal

$$
d_\nu(\xi;0,u)=[p_\nu]\mathsf R_\xi p_\nu,
\qquad
X_\mu(\xi;0,u)
=\sum_{\nu\vdash d}\chi^\mu(\nu)d_\nu(\xi;0,u).
\tag{1}
$$

Write $\|F\|_1=\sum_j|[u^j]F|$ for a polynomial or Laurent polynomial. Let

$$
\phi_n(t)=\prod_{a=1}^n(1-t^a),
\qquad
[n]_t=\frac{1-t^n}{1-t},
\qquad
\operatorname{fd}_\lambda(t)
=\phi_{|\lambda|}(t)s_\lambda\!\left[\frac1{1-t}\right].
\tag{2}
$$

The principal-specialization or major-index formula gives

$$
\operatorname{fd}_\lambda(t)
=\sum_{T\in\operatorname{SYT}(\lambda)}t^{\operatorname{maj}(T)},
\qquad
\|\operatorname{fd}_\lambda\|_1
=f^\lambda=\dim\lambda.
\tag{3}
$$

For $0\le j\le d$, define the branching sum

$$
F_j^\mu(t)
=\sum_{\substack{\eta\subseteq\mu\\|\eta|=d-j}}
f^{\mu/\eta}\operatorname{fd}_\eta(t).
\tag{4}
$$

Here $f^{\mu/\eta}$ counts standard tableaux of the skew shape, equivalently chains of $j$ box removals from $\mu$ to $\eta$. In particular, $F_0^\mu=\operatorname{fd}_\mu$. Removing the largest $j$ entries of a standard tableau proves

$$
\boxed{\qquad
\|F_j^\mu\|_1
=\sum_\eta f^{\mu/\eta}f^\eta
=f^\mu.
\qquad}
\tag{5}
$$

## Column projector contraction

Use the ordinary Hall–Littlewood parameter $t=u^{-1}$, initially generic. The unsigned power-sum diagonal of the projector onto $P_{(1^d)}$ is

$$
W_{C,\nu}(t)
=\frac{\phi_d(t)}{z_\nu\prod_{m\in\nu}(1-t^m)}.
\tag{6}
$$

This is the projector weight in [ward-hall-band.md](ward-hall-band.md), not the highest Ward coefficient itself. The Frobenius formula immediately gives

$$
\sum_{\nu\vdash d}\chi^\mu(\nu)W_{C,\nu}(t)
=\operatorname{fd}_\mu(t).
\tag{7}
$$

Let $N_1(\nu)$ be the multiplicity of the part one and $(N_1)_j=N_1(N_1-1)\cdots(N_1-j+1)$. Differentiate the power-sum Frobenius expansion $j$ times with respect to $p_1$, then specialize $p_m=(1-t^m)^{-1}$. Since $(p_1^\perp)^js_\mu=\sum_\eta f^{\mu/\eta}s_\eta$, this yields

$$
\boxed{\qquad
\sum_{\nu\vdash d}\chi^\mu(\nu)(N_1(\nu))_jW_{C,\nu}(t)
=\left(\prod_{a=0}^{j-1}[d-a]_t\right)F_j^\mu(t).
\qquad}
\tag{8}
$$

The factor is $\phi_d(t)/((1-t)^j\phi_{d-j}(t))$. Thus no additional factor $z_\nu^{-1}$ occurs in the contracted trace: it is already present in the projector weight (6).

At $q=0$, the Ward eigenvalue on a partition $\lambda$ is $(\xi;u)_{\ell(\lambda)}$. Its highest coefficient only sees the column. Equation (7) therefore gives

$$
\begin{aligned}
[\xi^d]X_\mu(\xi;0,u)
&=(-1)^d u^{\binom d2}\operatorname{fd}_\mu(u^{-1})\\
&=(-1)^d\operatorname{fd}_{\mu'}(u).
\end{aligned}
\tag{9}
$$

The last equality is fake-degree reciprocity, which follows from complementary descent sets under tableau transposition. In particular,

$$
\boxed{\qquad
\|[\xi^d]X_\mu(\xi;0,u)\|_1=f^\mu.
\qquad}
\tag{10}
$$

## Next coefficient

Assume $d\ge2$ and put $A=(2,1^{d-2})$. The only partitions with length at least $d-1$ are $A$ and $C=(1^d)$. The ordinary Hall–Littlewood Pieri identity and scalar product give the unsigned projector weight

$$
W_{A,\nu}(t)
=\frac{(1-t)(N_1(\nu)-[d]_t)^2W_{C,\nu}(t)}
{(1-t^{d-1})(1-t^d)}.
\tag{11}
$$

Each $W_{A,\nu}$ is polynomial: the Hall–Littlewood transition to monomial symmetric functions and its inverse are polynomial unitriangular matrices. Thus the contracted function

$$
T_\mu(t)=\sum_{\nu\vdash d}\chi^\mu(\nu)W_{A,\nu}(t)
\tag{12}
$$

is polynomial as well. Using $N_1^2=(N_1)_2+N_1$ in (8) gives the exact formula

$$
\boxed{\quad
T_\mu(t)
=\frac{(1-t)\left(
[d]_t[d-1]_tF_2^\mu(t)
+(1-2[d]_t)[d]_tF_1^\mu(t)
+[d]_t^2\operatorname{fd}_\mu(t)
\right)}{(1-t^{d-1})(1-t^d)}.
\quad}
\tag{13}
$$

All cyclotomic cancellation is retained in this quotient before a norm is taken. The two nonzero eigenvalues of $\Delta_{e_{d-1}}$ now give

$$
\boxed{\quad
[\xi^{d-1}]X_\mu(\xi;0,u)
=(-1)^{d-1}u^{\binom{d-1}2}
\left(T_\mu(u^{-1})+[d]_u\operatorname{fd}_\mu(u^{-1})\right).
\quad}
\tag{14}
$$

For example, when $d=2$, the next coefficient is $-(2+u)$ for $\mu=(2)$ and $-1$ for $\mu=(1,1)$, while the highest coefficients are $u$ and $1$, respectively. These agree with (9) and (14).

## Uniform coefficient bound

Let $G_\mu(t)$ denote the numerator of (13). Equations (3) and (5) imply

$$
\|G_\mu\|_1
\le2\bigl(d(d-1)+(2d-1)d+d^2\bigr)f^\mu
\le8d^2f^\mu.
\tag{15}
$$

Its degree is at most

$$
D=\binom d2+2d-1.
\tag{16}
$$

For any polynomial $G=(1-t^L)H$, the coefficient-tail argument in [ward-hall-band.md](ward-hall-band.md) proves

$$
\|H\|_1\le\frac{\deg G}{L}\|G\|_1.
\tag{17}
$$

Since (13) is polynomial, apply (17) successively to its two denominator factors. For $d\ge2$,

$$
\frac{D}{d-1}\le2d,
\qquad
\frac{D-(d-1)}d\le d.
$$

Consequently

$$
\|T_\mu\|_1\le16d^4f^\mu.
\tag{18}
$$

Inversion of $u$ and multiplication by a monomial preserve the Laurent coefficient norm. Equation (14), together with $\|[d]_u\|_1=d$, therefore proves

$$
\boxed{\qquad
\|[\xi^{d-1}]X_\mu(\xi;0,u)\|_1
\le(16d^4+d)f^\mu.
\qquad}
\tag{19}
$$

Regularity of the complete Ward diagonal makes (14) polynomial in $u$; cancellation of negative Laurent powers cannot increase this estimate. The same bound holds at every radius $0\le U\le1$.

For every $0\le\rho<1$, define

$$
C(\rho)=1+\sum_{d\ge2}\rho^{d-1}(16d^4+d)<\infty.
\tag{20}
$$

Combining the two highest coefficients gives, uniformly in $d\ge2$ and $U\le1$,

$$
\boxed{\quad
\rho^d\|[\xi^d]X_\mu\|_U
+\rho^{d-1}\|[\xi^{d-1}]X_\mu\|_U
\le C(\rho)\dim\mu.
\quad}
\tag{21}
$$

The estimate holds for every partition $\mu$, with no cost depending on its tail. It supplies two complete coefficient layers of the normalized-character target in [ward-physical-character.md](ward-physical-character.md).

## Fixed distance from the top

The same principle gives a polynomial degree loss for every fixed layer. Let $p(r)$ be the partition number and set

$$
\begin{aligned}
M_j&=\sum_{r=0}^j p(r),\\
V_j&=(1+M_jj!)^{M_j-1},\\
L_j&=2M_j+(j+1)^2,\\
a_j&=j(2M_j+5),\\
C_j&=M_j2^j(j!V_j)^2L_j^{2j}.
\end{aligned}
\tag{22}
$$

For every $d\ge1$, $0\le j\le d$, and $\mu\vdash d$,

$$
\boxed{\qquad
\|[\xi^{d-j}]X_\mu(\xi;0,u)\|_1
\le C_jd^{a_j}\dim\mu.
\qquad}
\tag{23}
$$

The constants are deliberately coarse. Equation (19) is sharper for $j=1$, while (23) establishes the polynomial scale for every fixed $j$.

To prove (23), put

$$
\mathcal I_{d,j}=\{\lambda\vdash d:\ell(\lambda)\ge d-j\}.
\tag{24}
$$

This set is a downward ideal for dominance. For each member, $\lambda'=(d-r,\tau)$ with $0\le r\le j$ and $|\tau|=r$. Hence

$$
|\mathcal I_{d,j}|\le M_j,
\qquad
f^\lambda=f^{\lambda'}\le\binom dr f^\tau\le j!d^j.
\tag{25}
$$

On this finite ideal, the Hall–Littlewood transition is unitriangular:

$$
s_\alpha=\sum_{\lambda\le\alpha}K_{\alpha\lambda}(t)P_\lambda(X;t).
\tag{26}
$$

The Kostka–Foulkes coefficients are nonnegative; see the charge-formula proof in [Nelsen and Ram](https://arxiv.org/abs/math/0401298). Moreover, $K_{\alpha\lambda}(1)$ counts semistandard tableaux of shape $\alpha$ and weight $\lambda$, whose standardization injects into standard tableaux of shape $\alpha$. Therefore

$$
\|K_{\alpha\lambda}\|_1=K_{\alpha\lambda}(1)\le f^\alpha\le j!d^j.
\tag{27}
$$

Write the inverse transition as

$$
P_\lambda=\sum_{\alpha\le\lambda}v_{\lambda\alpha}(t)s_\alpha.
\tag{28}
$$

If $K=I+N$, its strictly triangular part satisfies $N^{M_j}=0$. The coefficient row-sum norm is submultiplicative, and $\|N\|\le M_jj!d^j$. Thus

$$
\sum_\alpha\|v_{\lambda\alpha}\|_1
\le(1+M_jj!d^j)^{M_j-1}
\le V_jd^{j(M_j-1)}.
\tag{29}
$$

Each Kostka–Foulkes polynomial has degree at most $\binom d2$. The finite inverse consequently also gives

$$
\deg v_{\lambda\alpha}\le(M_j-1)\binom d2.
\tag{30}
$$

Let $g_{\mu\alpha\beta}^{\gamma}$ denote the nonnegative multiplicity in the tensor product $S^\mu\otimes S^\alpha\otimes S^\beta$. The Hall–Littlewood projector formula, the Frobenius identity, and (28) give the exact contracted projector

$$
\begin{aligned}
T_{\lambda,\mu}(t)
&:=\sum_{\nu\vdash d}\chi^\mu(\nu)W_{\lambda,\nu}(t)\\
&=\frac{b_\lambda(t)}{\phi_d(t)}E_{\lambda,\mu}(t),\\
E_{\lambda,\mu}(t)
&=\sum_{\alpha,\beta}v_{\lambda\alpha}(t)v_{\lambda\beta}(t)
\sum_\gamma g_{\mu\alpha\beta}^{\gamma}\operatorname{fd}_\gamma(t).
\end{aligned}
\tag{31}
$$

The formula uses algebraic squares of power-sum coefficients, as in the ordinary Hall–Littlewood scalar product. It has no complex conjugation. Taking dimensions of the tensor product gives

$$
\sum_\gamma g_{\mu\alpha\beta}^{\gamma}f^\gamma
=f^\mu f^\alpha f^\beta.
$$

Therefore (25) and (29) imply

$$
\|E_{\lambda,\mu}\|_1
\le f^\mu\left(\sum_\alpha\|v_{\lambda\alpha}\|_1f^\alpha\right)^2
\le(j!V_j)^2d^{2jM_j}f^\mu.
\tag{32}
$$

Let $m=m_1(\lambda)$. Since $\sum_{r\ge2}(r-1)m_r(\lambda)=d-\ell(\lambda)\le j$, one has

$$
d-m=\sum_{r\ge2}r m_r(\lambda)\le2j,
\qquad
\sum_{r\ge2}m_r(\lambda)\le j.
\tag{33}
$$

Cancel $\phi_m(t)$ between $b_\lambda$ and $\phi_d$ in (31). The numerator becomes

$$
G_{\lambda,\mu}(t)
=\left(\prod_{r\ge2}\phi_{m_r(\lambda)}(t)\right)E_{\lambda,\mu}(t),
$$

with

$$
\begin{aligned}
\|G_{\lambda,\mu}\|_1
&\le2^j(j!V_j)^2d^{2jM_j}f^\mu,\\
\deg G_{\lambda,\mu}
&\le(2M_j-1)\binom d2+\frac{j(j+1)}2
\le L_jd^2.
\end{aligned}
\tag{34}
$$

Its remaining denominator is $\prod_{a=m+1}^d(1-t^a)$, with at most $2j$ factors. Each individual projector diagonal is polynomial by the unitriangular Hall–Littlewood transition, so this entire denominator divides $G_{\lambda,\mu}$. Repeated use of (17), even with the coarse bound $a\ge1$, gives

$$
\|T_{\lambda,\mu}\|_1
\le2^j(j!V_j)^2L_j^{2j}d^{2jM_j+4j}f^\mu.
\tag{35}
$$

Finally, set $r=d-j$. Only $\lambda\in\mathcal I_{d,j}$ contributes to $[\xi^r]X_\mu$. Its eigenvalue coefficient is

$$
(-1)^r u^{\binom r2}
\begin{bmatrix}\ell(\lambda)\\r\end{bmatrix}_u.
\tag{36}
$$

The Gaussian binomial has nonnegative coefficients and norm $\binom{\ell(\lambda)}r\le d^j$. Inverting the variable in (35) and multiplying by the monomial in (36) preserve the Laurent norm. Sum over at most $M_j$ partitions to obtain (23).

For every fixed $J$ and $\rho<1$, the polynomial factors in (23) are absorbed by $\rho^{d-j}$ as $d\to\infty$. Thus there is a finite $A_J(\rho)$, independent of $d,\mu$ and $U\le1$, such that

$$
\boxed{\qquad
\sum_{j=0}^{\min(J,d)}\rho^{d-j}
\|[\xi^{d-j}]X_\mu\|_U
\le A_J(\rho)\dim\mu.
\qquad}
\tag{37}
$$

This controls every fixed upper band uniformly over all roots of unity and all representation shapes. The displayed constants grow with $J$ and do not justify summing a band whose width grows with $d$. The full character estimate and extension away from $q=0$ remain open.
