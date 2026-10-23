# Rank-two trace relation and parameter Bockstein

Date: 2026-10-23. A polarized rank-two trace identity supplies an explicit even–odd cancellation pair in the complete native current complex, preserving the independent $q,u,h$ gradings. At equal current speeds, both classes are nonzero in tridegree $quh^2$. Moving the second speed gives a two-term subcomplex whose differential is multiplication by the speed difference. A diagonal quotient certifies the two special-fiber classes and their nonzero Bockstein. Adding constant diagonal entries extends this mechanism to every $N\ge2$ and tridegree $q^pu^{N-p}h^2$, $1\le p\le N-1$. This is a local cancellation mechanism; it does not remove the generic odd cohomology established in batch 32 or prove positivity of the full Euler character. The derivation is new and awaits separate review.

## Complete differential

Use the graded-dual relative complex of [the two-speed current model](ward-native-skew-current-complex-31.md) with $N=2$ and vacuum source $r=0$. Its Euler character is exactly $\mathcal F_{2,0}=\mathcal S_{2,0}$. Write

$$
X(t)=\sum_{n\ge0}X_nt^n,\qquad
Y(t)=\sum_{n\ge0}Y_nt^n,\qquad
c(t)=\sum_{m\ge1}c_mt^m,
$$

where $X_n,Y_n$ are even matrices of weights $qh^n,uh^n$, and $c_m$ is an odd traceless matrix of weight $h^m$. The remaining odd matrix $\Theta_n$ has weight $quh^n$. In the cohomological convention of [the coupled obstruction](ward-native-coupled-current-odd-obstruction-32.md), the degrees of $X,Y,c,\Theta$ are $0,0,1,-1$.

The complete differential includes

$$
\begin{aligned}
d_bX(t)&=c(t)X(t)-X(t)c(at),\\
d_bY(t)&=c(t)Y(t)-Y(t)c(bt),\\
d_bc(t)&=c(t)^2,\\
d_b\Theta(t)&=X(t)Y(at)-\kappa Y(t)X(bt)
  +\text{terms linear in $c,\Theta$}.
\end{aligned}
\tag{1}
$$

Fix $a\in\mathbb C^\times\setminus\{1,-1\}$ and $\kappa\in\mathbb C^\times$. Regard $b$ as a parameter over $R=\mathbb C[b]$. The formulas extend polynomially to $b=0$; localizing at $b$ recovers the nonzero-speed parameter space without changing the argument at $b=a$. All chain spaces in a fixed tridegree are finite free $R$-modules. Constant $GL_2$ acts by conjugation, and all expressions below are its invariants.

## Polarized determinant

For two $2\times2$ matrices define

$$
B(A,B)=\operatorname{Tr}(A)\operatorname{Tr}(B)-\operatorname{Tr}(AB).
\tag{2}
$$

For even matrices this is the mixed determinant coefficient:

$$
[s]\det(A+sB)=B(A,B).
$$

Set

$$
D=B(X_0,Y_2)+B(X_1,Y_1)+B(X_2,Y_0)
  =[t^2s]\det(X(t)+sY(t)).
\tag{3}
$$

It has cohomological degree zero and tridegree $quh^2$. At $b=a$, the pencil transforms as
$X+sY\mapsto g(t)(X+sY)g(at)^{-1}$ under the positive special-linear current group. Therefore $d_aD=0$.

The finite-rank identity behind this closure is the polarization of the $2\times2$ Cayley–Hamilton relation:

$$
AB+BA-\operatorname{Tr}(A)B-\operatorname{Tr}(B)A+B(A,B)I=0.
\tag{4}
$$

Contracting (4) with a traceless matrix supplies precisely the cancellation in the infinitesimal determinant transformation. Thus the even class uses a rank-two trace relation, rather than a stable free-trace identity.

Only the differential of $Y$ changes when $b$ varies. Subtracting $d_aD=0$ from (1) gives the exact formula

$$
\boxed{\quad d_bD=(b-a)\Omega_b,\quad}
\tag{5}
$$

where

$$
\Omega_b=
-B(X_0,Y_1c_1)-B(X_1,Y_0c_1)
-(a+b)B(X_0,Y_0c_2).
\tag{6}
$$

The odd expression $\Omega_b$ has cohomological degree one and the same tridegree $quh^2$. Applying $d_b$ to (5), and using that the chain module has no $(b-a)$-torsion, proves

