# Finite completed mean fiber

Date: 2026-10-20. At a fixed real Fourier parameter, an actual mixed mean-sector core fiber has an exact representation with one signed reference core of rank $N-3D$ and a polynomial current on $2D$ explicit original-root slots. This polynomial includes the bulk and every partial and maximal capture, retains both endpoint curtains, and has coefficient mass at most $4^D$ before its curtains are expanded. The full physical source, filter, auxiliary kernel, and Fourier phases are unchanged. On a compact external parameter patch where the displayed contour boundaries are clear, the complete identity can be inverted on the original real Fourier line and therefore represents the actual real trace.

This supplies a finite actual fiber to which a further broad-contour completion can be applied. It does not identify that finite relative current with the closed maximal-capture cycles of [broad square completion](double-scalar-broad-square-completion.md). Endpoint pole contacts, the relative boundary of the finite current, and Fourier damping during a subsequent broad deformation remain explicit conditions. No uniform norm for the complete mixed mean current is claimed. The deduction awaits independent review.

The starting current is [closed mean current](double-scalar-closed-mean-current.md), with its actual mixed sector described in [mixed mean projector](double-scalar-sparse-mixed-projector.md). The previously proved [source-retaining residue capacity](double-scalar-source-retaining-residue-capacity.md) is used as an input; its capacity proof is not repeated here.

## Actual fiber at real Fourier parameter

Fix one product component of the terminal $P_D$ current, its auxiliary tuple $X$, and a point $z$ of its actual closed mean-sector boundary. Remove the common mean and put

$$
E=X/z,\qquad h=|E|=D,\qquad n=N-D.
\tag{1}
$$

Every physical original-root coordinate remains on its original central angular interval $I=[-L,L]$. Write

$$
v(x)=e^{2\pi ix},\qquad A=[-L,L]
\tag{2}
$$

with its positive orientation. The real trace is imposed through a real Fourier parameter $\lambda$. Keep the exact Fourier factor $e^{2\pi i\lambda\sum_i x_i}$ on all original-root slots.

Let $K_s$ denote the full pair kernel $\prod_{i<j}Q(z_i/z_j)$, with the original rational $Q$. For the physical symmetric holomorphic source $F=e^{R_N}B_N$, define

$$
\Phi_{n,\lambda}(E)
=\frac1{n!}\int_{A^n}
K_N(v(x),E)F(v(x),E)
e^{2\pi i\lambda\sum_{i=1}^n x_i}\,d^nx.
\tag{3}
$$

All original scalar constants, the auxiliary $1/D!$, the chosen $P_D$ coefficient, the mean measure, and the abelian divisor stay outside (3) exactly as in the original current. No new auxiliary normalization is introduced. An auxiliary-only multiplier already present in the mean-sector integral is also a fixed parameter here.

For $\sigma=\operatorname{sign}\lambda$, choose a fixed height $a>0$ and the endpoint-preserving contour

$$
\begin{aligned}
B_\sigma={}&[-L,-L+i\sigma a]
+[-L+i\sigma a,L+i\sigma a]\\
&+[L+i\sigma a,L].
\end{aligned}
\tag{4}
$$

For $\lambda=0$, either choice is permitted. Both endpoint curtains are part of $B_\sigma$, including their orientations. Hence

$$
\partial B_\sigma=\partial A=[L]-[-L].
\tag{5}
$$

Choose $a=c_a\beta$ with a sufficiently small fixed constant, so that the indicated paths and enclosed rectangles lie in the original source ratio annulus. The source-width cost is proportional to $a$, not to $Da$: every physical coordinate stays in the same fixed strip. Take the central domain small enough that it has no internal scalar pair divisor, as in the residue-capacity note.

Initially restrict the external tuple to a compact parameter patch on which $A$ and the full $B_\sigma$, including its endpoint curtains, avoid every root-external pole. Interior color and node collisions are allowed by grouped continuation. Boundary pole contacts require an inherited joint indentation or a separate local continuation; the algebra below does not remove them.

