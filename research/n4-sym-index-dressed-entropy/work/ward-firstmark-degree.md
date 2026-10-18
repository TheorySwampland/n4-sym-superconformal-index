# Degree bound for the complete one-mark Ward trace

The unrestricted continuation in [ward-firstmark-continuation.md](ward-firstmark-continuation.md) can be sharpened to the degree bound required for the one-box-tail character. The key improvement retains the sum of the corner contents in the current estimate. Partitions with large Durfee square have very small corner contents; partitions with a small Durfee square have a much smaller thermal count. The resulting current correction is $o(p(d))$, while the remaining scalar convolution is $O(\sqrt d\,p(d))$. This proves the complete grand-fugacity character estimate for the one-box tail at every fixed strict pair of Macdonald radii. These new derivations await independent review.

## Statement

Set

$$
S_d(\xi;q,u)
=\operatorname{Tr}_{\Lambda_d}(N_1\mathsf R_\xi),
\qquad
T_d(\xi;q,u)=\operatorname{Tr}_{\Lambda_d}\mathsf R_\xi,
\qquad N_1=p_1\partial_{p_1},
$$

using the modified Macdonald ratio and joint coefficient norm of [ward-physical-character.md](ward-physical-character.md). For every fixed $0\leq\rho,Q,U<1$, there is a finite degree-independent constant $C=C(\rho,Q,U)$ such that

$$
\boxed{\qquad
\|S_d\|_{\rho,Q,U}\leq C\sqrt d\,p(d),\qquad d\geq1,
\qquad
\|X_{(d-1,1)}\|_{\rho,Q,U}\leq C\sqrt d\,p(d),\qquad d\geq2.
\qquad}
\tag{1}
$$

More precisely, put

$$
E_d=S_d-\sum_{n=0}^{d-1}T_n.
$$

Then

$$
\boxed{\qquad
\|E_d\|_{\rho,Q,U}=o(p(d))\qquad(d\to\infty).
\qquad}
\tag{2}
$$

For $d\geq2$, $\sqrt d\leq\sqrt2(d-1)$ and $\dim(d-1,1)=d-1$. Thus (1) proves equation (17) of [ward-physical-character.md](ward-physical-character.md) for the entire one-box-tail family with $B=1$, after changing its common prefactor. No estimate uniform in the number of tail boxes follows from this theorem.

## Selected circle

Fix larger strict radii

$$
Q<Q_*<1,\qquad U<U_*<1,\qquad
\rho<\rho_1<\rho_2<1,
$$

where $Q_*,U_*>0$ and $\log Q_*/\log U_*$ is irrational. Write

$$
A_*=Q_*U_*,\qquad r_*=\max(Q_*,U_*)<1.
$$

The argument in [ward-firstmark-continuation.md](ward-firstmark-continuation.md) constructs a holomorphic function

$$
\mathcal S(h,\xi;q,u)=\sum_{d\geq0}h^dS_d
$$

throughout the strict bidisc in $(h,\xi)$, for parameters on this nonresonant torus. Its exact decomposition is

$$
\begin{aligned}
\mathcal S(h,\xi;q,u)
&=\frac{h}{1-h}\mathcal T(h,\xi;q,u)+\mathcal E(h,\xi;q,u),\\
\mathcal T&=\sum_\lambda h^{|\lambda|}R_\lambda,\\
\mathcal E
&=-\frac{h(1-qu)\xi}{(1-h)^2}
\sum_\lambda h^{|\lambda|}R_\lambda\mathscr J_\lambda(t_*),
\qquad
t_*=-\frac{\xi(h-qu)}{1-h}.
\end{aligned}
\tag{3}
$$

In particular $[h^d]\mathcal E=E_d$. The sum on the last line is first evaluated away from its possible corner poles. Their absolutely convergent residues cancel between adjacent partitions, as proved in the continuation note; $\mathcal E$ is consequently holomorphic in $\xi$ throughout $|\xi|<1$.

For $|h|=H<1$, define

$$
\eta=\frac{|h-qu|}{|1-h|},\qquad
\overline T=
\max\left\{1,\rho_2\frac{H+A_*}{1-H}\right\}.
\tag{4}
$$

