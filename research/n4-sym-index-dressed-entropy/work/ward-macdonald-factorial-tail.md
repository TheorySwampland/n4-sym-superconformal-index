# Universal factorial character-tail bound

Date: 2026-10-20. The retained native-bath estimate already controls every tail by a universal factorial cost after its representation dimension is kept. This yields the required physical exponential shape bound for all tails whose mean layer is at least a fixed multiple of the logarithm of their size. The result holds in the independent complex two-parameter coefficient norm and in every valid external degree. It does not cover arbitrary thin tails. This is a new consequence of the existing retained-bath estimate, awaiting review.

## Statement

Let $\mu=(d-b,\tau)$ be any partition, with $|\tau|=b$, and write $f^\mu=\dim[\mu]$. For each strict triple $0\le\rho,Q,U<1$, there is a finite constant $A(\rho,Q,U)$ such that

$$
\boxed{
\|X_\mu(\xi;q,u)\|_{\rho,Q,U}
\le
A(\rho,Q,U)\,p(d)f^\mu\,2^{10b}(b!)^9.
}
\tag{1}
$$

The constant $A$ is independent of $d,b,\tau$. The displayed factorial cost and its numerical exponential base are independent of all parameter radii.

Define the physical tail statistic

$$
\kappa_*(\tau)=\sum_{(i,j)\in\tau}\min(i,j).
\tag{2}
$$

For any fixed $c_0>0$, the complete character hypothesis therefore holds on the shape class

$$
\kappa_*(\tau)\ge c_0b\log(b+1),
\tag{3}
$$

with the universal base

$$
\boxed{
\|X_\mu\|_{\rho,Q,U}
\le A(\rho,Q,U)\,p(d)f^\mu
\left(e^{19/c_0}\right)^{\kappa_*(\tau)}.
}
\tag{4}
$$

The empty tail is included separately in (4) through the established scalar trace estimate. No restriction such as $b\le d^\alpha$ occurs in (1) or (4).

## Retained-bath input

Use the notation of [Growing character tail at generic parameters](ward-generic-growing-tail.md). Its equation (16), before restricting the relation between $b$ and $d$, gives the exact full-character generating error

$$
\mathcal E_\tau(h)
=
\mathcal X_\tau^{\rm ext}(h)
-R_\infty\mathcal Z(h)
\langle\Pi_h,f_{\tau,h}[AB]\rangle,
\qquad
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty.
$$

For $H=e^{-\varepsilon}$, $\delta=1-H$, and a fixed auxiliary $Q_+\in(Q,1)$, it proves

$$
\|\mathcal E_\tau\|_{H,\rho,Q,U}
\le
C_* f^\tau\,2^b(b!)^5b^b
\delta^{-3b}\exp(A_+/\varepsilon),
\tag{5}
$$

where

$$
A_+=\operatorname{Li}_2(Q_+)+\operatorname{Li}_2(U)
-\operatorname{Li}_2(Q_+U)
<A_0=\frac{\pi^2}{6}.
\tag{6}
$$

The constants depend on the fixed strict radii and $Q_+$ but not on the source degree or shape. Formula (5) retains the completed positive native bath; it is not an estimate of individual Macdonald spectral projectors. Zero target radii follow either from the same formula or by increasing them to a positive strict triple.

For every valid first row $d-b\ge\tau_1$, the degree-$d$ coefficient of $\mathcal E_\tau$ is

$$
E_{d,\tau}
=X_\mu-R_\infty\operatorname{Tr}_{\Lambda_d}\mathsf K_\mu.
\tag{7}
$$

Thus the unrestricted coefficient estimate (5), rather than only the growing-window corollary of that note, is the input here.

## Dimension and degree optimization

Suppose $b\ge1$. A valid partition then has $d\ge2$. Choose

$$
\varepsilon=\sqrt{A_0/d}<1,
\qquad
c=\frac{A_0-A_+}{\sqrt{A_0}}>0.
\tag{8}
$$

Since $1-e^{-\varepsilon}\ge\varepsilon/2$, coefficient extraction in (5) gives

$$
\|E_{d,\tau}\|_{\rho,Q,U}
\le
C_*f^\tau\,2^b(b!)^5b^b
\left(\frac2{\sqrt{A_0}}\right)^{3b}
d^{3b/2}
\exp\!\left(2\sqrt{A_0d}-c\sqrt d\right).
\tag{9}
$$

The partition lower bound used in the source note, with its constant enlarged to include all $d\ge2$, is

$$
p(d)\ge c_{\rm p}\,d^{-1}\exp(2\sqrt{A_0d}),
\qquad c_{\rm p}>0.
\tag{10}
$$

The all-shape hook comparison in [Induced character normalization](ward-hall-induced-normalization.md), equation (13), states

$$
f^\mu\ge2^{-b}\binom db f^\tau.
\tag{11}
$$

Moreover,

$$
\binom db
=\prod_{j=0}^{b-1}\frac{d-j}{b-j}
\ge\left(\frac db\right)^b,
\tag{12}
$$

because every displayed factor is at least $d/b$. Put

$$
K=\left(\frac2{\sqrt{A_0}}\right)^3<4.
$$

Equations (9)–(12) imply

$$
\frac{\|E_{d,\tau}\|_{\rho,Q,U}}{p(d)f^\mu}
\le
C_*(4K)^b(b!)^5b^{2b}
d^{b/2+1}e^{-c\sqrt d}.
\tag{13}
$$

The remaining degree factor is uniformly bounded. With $x=\sqrt d$, the exponential series gives

$$
x^{b+2}e^{-cx}\le (b+2)!\,c^{-b-2}.
\tag{14}
$$

The radius-dependent exponential cost can be placed in a prefactor and one factorial:

