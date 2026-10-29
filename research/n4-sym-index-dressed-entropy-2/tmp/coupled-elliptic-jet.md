# Coupled order-three branch and soft jet obstruction

Date: 2026-10-28. Thirteenth analytic batch. Status: new exact coupled factorization, an all-rank invariant embedding, and a quantitative nearby-branch estimate, awaiting independent review. The exploration entry and twelfth continuation were read in full. No numerical scan or unchanged-proof review was used.

An order-three soft pair has additional structure that an individual row does not detect. At a regular moving spectral zero, its quadratic term vanishes automatically. Its nonzero cubic term has a common quadratic factor, and the complete coupled Bethe ideal is locally equivalent to

\[
(uv)(u,v).
\tag{1}
\]

Thus the zero is not an isolated singularity with a controlled finite multiplicity. It is the meeting of the standard solution with a genuine continuous Bethe branch. This obstruction embeds exactly into every rank with an order-three character and survives hard elimination on the corresponding invariant subspace.

There is a quantitative consequence. On a compact quotient shape, with flavor torsion order at most $T$ and the usual torsion clearance, an order-three eigenvalue with $|\Lambda_\chi|/\sqrt N\le cT^{-12}$ forces a nonstandard continuous-branch point within

\[
\boxed{
C_K T^3\sqrt{\frac{|\Lambda_\chi|}{\sqrt N}}}
\tag{2}
\]

in the full unitary gauge norm. In particular, an eigenvalue small enough to carry quadratic inverse pressure would place the branch well inside the previously constructed hard-elimination patch. This is a structural obstruction to replacing the remaining current by an isolated soft-root packet. It is not an obstruction sequence at the physical prime regulator, nor an estimate of the completed branch current.

## Exact degree-three multiplier

Let $E=\mathbb C/\Lambda$ be a nonsingular elliptic curve, with Weierstrass coordinates

\[
X_u=\wp(u),\qquad Y_u=\wp'(u),\qquad
Y_u^2=P(X_u):=4X_u^3-g_2X_u-g_3.
\]

For a flavor point $\beta$ outside the four-torsion subgroup, put