There is a circle $|\xi|=r$, with $\rho_1\leq r\leq\rho_2$, on which

$$
|t_*|\leq\overline T,
\qquad
\boxed{\quad
|1-t_*q^ju^i|\geq m_{\overline T}
\geq\frac{c}{(\overline T+1)[1+\log(\overline T+2)]^2}
\quad(i,j\geq0).
\quad}
\tag{5}
$$

Here and below positive constants may depend on the fixed larger radii, but not on $H$, the partition, or the parameter phases.

For completeness, if $\rho_2\eta\leq1/2$, use $r=\rho_2$ and the lower bound $1/2$. Otherwise the interval

$$
[\rho_1\eta,\rho_2\eta]
$$

has length at least $w_0=(\rho_2-\rho_1)/(2\rho_2)$ and lies below $\overline T$. The number of radial grid points $Q_*^{-j}U_*^{-i}$ not exceeding $\overline T+1$ is at most $C[1+\log(\overline T+2)]^2$. Delete intervals of radius $c/[1+\log(\overline T+2)]^2$ around them, with $c$ small enough that their total length is less than $w_0/2$. A remaining point $T=r\eta$ has the required radial separation. Dividing by the radial grid value gives (5) for points below $\overline T+1$; points above it satisfy $1-T/(Q_*^{-j}U_*^{-i})\geq1/(\overline T+1)$.

## Corner envelope

Let

$$
\Theta_\lambda
=\sum_{(i,j)\in\mathcal A_\lambda\cup\mathcal R_\lambda}
Q_*^jU_*^i,
\tag{6}
$$

where corner coordinates are zero-based. On the circle selected in (5), the stronger bound is

$$
\boxed{\qquad
|\mathscr J_\lambda(t_*)|
\leq\exp\!\left[C\log^3(\overline T+2)\right]\Theta_\lambda.
\qquad}
\tag{7}
$$

To prove it, set $a=qu$ and write the corner product as

$$
P_\lambda(t)=a\prod_{e\in\mathcal A_\lambda\cup\mathcal R_\lambda}(1+v_e),
$$

$$
v_e=
\begin{cases}
(1-a^{-1})t\chi_e/(1-t\chi_e),&e\in\mathcal A_\lambda,\\
(1-a)t\chi_e/(1-t\chi_e),&e\in\mathcal R_\lambda.
\end{cases}
\tag{8}
$$

On the fixed parameter torus, (5) implies

$$
|v_e|\leq C\frac{|t|}{m_{\overline T}}|\chi_e|.
$$

The finite product inequality

$$
\left|\prod_e(1+v_e)-1\right|
\leq\left(\sum_e|v_e|\right)\prod_e(1+|v_e|)
$$

and $\mathscr J_\lambda(t)=(a-P_\lambda(t))/[(1-a)t]$ give

$$
|\mathscr J_\lambda(t)|
\leq C m_{\overline T}^{-1}\Theta_\lambda
\prod_{i,j\geq0}(1+xQ_*^jU_*^i),
\qquad
x=C\overline T/m_{\overline T}.
\tag{9}
$$

The limiting estimate at $t=0$ follows from the same finite product identity before dividing by $t$.

For fixed strict $Q_*,U_*$, the whole-grid product obeys

$$
\log\prod_{i,j\geq0}(1+xQ_*^jU_*^i)
\leq C\log^3(x+2),\qquad x\geq0.
\tag{10}
$$

Indeed, with $b=\min\{\log(1/Q_*),\log(1/U_*)\}>0$, its logarithm is at most

$$
\sum_{n\geq0}(n+1)\log(1+xe^{-bn}).
$$

Split this sum at $n=\lceil2\log(x+2)/b\rceil$. The initial part has $O(\log^2(x+2))$ terms with multiplicity, each bounded by $\log(1+x)$; the remaining part is bounded using $\log(1+y)\leq y$ and a geometric tail. Equations (5), (9), and (10) prove (7). In particular, taking the current's absolute value has retained one full sum of corner contents.

## Durfee split