$$
c^{-b}\le e^{1/c}b!.
\tag{15}
$$

Finally,

$$
b^{2b}\le e^{2b}(b!)^2,
\qquad
(b+2)!\le6^b b!
\quad(b\ge1).
\tag{16}
$$

The first inequality follows from $b!\ge(b/e)^b$, and the second from $b+1\le2^b$ and $b+2\le3^b$. Substituting (14)–(16) into (13) yields

$$
\frac{\|E_{d,\tau}\|_{\rho,Q,U}}{p(d)f^\mu}
\le
C_*c^{-2}e^{1/c}
(24Ke^2)^b(b!)^9.
\tag{17}
$$

Since $K<4$ and $e^2<8$, one has $24Ke^2<768<2^{10}$. This proves (1) for the error term.

The scalar comparison obeys

$$
\left|\operatorname{Tr}\mathsf K_\mu\right|
=\left|\sum_{\nu\vdash d}\chi^\mu(\nu)\right|
\le p(d)f^\mu,
$$

and $\|R_\infty\|_{\rho,Q,U}<\infty$ at strict radii. Adding it changes only $A$. For $b=0$, use the complete scalar character trace, whose norm is bounded by a fixed grid-product prefactor times $p(d)$. This finishes (1).

## Shape consequence

For $b\ge1$,

$$
\log\!\left(2^{10b}(b!)^9\right)
\le10(\log2)b+9b\log b.
\tag{18}
$$

Under (3),

$$
b\log b\le\frac{\kappa_*(\tau)}{c_0},
\qquad
(\log2)b\le\frac{\kappa_*(\tau)}{c_0}.
$$

Equation (18) is therefore at most $19\kappa_*(\tau)/c_0$, proving (4). This covers every degree for the indicated shape class, including square and sufficiently thick tails.

## Complete physical sector

Let $\mathscr T_{c_0}$ contain the empty tail and every tail satisfying (3). In the exact physical character expansion, retain precisely this subset:

$$
\mathcal F_{\mathscr T_{c_0}}
=
\sum_{d\ge0}
\sum_{\substack{\mu=(d-b,\tau)\vdash d\\
\tau\in\mathscr T_{c_0}}}
s_\mu\!\left[\frac{s+h-sh-z}{1-z}\right]X_\mu.
\tag{19}
$$

Put $B=e^{19/c_0}$. The positive supersymmetric majorant and Schur–Weyl summation in [Physical activity and near-row character](ward-physical-character.md), equations (19a)–(19g), apply termwise to (4). Enlarging the resulting nonnegative shape sum to all partitions yields

$$
\boxed{
\|\mathcal F_{\mathscr T_{c_0}}\|_{\rho,Q,U,S,H,Z}
\le
A(\rho,Q,U)\,
\mathcal Z\!\left(
\frac{H+(1+H)B^2S+B^2Z}{1-B^2Z}
\right)
}
\tag{20}
$$

whenever

$$
H+B^2(1+H)S+2B^2Z<1.
\tag{21}
$$

This is an unconditional bound for the indicated full physical sector. The fixed transverse radii in (21) do not depend on $Q,U$. Multiplying by the exact scalar factor $G/F$, imposing $h=quz/s$, and extracting $\xi^N$ gives a bound $M\rho^{-N}$ for this sector of the index. Its absolute coefficient pressure on the $N^2$ scale is consequently zero. No positivity of the sector's signed coefficients is asserted.

## Sparse sector with subexponential degree growth

The physical summation does not require the precise partition-number factor in (4). Any common degree weight $a_d$ satisfying $\limsup_{d\to\infty}a_d^{1/d}=1$ can replace $p(d)$, because $\sum_d a_dg^d$ converges whenever $g<1$.

For a concrete uniform sector, impose

$$
b\le\frac d{\log^2(d+2)}.
\tag{22}
$$

Equation (18) then gives, for $d\ge1$,

$$
10(\log2)b+9b\log b
\le\frac{20d}{\log(d+2)}.
\tag{23}
$$

Terms with $b=0$ are interpreted separately. Thus every shape in (22) satisfies

$$
\|X_\mu\|_{\rho,Q,U}
\le A(\rho,Q,U)\,f^\mu a_d,
\qquad
a_d=p(d)\exp\!\left(\frac{20d}{\log(d+2)}\right),
\tag{24}
$$

with $a_0=1$ and $\lim a_d^{1/d}=1$. There is no shape penalty in (24).

Let $\mathcal F_{\rm sparse}$ be the exact physical character sum restricted to (22). The same positive Schur–Weyl majorant now yields

$$
\boxed{
\|\mathcal F_{\rm sparse}\|_{\rho,Q,U,S,H,Z}
\le
A(\rho,Q,U)\sum_{d\ge0}a_d
\left(\frac{H+(1+H)S+Z}{1-Z}\right)^d
<\infty
}
\tag{25}
$$

whenever

$$
H+(1+H)S+2Z<1.
\tag{26}
$$

This sector consequently has zero $N^2$ coefficient pressure after the same scalar normalization and physical substitution. For every fixed $\epsilon>0$, all tails with $b\le d^{1-\epsilon}$ lie in (22) once $d$ is large; the finitely many exceptions can be absorbed in the prefactor. More generally, any prescribed cutoff with $b\log(b+1)=o(d)$ gives an analogous subexponential-degree bound.

Combining (20) and (25) isolates the remaining sector to

$$
b>\frac d{\log^2(d+2)},
\qquad
\kappa_*(\tau)<c_0b\log(b+1).
\tag{27}
$$

It includes long row and column tails, for which $\kappa_*(\tau)=b$. The factorial estimate does not supply a fixed exponential shape base on this complementary sector. The full physical character hypothesis, and the original universal entropy proposition, remain open.