The one-variable poles of $\prod_{e\in E}Q(v(x)/e)$ in the central domain have total multiplicity at most $2D$. The closed difference

$$
R_\sigma=A-B_\sigma
\tag{6}
$$

is exactly the oriented sum of the physical pole loops in the rectangle between these paths. A lower-half-plane loop has its inherited orientation. The residue-capacity result implies, paired with the full integrand in (3) and any remaining $A$ or $B_\sigma$ variables,

$$
R_\sigma^k=0\qquad(k>2D).
\tag{7}
$$

This includes confluent jets and the coupled physical source. The Fourier exponential is entire and does not change the pole divisor. Equation (7) is a current identity after pairing, not an identity of bare geometric chains.

## Exact finite polynomial

Let $A,B$ be endpoint-compatible contours whose difference $R=A-B$ has capacity at most $q<n$. Put $m=n-q$ and define

$$
\boxed{
\mathcal P_{n,q}(A,B)
=\sum_{j=0}^{q}
(-1)^j\binom qj\frac{m}{m+j}A^{q-j}B^j.
}
\tag{8}
$$

Products have the symmetric polarized interpretation against the full symmetric $n$-variable differential form. Then

$$
\boxed{
\frac{A^n}{n!}
\equiv\frac{B^m}{q!\,m!}\mathcal P_{n,q}(A,B)
}
\tag{9}
$$

as source-retaining currents whenever terms with more than $q$ copies of $R$ vanish.

For a direct proof, use

$$
\mathcal P_{n,q}(A,B)
=m\int_0^1(1-s)^{m-1}
\bigl(A-(1-s)B\bigr)^q\,ds
=m\int_0^1(1-s)^{m-1}(R+sB)^q\,ds.
\tag{10}
$$

The coefficient of $R^kB^{q-k}$, after multiplication by $B^m/(q!m!)$, is

$$
\frac{\binom qk}{q!m!}\,
m\int_0^1s^{q-k}(1-s)^{m-1}\,ds
=\frac1{k!(n-k)!}.
\tag{11}
$$

Thus the right side of (9) is exactly

$$
\sum_{k=0}^{q}\frac{R^kB^{n-k}}{k!(n-k)!},
\tag{12}
$$

the expansion of $(B+R)^n/n!$ with its vanishing terms removed. The $k=0$ term is the bulk; every partial capture and the maximal term have their original normalizations. No residue or source derivative has been estimated separately.

For the actual mean fiber take

$$
q=2D,\qquad m=N-3D,\qquad B=B_\sigma.
\tag{13}
$$

Assume $m\ge2$, as in the intended sparse range. A smaller actual pole count does not change (9). The same $q=2D$ keeps the retained rank and coefficients fixed across node collisions.

## Full exceptional kernel

Expose the $q$ original-root variables in (8), calling them $U=(u_1,\ldots,u_q)$, and keep the other $m$ variables $Y$ on $B_\sigma$. Define the still-signed reference core

$$
\begin{aligned}
\mathcal B_{m,\lambda}(U,E)
={}&\frac1{m!}\int_{B_\sigma^m}
K_m(v(Y))
\prod_{\substack{y\in Y\\ e\in v(U)\sqcup E}}Q(v(y)/e)\\
&\hspace{12mm}\times F(v(Y),v(U),E)
e^{2\pi i\lambda\sum_{y\in Y}y}\,d^mY.
\end{aligned}
\tag{14}
$$

Equation (9) becomes

$$
\boxed{
\Phi_{n,\lambda}(E)
=\frac1{q!}\int_{\mathcal P_{n,q}(A,B_\sigma)}
K_{q+D}(v(U),E)
e^{2\pi i\lambda\sum_{i=1}^q u_i}
\mathcal B_{m,\lambda}(U,E)\,d^qU.
}
\tag{15}
$$