Let $D=D(\lambda)$ be the Durfee size. Every removable corner has $i+j\geq D-1$, and every addable corner has $i+j\geq D$. There are at most $2D$ removable corners and $2D+1$ addable corners: a removable corner must lie in one of the first $D$ rows or first $D$ columns, with at most one per row and column, and the number of addable corners is one larger. Therefore, including the empty partition by changing the constant,

$$
\Theta_\lambda\leq C(D+1)r_*^D\leq C'e^{-cD}.
\tag{11}
$$

The fixed-Durfee generating function is

$$
\sum_{\lambda:D(\lambda)=D}H^{|\lambda|}
=\frac{H^{D^2}}{(H;H)_D^2}.
\tag{12}
$$

It follows by decomposing a partition into its $D\times D$ square and two partitions with at most $D$ rows or columns.

Write $H=e^{-\varepsilon}$, $0<\varepsilon\leq1$, and choose

$$
L=\left\lceil\varepsilon^{-1/2}\right\rceil.
$$

For $D\geq L$, (11) supplies a factor $e^{-cL}$ against the complete partition sum. For $D<L$, use the fixed whole-grid bound for $\Theta_\lambda$ and

$$
\sum_{\lambda:D(\lambda)<L}H^{|\lambda|}
\leq L(1-H)^{-2L},
$$

which follows directly from (12). Hence

$$
\boxed{\quad
\sum_\lambda H^{|\lambda|}\Theta_\lambda
\leq C\left[
\mathcal Z(H)e^{-c\varepsilon^{-1/2}}
+L(1-H)^{-2L}
\right].
\quad}
\tag{13}
$$

The bound on the small-Durfee term costs only $\exp[O(\varepsilon^{-1/2}\log(1/\varepsilon))]$.

## Current correction

The scalar eigenvalue bound at $|\xi|\leq\rho_2$ is uniform in the partition:

$$
|R_\lambda|\leq
\prod_{i,j\geq0}
\frac{1+\rho_2Q_*^jU_*^i}{1-\rho_2Q_*^{j+1}U_*^{i+1}}
=:L_*<\infty.
$$

Also $|1-h|\geq1-H\geq\varepsilon/2$ on $|h|=H$, and (4) gives $\overline T\leq C/\varepsilon$. Combining (3), (7), and (13) on the selected $\xi$ circle yields

$$
\begin{aligned}
|\mathcal E(h,\xi;q,u)|
\leq{}&C\varepsilon^{-2}
\exp\!\left[C\log^3(2/\varepsilon)\right]\\
&\times\left[
\mathcal Z(e^{-\varepsilon})e^{-c\varepsilon^{-1/2}}
+L(1-e^{-\varepsilon})^{-2L}
\right].
\end{aligned}
\tag{14}
$$

The residue cancellation has already proved that $\mathcal E$ is holomorphic inside this circle. The maximum principle therefore extends (14) to every $|\xi|\leq\rho_1$, uniformly over all phases of $h,q,u$ on their chosen circles.

Finite-degree regularity of the complete Ward operator, followed by Cauchy extraction in $(\xi,q,u)$ on the fixed larger radii, costs only

$$
K_*=
\frac{1}{(1-\rho/\rho_1)(1-Q/Q_*)(1-U/U_*)}.
\tag{15}
$$

Cauchy extraction in $h$ adds $e^{\varepsilon d}$. Thus $\|E_d\|_{\rho,Q,U}$ is at most $K_*e^{\varepsilon d}$ times the right side of (14).

## Partition saddle

Put $A=\pi^2/6$. The elementary decreasing-function integral bound gives

$$
\log\mathcal Z(e^{-\varepsilon})
=\sum_{j\geq1}-\log(1-e^{-\varepsilon j})
\leq\frac1\varepsilon\int_0^\infty-\log(1-e^{-x})\,dx
=\frac{A}{\varepsilon}.
\tag{16}
$$

The Hardy–Ramanujan estimate, also used in [ward-character-test.md](ward-character-test.md), gives $p(d)\geq c d^{-1}e^{2\sqrt{Ad}}$ for all sufficiently large $d$. Choose

$$
\varepsilon=\sqrt{A/d}.
$$

After dividing the first term in (14), with its Cauchy factor, by $p(d)$, equations (15)–(16) give an upper bound of the form