\[
s=\frac{\wp''(\beta)}{\wp'(\beta)},\qquad
b=\wp'(\beta)-s\wp(\beta),\qquad
B(X)=sX+b.
\tag{3}
\]

The actual balanced multiplier has the exact algebraic expression

\[
\boxed{
R_\beta(u)
=-\frac{Y_u-B(X_u)}{Y_u+B(X_u)}.}
\tag{4}
\]

The numerator is the tangent-line function at $\beta$ and has divisor $2[\beta]+[-2\beta]-3[0]$. The denominator is its counterpart at $-\beta$. Their quotient has the theta multiplier's divisor, and its value at $u=0$ is $-1$, fixing the constant in (4). The numerator and denominator have no common zero on the curve when the multiplier has degree three.

In particular $R$ is a degree-three map to the projective line. Its fibers are intersections with the pencil of lines

\[
Y=k(sX+b).
\tag{5}
\]

Every fiber divisor has Abel sum zero. For $s\ne0$ the pencil center is $(-b/s,0)$; the formulas below also cover $s=0$ directly.

## Actual rank-three equation

For three roots define their cyclic differences

\[
x=u_1-u_2,\qquad y=u_2-u_3,\qquad z=u_3-u_1,
\qquad x+y+z=0.
\tag{6}
\]

The physical multipliers are

\[
A_1=R(x)/R(z),\qquad A_2=R(y)/R(x),\qquad A_3=R(z)/R(y).
\tag{7}
\]

Thus the Bethe equations are exactly $R(x)=R(y)=R(z)$. For a generic fiber of (4), its three points have sum zero, so assigning them to $(x,y,z)$ produces a genuine one-dimensional family of Bethe solutions. This conclusion uses the complete multiplier, not a limit of the eigenvalue formula.

Let $t\ne0$ have order three and write

\[
x=t+a,\qquad y=t+c,\qquad z=t-a-c.
\tag{8}
\]

The letter $c$ is a local difference coordinate, distinct from the flavor-line coefficient $b$ in (3). Put

\[
e=X_t,\quad Y=Y_t,\quad M=6e^2-g_2/2,
\quad B=B(e),\quad D=Y^2-B^2.
\tag{9}
\]

The regularity assumptions are $Y\ne0$ and $D\ne0$. The first always holds at a nonzero order-three point, and the second excludes a flavor zero or pole in the actual multiplier at the standard configuration.

The three points $P_x,P_y,P_z$ are collinear because of (6). Their chord, extended through coincident points, is

\[
Y_u=m(a,c)X_u+n(a,c).
\tag{10}
\]

Both $m$ and $n$ are holomorphic near $(a,c)=(0,0)$. Indeed the divided difference of $X_{t+a}-X_{t+c}$ by $a-c$ is a unit there, since $X'_t=Y\ne0$.

Define the actual common factor

\[
\boxed{C(a,c)=s\,n(a,c)-b\,m(a,c).}
\tag{11}
\]

For any two points on the chord, direct subtraction of (4) gives

\[
R(P_i)-R(P_j)
=\frac{2C(X_i-X_j)}{(Y_i+B_i)(Y_j+B_j)}.
\tag{12}
\]

Consequently the two physical equations $F_i=1-A_i$ factor exactly as

\[
\boxed{(F_1,F_2)=C(a,c)\,(L_1(a,c),L_2(a,c)),}
\tag{13}
\]

where one explicit choice is

\[
L_1=\frac{2(X_x-X_z)}{(Y_x+B_x)(Y_z-B_z)},\qquad
L_2=\frac{2(X_y-X_x)}{(Y_x-B_x)(Y_y+B_y)}.
\tag{14}
\]

At the standard point, $L(0)=0$ and

\[
DL(0)=\frac{2Y}{D}
\begin{pmatrix}2&1\\-1&1\end{pmatrix},\qquad
\det DL(0)=\frac{12Y^2}{D^2}\ne0.
\tag{15}
\]

Thus $L$ is a local biholomorphism. The coupled zero set consists of the standard point $L=0$ together with the actual continuous branch $C=0$. Passing from $F_i$ to the logarithmic Bethe rows multiplies the two components by holomorphic units and preserves this common-factor ideal.

## Flex identity and exact soft jet

Write $K(u)=\partial_u\log R_\beta(u)$, so the additive order-three eigenvalue is $\lambda=3K(t)$ and the convention of the parent spectrum is $\lambda=2\pi i\Lambda_\chi$ after restoring the original differential scale.

The order-three division relation is

\[
M^2=12eY^2.
\tag{16}
\]

It makes $P_t$ a flex. Expanding the chord near $t$ gives the exact second-order terms

\[
m(a,c)=\frac MY+2Y(a^2+ac+c^2)+O((|a|+|c|)^3),
\]
\[
n(a,c)=Y-\frac{Me}{Y}
-2eY(a^2+ac+c^2)+O((|a|+|c|)^3).
\tag{17}
\]

There is no linear term. In particular, for every flavor, not only at a spectral zero,

\[
\boxed{
C(a,c)=\mu-2YB(a^2+ac+c^2)+O((|s|+|b|)(|a|+|c|)^3),}
\]
\[
\boxed{
\mu=C(0)=-\frac{D K(t)}{2Y}=-\frac{D\lambda}{6Y}.}
\tag{18}
\]

At a regular zero $K(t)=0$, the quadratic coefficient in $C$ is nonzero. Indeed $K(t)=0$ is equivalent to $MB-sY^2=0$. If also $B=0$, then $s=0$ and then $b=0$, which would make (4) constant. Thus $B\ne0$. The quadratic form $a^2+ac+c^2$ is nondegenerate over the complex numbers.

The holomorphic Morse lemma, followed by an invertible analytic row operation using (15), now proves the exact ideal equivalence

\[
\boxed{(F_1,F_2)\simeq(uv)(u,v)\qquad\text{when }K(t)=0.}
\tag{19}
\]

In a regular analytic family through this point, the absence of a linear term in (18) allows the parametric version

\[
(F_1,F_2)\simeq(\mu+uv)(u,v),
\tag{20}
\]

with $\mu=C(0)$ retained as an analytic function of the external parameters. This is an equivalence of local ideals under analytic coordinate and equation changes; it does not require $\mu$ itself to be a coordinate, does not preserve independent constant auxiliary targets, and does not identify an original residue cycle.

The cancellation in the character jet can also be seen directly. Set

\[
\mathcal N(X)=s(2X^3+g_2X/2+g_3)+b(6X^2-g_2/2),
\]
\[
K(u)=\frac{2\mathcal N(X_u)}{P(X_u)-(sX_u+b)^2}.
\tag{21}
\]

The polynomial identity

\[
M\mathcal N'(e)-12e\mathcal N(e)
=s(12e^4-6g_2e^2-12g_3e-g_2^2/4)
\tag{22}
\]

vanishes at every nonzero order-three point. Hence at a regular spectral zero, $K'(t)=0$. The geometric argument above includes exceptional presentations where division by $M$ in this identity would be unavailable. At that zero,

\[
\boxed{K''(t)=\frac{24Y^2B}{D}\ne0.}
\tag{23}
\]

For $\zeta=e^{2\pi i/3}$, the exact quadratic character coefficient is

\[
T_\chi=3(\zeta-\zeta^2)K'(t)=0.
\]

The first nonzero two-variable logarithmic jet is cubic, with the common factor $a^2+ac+c^2$. A nonzero value of (23) therefore does not produce an isolated leading homogeneous map or a zero-free full soft boundary. This is the specific failure of a proposed nonlinear anchor, rather than a generic example with an inserted small coefficient.

## Explicit regular nontorsion example

The curve and flavor point used in the earlier [nontorsion spectral-zero example](kronecker-standard-spectrum.md) make every coefficient above explicit:

\[
\mathcal E:\ y^2+3xy-3y=x^3,\qquad
t=(0,0),\qquad \beta=(3,3).
\tag{24}
\]

Here $t$ has order three and $\beta$ has infinite order. In the coordinates
$X=x+3/4$, $Y=2y+3x-3$,

\[
g_2=99/4,\quad g_3=-207/8,\qquad
e=3/4,\quad Y_t=-3,
\]
\[
X_\beta=15/4,\quad Y_\beta=12,\qquad
s=6,\quad b=-21/2,\quad B=-6,\quad D=-27.
\tag{25}
\]

The full multiplier and its derivatives satisfy

\[
R(t)=1/3,\qquad K(t)=K'(t)=0,
\qquad K''(t)=48,
\qquad R'''(t)=16.
\tag{26}
\]

Thus the actual cleared Bethe map begins as

\[
\boxed{
(F_1,F_2)
=-8(a^2+ac+c^2)(2a+c,c-a)+O((|a|+|c|)^4).}
\tag{27}
\]

The common factor is exact, not only a cubic artifact: (13) holds throughout the regular chart. Its expansion is

\[
C(a,c)=\mu-36(a^2+ac+c^2)+O((|a|+|c|)^3),
\qquad
\left.\frac{d\mu}{d\beta}\right|_{\beta=(3,3)}=54.
\tag{28}
\]

The polynomial identity (22), the rational values in (25)–(27), and the cubic factorization were checked exactly with SymPy via `uv run`; no numerical parameter scan was performed. The example is an auxiliary compact elliptic curve and a nontorsion flavor point. It is not a zero at the physical prime regulator, whose standard eigenvalues remain nonzero by the inherited arithmetic theorem.

## Exact all-rank embedding

Let $H$ have an order-three character $\chi$, and put $K_\chi=\ker\chi$, of order $M=N/3$. Pass to the intermediate torus

\[
E_0=E_\tau/K_\chi.
\tag{29}
\]

The three cosets of $K_\chi$ form the order-three group on $E_0$. Move all roots in coset $j$ by the same displacement $x_j$, with $x_0+x_1+x_2=0$. This is the exact two-dimensional character subspace spanned by $\chi$ and $\chi^{-1}$.

For a row in one coset, every within-coset pair difference stays fixed. Its within-coset multiplier product is one. The complete quotient norm of the multiplier turns each product over either other coset into $R_\beta$ on $E_0$, with the original differential retained. Thus the actual rank-$N$ equations on this subspace are exactly (7), on the intermediate torus.

The full logarithmic Bethe map sends this two-dimensional subspace into itself. Every output character outside $\langle\chi\rangle$ vanishes identically on it. If $\chi,\chi^{-1}$ are the only soft characters, the unique hard-elimination graph is exactly $h=0$ on this subspace. If additional soft characters occur, they remain zero along the same embedded branch, while every hard equation still vanishes there. The continuous branch in (13) is therefore a branch of the full rank-$N$ Bethe system, not a frozen-row construction.

When $E_\tau/H$ has compact reduced shape, the degree-three cover $E_0$ also belongs to a fixed compact family. Its period scale satisfies $|\omega_0|\asymp_K N^{-1/2}$. The two-dimensional gauge norm obtained by moving $M$ roots in each coset is comparable to the normalized coordinate norm on $E_0$, since $\sqrt M|\omega_0|\asymp_K1$.

## Quantitative nearby branch

Work on the compact family of intermediate curves just described. Suppose the normalized flavor has order dividing $T$, retains a prime part that excludes the fixed low torsion divisors, and has normalized distance at least $c_K/T$ from those divisors. These are the actual conditions supplied by the physical prime regulator, with $T=144Q$, and by any compatible modified torsion regulator.

The theta-product bounds and the existing normalized row-jet anchor imply

\[
|s|\le C_KT,\qquad |b|\le C_KT^3,
\qquad\max(|s|,|b|)\ge c_K.
\tag{30}
\]

For the last bound use $B_1=s$ and $B_3=6b+s^3/2$ in the first-or-third-jet theorem. The nonzero order-three point has $|Y|\ge c_K$, while $|e|$ and $|M|$ are uniformly bounded. Consequently $|D|\le C_KT^6$ and

\[
|\mu|\le C_KT^6|K(t)|.
\tag{31}
\]

The identity $MB-sY^2=DK(t)/2$ also gives

\[
\max(|s|,|b|)\le C_K|B|+C_KT^6|K(t)|.
\]

Therefore $|K(t)|\le c_KT^{-6}$ forces $|B|\ge c_K$, making the quadratic coefficient in (18) bounded away from zero. The chord functions have bounded derivatives on a fixed compact chart, so the third-order remainder in (18) is bounded by $C_KT^3(|a|+|c|)^3$.

If

\[
|K(t)|\le c_KT^{-12},
\tag{32}
\]

then $|\mu|\le c'_KT^{-6}$. Restrict to $c=0$ and take a circle of radius $2\sqrt{|\mu|/|2YB|}$. The quadratic part of $C(a,0)$ has exactly two zeros inside, and its boundary modulus dominates the cubic remainder by (31)–(32). Rouché's theorem gives a nonstandard solution of $C=0$ with

\[
|a|\le C_K\sqrt{|\mu|}
\le C_KT^3\sqrt{|K(t)|}.
\tag{33}
\]

When $\mu=0$ the node passes through the standard point, as already proved. When $\mu\ne0$, the two points obtained on this slice lie on the genuine continuous branch and are distinct from the standard point.

Restoring the original character eigenvalue gives
$3K(t)=2\pi i\omega_0\Lambda_\chi$. Since the full unitary gauge norm on the invariant subspace is comparable to $|a|$, (33) proves (2), provided $|\Lambda_\chi|/\sqrt N\le c_KT^{-12}$ after adjusting constants.

For comparison, the compact hard-elimination patch has radius

\[
r_N=c_KT^{-2}N^{-3/2}
\exp[-C_K\{T^2+T\log(NT+e)\}].
\tag{34}
\]

A sufficient condition for the continuous branch to enter that patch is

\[
\frac{|\Lambda_\chi|}{\sqrt N}
\le c_K T^{-6}r_N^2.
\tag{35}
\]

Every order-three eigenvalue with $|\Lambda_\chi|\le e^{-cN^2}$ eventually satisfies (35) when $T$ grows only polylogarithmically. A full-pressure failure cannot then be analyzed as an isolated standard root with no nearby continuous component.

## Boundary implication and remaining scope

At $\mu=0$, the soft zero set contains the two branches $uv=0$, so no sufficiently small full neighborhood has an isolated zero group separated from its boundary. Near this parameter, the branch $\mu+uv=0$ enters every fixed neighborhood once $|\mu|$ is small enough. A complete residue construction must retain its branch tubes, target-transport caps, and inherited incidence. The nonzero cubic coefficient in (23) does not supply the missing target-free boundary gap.

Even the ideal normal form (20) does not automatically control constant-target transport. For the model equations $(\mu+uv)(u,v)=\eta$, the target $\eta=(\varepsilon,0)$ has the root $(u,v)=(\varepsilon/\mu,0)$. Thus a full independent target disk cannot keep this root in a fixed chart at cost independent of $\mu$. This is consistent with the exact common-factor geometry; it is not used as a replacement for the actual transported physical current.

The existence and relevance of continuous nonstandard Bethe components at finite rank are part of the established baseline, for example [González Lezcano–Hong–Liu–Pando Zayas, arXiv:2101.12233](https://arxiv.org/abs/2101.12233). The new statements here are the order-three flex cancellation, the exact factorization (13), its invariant all-rank embedding, and the quantitative branch distance (2).

These results do not estimate the completed continuous-branch contribution, prove a bad physical-regulator sequence, or contradict qualitative standard isolation. They explain precisely why the frozen-row cubic and a nonzero coupled cubic norm cannot finish the complete soft residue problem. A regulator separation argument can instead prevent this close encounter; such a choice is handled by the separate regulator route.