$$
d_b\Omega_b=0.
\tag{7}
$$

Equations (5)–(7) use the complete differential. They contain no specialization of $q,u,h$ and do not depend on the quantum-plane parameter $\kappa$.

## Quotient certificate

The following specialization defines a chain map to a smaller supercommutative differential algebra:

$$
X(t)\longmapsto\begin{pmatrix}x(t)&0\\0&0\end{pmatrix},\qquad
Y(t)\longmapsto\begin{pmatrix}0&0\\0&y(t)\end{pmatrix},\qquad
c(t)\longmapsto\begin{pmatrix}\gamma(t)&0\\0&-\gamma(t)\end{pmatrix},
\qquad\Theta(t)\longmapsto0.
\tag{8}
$$

Here $x_n,y_n$ are even and $\gamma_m$, $m\ge1$, are odd. Both shifted matrix products in (1) vanish under (8), and $\gamma(t)^2=0$. Off-diagonal components remain zero under the differential. Thus the quotient respects every part of the complete differential, with

$$
\begin{aligned}
d_bx_n&=\sum_{m=1}^n(1-a^m)\gamma_mx_{n-m},\\
d_by_n&=-\sum_{m=1}^n(1-b^m)\gamma_my_{n-m},\\
d_b\gamma_m&=0.
\end{aligned}
\tag{9}
$$

One may restrict this chain map to the constant-group invariant subcomplex; the target itself need not carry the original $GL_2$ action.

At $b=a$, the images of the two cocycles are

$$
\overline D=x_0y_2+x_1y_1+x_2y_0,
\qquad
\overline\Omega_a=\gamma_1(x_0y_1+x_1y_0)+2a\gamma_2x_0y_0.
\tag{10}
$$

The target has no negative-degree variables, so the nonzero degree-zero cocycle $\overline D$ cannot be a boundary. This proves that $D$ is nonzero in the full cohomology at equal speed.

For the odd class, the target complex in tridegree $quh^2$ has degree-zero basis

$$
P_0=x_0y_2,\qquad P_1=x_1y_1,\qquad P_2=x_2y_0
$$

and degree-one basis

$$
v_0=\gamma_1x_0y_1,\qquad
v_1=\gamma_1x_1y_0,\qquad
v_2=\gamma_2x_0y_0.
$$

There is no degree-two term at this weight: $\gamma_1^2=0$, and the least weight of two distinct ghosts is $h^3$. In these bases, the differential at $b=a$ is

$$
\begin{pmatrix}
-(1-a)&1-a&0\\
0&-(1-a)&1-a\\
-(1-a^2)&0&1-a^2
\end{pmatrix}.
\tag{11}
$$

It has rank two. The functional

$$
\ell(v_0)=\ell(v_1)=1,\qquad
\ell(v_2)=-\frac1{1+a}
\tag{12}
$$

annihilates every column of (11), but

$$
\ell(\overline\Omega_a)=2-\frac{2a}{1+a}
=\frac2{1+a}\ne0.
\tag{13}
$$

Therefore $\Omega_a$ is not a boundary in the quotient, and hence is not a boundary in the complete relative complex. This proves both special-fiber classes directly; their existence is not inferred solely from a zero Euler coefficient.

## Connecting map and cancellation

Let $C_R$ denote the full invariant complex in the chosen tridegree and set $\varepsilon=b-a$. The explicit free subcomplex

$$
K_R:\qquad R\cdot D
\xrightarrow{\;\varepsilon\;}
R\cdot\Omega_b
\tag{14}
$$

lies in degrees zero and one. It has zero Euler character. Its only cohomology over $R$ is the torsion module
$H^1(K_R)=R/(\varepsilon)\cdot[\Omega_b]$. This torsion class remains nonzero in $H^1(C_R)$: an $R$-linear boundary for $\Omega_b$ would specialize to a boundary for $\Omega_a$, contradicting (13). In fact the induced map from $R/(\varepsilon)$ is injective, since a polynomial nonzero at $b=a$ cannot annihilate the specialized nonzero class.

The coefficient sequence

$$
0\longrightarrow C_R
\xrightarrow{\;\varepsilon\;}C_R
\longrightarrow C_a\longrightarrow0
\tag{15}
$$

has connecting map