$$
C d^2\exp\!\left[C\log^3(d+2)-c'd^{1/4}\right]\longrightarrow0.
\tag{17}
$$

For the second term, the logarithm of the corresponding ratio is at most

$$
-\sqrt{Ad}
+O(d^{1/4}\log(d+2))
+O(\log^3(d+2)),
\tag{18}
$$

which also tends to $-\infty$. This proves (2).

Finally, the scalar trace has the coefficient majorant

$$
\|T_n\|_{\rho,Q,U}\leq L(\rho,Q,U)p(n).
$$

The partition-ratio estimate in [ward-character-test.md](ward-character-test.md), equation (4), implies

$$
\sum_{n=0}^{d-1}p(n)
\leq C\sqrt d\,p(d).
\tag{19}
$$

Combining (2), (19), and $S_d=E_d+\sum_{n<d}T_n$ gives the first inequality in (1), after absorbing finitely many degrees. The identity $X_{(d-1,1)}=S_d-T_d$ gives the second.

## Leading character asymptotic

The common large-partition eigenvalue is the convergent whole-grid product

$$
R_\infty(\xi;q,u)
=\prod_{i,j\geq0}\frac{1-\xi q^ju^i}{1-\xi q^{j+1}u^{i+1}}
=(\xi;q)_\infty(\xi u;u)_\infty.
\tag{20}
$$

At fixed strict coefficient radii, a partition with Durfee size $D$ contains every cell of the $D\times D$ square. The sum of the omitted grid contents is therefore at most $C(Q^D+U^D)$. Using

$$
r_\xi(\chi)-1=-\frac{(1-qu)\xi\chi}{1-qu\xi\chi}
$$

and telescoping the omitted-factor product gives

$$
\|R_\lambda-R_\infty\|_{\rho,Q,U}\leq Ce^{-cD}.
\tag{21}
$$

Zero target radii follow by first bounding at larger positive strict radii. Splitting the partitions of $d$ at $D=\lceil d^{1/4}\rceil$, the large-Durfee contribution is at most $Cp(d)e^{-cd^{1/4}}$. For the small-Durfee contribution, (12) and Cauchy extraction at $H=e^{-\sqrt{A/d}}$ give $\exp[\sqrt{Ad}+O(d^{1/4}\log(d+2))]$, which is smaller than the same bound after adjusting $c,C$. Thus

$$
\|T_d-R_\infty p(d)\|_{\rho,Q,U}
\leq Cp(d)e^{-cd^{1/4}}
\tag{22}
$$

for all sufficiently large $d$. The cumulative error in (22) is $o(p(d))$: split its sum at $d/2$, use (19) on the upper part and the Hardy–Ramanujan exponential gap on the lower part. Combining this with (2) proves

$$
\boxed{\quad
X_{(d-1,1)}
=R_\infty\left(\sum_{n=0}^{d-1}p(n)-p(d)\right)+o(p(d))
\quad}
\tag{23}
$$

in the joint coefficient norm. Finally, the local Hardy–Ramanujan ratio at $d-n=O(\sqrt d)$, dominated by the partition-ratio bound used in (19), gives

$$
\frac{\sum_{n<d}p(n)}{\sqrt d\,p(d)}\longrightarrow\frac{\sqrt6}{\pi}.
$$

Consequently

$$
\boxed{\qquad
\frac{X_{(d-1,1)}(\xi;q,u)}{\sqrt d\,p(d)}
\longrightarrow\frac{\sqrt6}{\pi}(\xi;q)_\infty(\xi u;u)_\infty
\qquad}
\tag{24}
$$

in every fixed strict joint coefficient norm.

## Scope

The constants in (1) may diverge arbitrarily as the strict parameter radii approach one. Their dependence is confined to a single degree-independent prefactor, as required for this character family. The proof controls every grand-fugacity coefficient simultaneously and does not rely on a positive-coefficient assertion.

Higher tails require a new mechanism. The two-mark pole accumulation in [ward-firstmark-continuation.md](ward-firstmark-continuation.md) prevents a direct repetition of the locally finite meromorphic argument. In particular, the theorem establishes the full generic one-box case of the proposed character estimate; it does not establish that estimate for arbitrary tails or the physical entropy proposition.