The entire exceptional kernel has $q+D=3D$ physical slots. The pair factors between the two auxiliary orientations have not been divided out or estimated separately. The cross factors in (14), the actual source, the central filter, and all $N$ slots remain. Composite square periods can be encoded by the finite current in (15); no maximal-capture component has been substituted for it.

The normalization $1/(q!m!)$ is the natural one obtained by exposing $q$ original labels against their original $1/n!$. Formula (9) supplies the additional rational coefficients required to reconstruct the unexposed fiber. It introduces no uncanceled $n^q$, and the auxiliary $1/D!$ stays in its original position.

The polynomial coefficient mass is

$$
\sum_{j=0}^q\binom qj\frac{m}{m+j}\le2^q=4^D.
\tag{16}
$$

Expanding each explicit $B_\sigma$ into its horizontal segment and two curtains gives mass at most

$$
\sum_{j=0}^q\binom qj3^j\le4^q=16^D.
\tag{17}
$$

The retained $B_\sigma^m$ stays a signed core and is not expanded for this count. Combining (17) with the normalized $P_D$ mass $2^{2D-1}$ gives at most $2^{6D-1}$ before further phase subdivision or raw transport. These are coefficient bounds, not norms for paths or for the core.

## Endpoint and further transport

Replacing $B_\sigma$ by its horizontal segment alone changes its boundary and invalidates (6), (7), and hence (9). Once (4) is kept intact, its endpoint pieces are already included in every term of the finite polynomial; no separate endpoint residue is to be appended afterward.

The polynomial (8) is generally a relative current, not a closed $q$-cycle. Its original endpoint boundaries remain part of the actual fiber. A convenient closed broad maximal-capture cycle does not by itself represent (8).

There is a precise criterion for a further completion. Let $C$ be one labeled term of the finite current, including its inherited external and mean paths. Suppose a coordinate transport supplies an endpoint chain map $T$, a punctured prism $H$, and its full oriented pole-tube operator $L$, satisfying on $C$ and every boundary face

$$
T-\mathrm{id}=\partial H+H\partial+L.
\tag{18}
$$

The signs of $L$ are fixed by this relation; an outward one-variable sweep has the usual positive residue loops. Applying $\partial$ shows that $L$ is a chain map. Thus $\widehat T=T-L$ is chain-homotopic to the identity. For $p$ such transports put

$$
\widehat T_{\mathrm{tot}}=\widehat T_p\cdots\widehat T_1,
\qquad
\mathcal H=\sum_{i=1}^p
\widehat T_p\cdots\widehat T_{i+1}H_i.
\tag{19}
$$

Then

$$
\boxed{
\widehat T_{\mathrm{tot}}C-C
=\partial(\mathcal HC)+\mathcal H(\partial C).
}
\tag{20}
$$

For a closed holomorphic top form on the punctured source domain this gives

$$
\langle C,\Omega\rangle
=\left\langle
\widehat T_{\mathrm{tot}}C-\mathcal H(\partial C),\Omega
\right\rangle.
\tag{21}
$$

The product $\prod_i(T_i-L_i)$ retains the bulk and all ordered partial and maximal captures. The term $-\mathcal H(\partial C)$ retains the side connectors with their forced signs. Different capture operators need not commute: every later operator acts on the full earlier captured configuration, so composite mixed captures survive.

If $p=O(D)$, every $L_i$ has at most $C(N+D)$ simple divisor-family branches, the finite product term has $O(N+D)$ faces, and each family is crossed a bounded number of times, the coefficient count in (19)–(21) is at most

$$
\exp[O(D\log(N+D))].
\tag{22}
$$

This does not estimate source norms, intersection numbers of an unspecified path, or contact orders. At confluence the prescribed family is kept as one grouped tube with its jets.