$$
\delta:H^0(C_a)\longrightarrow H^1(C_R),
\qquad [D]\longmapsto[\Omega_b].
\tag{16}
$$

Reducing its target modulo $\varepsilon$ gives the first parameter Bockstein $[D]\mapsto[\Omega_a]$, which is nonzero by (13). Thus a concrete nonsplit parameter extension pairs the even determinant class with an odd current class while retaining the complete trigrading.

At $b\ne a$, the differential in (14) is an isomorphism, so this particular pair is acyclic. At $b=a$, the differential in (14) vanishes and both classes survive in the full complex. The exact packet coefficient is

$$
[quh^2]\mathcal S_{2,0}=0,
\tag{17}
$$

as derived from the full-bath boundary product in [the equal-speed obstruction](ward-native-coupled-current-odd-obstruction-32.md#explicit-equal-speed-obstruction). The pair has precisely the zero Euler contribution consistent with (17). No assertion that it exhausts the full cohomology is required.

## Determinant extension

For any $N\ge2$ and $1\le p\le N-1$, put

$$
D_{N,p}=[t^2s^{N-p}]\det(X(t)+sY(t)).
\tag{18}
$$

At $b=a$, this is a cocycle for the same special-linear determinant reason. Its divided differential is polynomial and can be written explicitly as

$$
\begin{aligned}
\Omega_{N,p,b}
={}&-[t^2s^{N-p}]\,s\operatorname{Tr}\!\left(
\operatorname{adj}(X(t)+sY(t))\,Y(t)
\bigl(tc_1+(a+b)t^2c_2\bigr)\right),\\
d_bD_{N,p}={}&(b-a)\Omega_{N,p,b},
\qquad d_b\Omega_{N,p,b}=0.
\end{aligned}
\tag{19}
$$

Indeed, $d_b-d_a$ changes only $Y$, by $-Y(t)(c(bt)-c(at))$, and the derivative of a determinant is contraction with its adjugate. Only current modes one and two contribute to the indicated coefficient. Formula (19) specializes to (5)–(6) for $N=2,p=1$.

Extend (8) by $p-1$ diagonal entries carrying only constant $X$ variables $\alpha_1,\ldots,\alpha_{p-1}$, and $N-p-1$ entries carrying only constant $Y$ variables $\beta_1,\ldots,\beta_{N-p-1}$. Set all current components on these additional entries to zero, and set all off-diagonal entries to zero. The current is still traceless. Every shifted matrix product vanishes, and all spectator variables are closed, so this is again a chain map for the complete differential. Write

$$
M=\prod_{i=1}^{p-1}\alpha_i\prod_{j=1}^{N-p-1}\beta_j.
$$

The determinant factors, giving

$$
D_{N,p}\longmapsto M\overline D,
\qquad
\Omega_{N,p,b}\longmapsto M\overline\Omega_b.
\tag{20}
$$

The differential preserves each spectator exponent. Projection to spectator multidegree one therefore reduces any proposed boundary for either expression in (20) to the rank-two boundary calculation (10)–(13). Both classes are nonzero at $b=a$, and their parameter Bockstein is nonzero.

Consequently, for every $N\ge2$ and $1\le p\le N-1$, the full vacuum complex has an explicit subcomplex

$$
R\cdot D_{N,p}\xrightarrow{\;b-a\;}R\cdot\Omega_{N,p,b}
\tag{21}
$$

in tridegree $q^pu^{N-p}h^2$. It is acyclic away from $b=a$, while both fiber classes survive at $b=a$. Its zero Euler contribution agrees with the exact boundary-product coefficient
$[q^pu^{N-p}h^2]\mathcal S_{N,0}=0$ from [the equal-speed obstruction](ward-native-coupled-current-odd-obstruction-32.md#explicit-equal-speed-obstruction).

## Remaining comparison

The inclusion of (14) or (21) in the full complex has not been proved to be a direct-sum decomposition of complexes. Its generic acyclicity consequently gives no concentration theorem for the remaining complex. In particular, [the batch-32 theorem](ward-native-coupled-current-odd-obstruction-32.md#statement) proves that for $N\ge4$ some finite source and tridegree have nonzero odd cohomology at every parameter value, including generic unequal speeds. The present calculation identifies removable special-fiber cohomology, while that theorem identifies persistent generic cohomology. A full positivity argument still needs an Euler comparison for the latter.