Equation (18) must be supplied on every relevant face. It follows from a coherent punctured prism, but not merely from its terminal broad circles. Adjacent auxiliary angular sectors cancel side faces only when they carry matching restrictions of the same prism. An arbitrary measurable multiplier supplies no such chain data: (15) is pointwise in that multiplier, whereas deforming its auxiliary arguments requires additional justification.

## Exact real trace

For a real target $T$, the ordinary coordinate convention is

$$
\frac1{n!}\int_{\substack{x\in I^n\\\sum x_i=T}}
G(x)\,dH_{n-1}(x)
=\sqrt n\int_{\mathbb R}e^{-2\pi i\lambda T}
\left[\frac1{n!}\int_{A^n}
G(x)e^{2\pi i\lambda\sum x_i}\,d^nx\right]d\lambda.
\tag{23}
$$

The original transported convention may insert fixed factors of $2\pi$ or the line phase; they are identical on both sides of (15).

At each fixed admissible external tuple and positive regulator, real-line inversion of (15) is justified directly. Every point of $A$ or $B_\sigma$ satisfies $\sigma\operatorname{Im}x\ge0$, so

$$
|e^{2\pi i\lambda x}|\le1.
\tag{24}
$$

The non-Fourier integrand and its derivatives are bounded near the compact product paths. Integration by parts once in every variable along its complete $A$ or $B_\sigma$ path gives $C_{N,E,\delta}(1+|\lambda|)^{-n}$. The joins between each horizontal segment and its curtains cancel in this operation. Applied to (14), the same argument gives $C_{N,E,\delta}(1+|\lambda|)^{-m}$ uniformly on compact raw paths. Since $m\ge2$, this is integrable. These constants can be very large and deteriorate at boundary contacts: this proves exact inversion, not the desired uniform estimate.

Consequently the $\lambda>0$ and $\lambda<0$ versions of (15), with their respective $B_\sigma$, reconstruct the original real trace on each guarded external patch. The raw Fourier factor stays inside the real-line operation. No complex value is substituted into $T$, and no continued Fourier parameter is used. The original high-degree central filter remains the same holomorphic insertion on every term.

## Uniform norm requirement

A prospective bound must control the signed core (14) and the complete finite relative current (8), retaining the full exceptional kernel. The fixed source annulus permits $a=O(\beta)$ independently of $D$ if its spare width is kept. A common horizontal shift of every retained slot leaves their mutual ratios unchanged. At the full ratio-dependent source level its displacement therefore involves only retained-to-exceptional interactions. A rank-sized cost inferred from an isolated Chern–Simons Gaussian is not a bound for that complete source: its common-mode factors and original quadratic source must stay paired.

Mixed branches with endpoint curtains need additional control. The high-Fourier-parameter estimate in [Geronimus, equation (26)](squashed-geronimus.md) has horizontal damping, one inverse Fourier power per curtain, and a Gaussian endpoint penalty. It is a model for (14) only after the actual boundary pole margins and full physical source majorant have been checked. Source holomorphy on a ratio annulus alone is not the signed-core norm theorem.

There is a further restriction on broad normal cycles. A temperature-width loop enclosing a node only scalar-regulator distance above the real interval generally enters the opposite Fourier half-plane. Its raw exponential can then grow like $e^{Cq\beta|\lambda|}$. The all-curtain branch of (14) has only polynomial Fourier decay, so its endpoint estimate does not automatically absorb that growth, even when $m\gg q$. The full further completion and its Fourier phases must remain together, or an exact trace-preserving common-mode construction or another cancellation must be supplied before using a broad-cycle norm.

Equation (15) supplies the actual finite bulk/partial/maximal fiber and controlled algebraic coefficients. Equations (18)–(21) give its complete relative-chain transport bookkeeping. The remaining requirements are a geometric broad completion satisfying those identities and the physical signed-core estimate on its actual boundary; neither follows from the bound of the maximal-square cycle alone.
