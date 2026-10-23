# Source-uniform reduction by an exact regular relation

Date: 2026-10-23. An exact regular scalar relation gives a functorial comparison for every physical source, without adding source factors. Applied after the zero-mode quantum-plane contraction, this produces an all-rank family of positive-loop reductions from determinants. The batch-35 secondary relation also remains regular after that contraction in rank two. These are absolute-coefficient bounds, not positivity theorems: their improvement factors do not remove the remaining quadratic-in-rank chain growth. The new deductions await separate review.

## Functorial comparison

Let $A$ be a graded-commutative differential algebra, and let $M$ be a differential $A$-module. Assume that every fixed internal tridegree is finite dimensional. Suppose

$$
\alpha\in A^{-1},\qquad z=d\alpha\in A^0,
\qquad \operatorname{wt}(\alpha)=\operatorname{wt}(z)=w,
\tag{1}
$$

and multiplication by $z$ is injective on each chain module of $M$. All weights below are internal weights; multiplication in (1) preserves the total weight after the indicated shifts.

Adjoin a Koszul variable $\epsilon$ of cochain degree $-1$, internal weight $w$, and differential $d\epsilon=z$. The augmentation

$$
K(z;M)=M\otimes\Lambda(\epsilon)\longrightarrow M/zM
\tag{2}
$$

is a quasi-isomorphism by the assumed termwise injectivity. The change of variable

$$
\eta=\epsilon-\alpha
\tag{3}
$$

has $d\eta=0$ and is an invertible triangular map. Consequently

$$
H^n(M/zM)\cong H^n(M)\oplus H^{n+1}(M)(-w).
\tag{4}
$$

This is natural in differential-module maps. If $M$ carries physical source labels or source-permutation actions, the construction preserves them. It uses multiplication by an element of the vacuum algebra and does not change the number of source factors.

Write $B_M$ for the unsigned series of cohomology dimensions and $U_M$ for the unsigned series of chain dimensions, with cochain degree summed out. Then

$$
(1+w)B_M=B_{M/zM}\le U_{M/zM}=(1-w)U_M
\tag{5}
$$

coefficientwise. The rightmost expression is coefficientwise nonnegative because it is the Hilbert series of an actual quotient. If $W$ is the positive numerical value of $w$, and the chain series converges, (5) gives

$$
\boxed{\quad
\|\chi M\|_{Q,U,H}\le B_M(Q,U,H)
\le\frac{1-W}{1+W}\,U_M(Q,U,H).
\quad}
\tag{6}
$$

The rational factor in (6) is an inequality after positive evaluation. Dividing a coefficientwise inequality by $1+w$ is not a positivity-preserving operation, so (5) should not be restated as that coefficientwise division.

For a termwise regular sequence $z_1,\ldots,z_s$ with invariant odd primitives $\alpha_i$, the same argument uses $\epsilon_i-\alpha_i$ and gives products of the factors in (5) and (6). Odd multiplication operators anticommute in a graded-commutative algebra. Individual regularity of several relations does not establish this simultaneous regular-sequence hypothesis.

## Physical source and zero-mode contraction

Use the [skew-current complex](ward-native-skew-current-complex-31.md), with

$$
F(t)=X(t)Y(at)-\kappa Y(t)X(bt),\qquad d_K\Theta(t)=F(t).
\tag{7}
$$

The positive current group is $SL_N[[t]]_1$, and the endpoints of $X,Y,\Theta$ have speeds $a,b,ab$, respectively. The source is the graded dual of the free-current module

$$
E_r=\mathbb C[z_1,\ldots,z_r,w_1,\ldots,w_r]
\otimes V^{\otimes r}\otimes(V^*)^{\otimes r}.
\tag{8}
$$

The invariant cochain complex $C_{N,r}$ has Euler series $\mathcal F_{N,r}=\mathcal S_{N,r}/(1-h)^{2r}$. It is a differential module over the invariant vacuum cochain algebra for every $r$.

Choose $\kappa$ not a root of unity. Put

$$
R_{N,\kappa}=\mathbb C[X_0,Y_0]/(X_0Y_0-\kappa Y_0X_0).
\tag{9}
$$

The $N^2$ zero-mode equations are a regular sequence. Indeed, every irreducible component has dimension $N^2$, by [Chen–Lu, Theorem 1.1 and Lemma 9.5](https://arxiv.org/html/1910.02198), so the equations have their full height in a polynomial ring. In particular, $R_{N,\kappa}$ is Cohen–Macaulay and has no embedded associated primes. Reducedness is unnecessary here.

There is a source-preserving quasi-isomorphism obtained by setting

$$
\Theta_0=0,\qquad F_0=0.
\tag{10}
$$

One way to justify its compatibility with the full differential is to order positive-mode generators mode by mode, with $c_n$ first, then $X_n,Y_n$, then $\Theta_n$. Their differentials use earlier generators and the zero-mode differential algebra. Thus these are successive free differential extensions of the zero-mode Koszul resolution. The graded-dual source has the analogous filtration by source polynomial degree: a positive current lowers that degree. The zero-mode quasi-isomorphism therefore survives extension and the source filtration. Constant $GL_N$ invariants are exact in each finite graded piece.

Denote the resulting complex by $\overline C_{N,r}$. Its underlying module before invariants is

$$
R_{N,\kappa}[X_n,Y_n:n\ge1]
\otimes\Lambda(\Theta_n,c_n:n\ge1)\otimes E_r^\vee.
\tag{11}
$$

An invariant polynomial regular on the first factor of (11) is regular on every chain module, for every $r$, both before and after taking constant-group invariants. This supplies the source-uniform hypothesis in (1).

## Determinant relation in every rank

Set

$$
A(t)=X(t)Y(at),\qquad B(t)=\kappa Y(t)X(bt),
\qquad D_X(t)=\det X(t),\quad D_Y(t)=\det Y(t).
$$

Define the invariant even series

$$
Z(t)=\det A(t)-\det B(t)
=D_X(t)D_Y(at)-\kappa^N D_Y(t)D_X(bt).
\tag{12}
$$

It has the explicit polynomial odd primitive

$$
\beta(t)=\int_0^1
\operatorname{tr}\!\left(
\operatorname{adj}(B(t)+sF(t))\,\Theta(t)
\right)\,ds.
\tag{13}
$$

The integral means coefficientwise integration of a polynomial in $s$ over characteristic zero. Since $d_K\Theta=F$ and $d_KA=d_KB=0$, determinant differentiation gives

$$
d_K\beta(t)=\det(B+F)-\det B=Z(t).
\tag{14}
$$

Both $B+sF$ and $\Theta$ have the same endpoints $t,abt$. Under an ordinary formal gauge transformation they transform by $g(t)$ on the left and $g(abt)^{-1}$ on the right. The determinant polarization in (13) is invariant because both endpoint determinants are one for positive special-linear currents. Constant $GL_N$ also preserves it, since its two endpoint matrices coincide. Hence $d_{\rm cur}\beta=0$, and (14) is an identity for the full differential. No speed factor is omitted: $F=A-B$ in (7) is exactly the difference used in (13).

Write $Z_m=[t^m]Z(t)$ and $\beta_m=[t^m]\beta(t)$. Their common weight is

$$
w_m=q^Nu^Nh^m.
\tag{15}
$$

The following individual regularity statement holds on the zero-mode quotient:

> For $a=2$, $b=3$, $\kappa=5$, every $Z_m$ with $m\ge N$ is a nonzerodivisor on $R_{N,5}[X_n,Y_n:n\ge1]$.

Here is a componentwise proof. The quantum-plane components are closures of direct sums of the blocks $\mathscr D_{\kappa,i}$ and $\mathscr N_{\kappa,i}$. A generic block of the first kind has $X_0$ invertible; a generic block of the second kind has $Y_0$ invertible. Therefore every component contains a dense set on which

$$
\operatorname{rank}X_0+\operatorname{rank}Y_0\ge N.
\tag{16}
$$

This uses the component description in [Chen–Lu, Definition 3.1, Definition 3.2 and Proposition 9.3](https://arxiv.org/html/1910.02198). Put $d_X=N-\operatorname{rank}X_0$ and $d_Y=N-\operatorname{rank}Y_0$. Then $d_X+d_Y\le N$. At least one of $d_X,d_Y$ is positive, because $\kappa^N\ne1$ and the zero-mode determinant relation prevents both matrices from being invertible.

For a fixed singular matrix $M_0$ of rank deficiency $d>0$, independent constant row and column operations put it in the form $\operatorname{diag}(I,0_d)$. Choosing the missing diagonal entries to be positive powers of $t$ realizes

$$
\det M(t)=c\,t^j
\quad\text{for any }j\ge d,\qquad c\ne0,
\tag{17}
$$

while preserving $M(0)=M_0$ after undoing those operations. An invertible $M_0$ can simply be kept constant. If both matrices are singular, choose $i\ge d_X$, $j\ge d_Y$ with $i+j=m$; if one is invertible, use order zero for its determinant and order $m$ for the other. Equation (17) then makes

$$
Z_m=(a^j-\kappa^N b^i)c_Xc_Y\ne0.
\tag{18}
$$

For $(a,b,\kappa)=(2,3,5)$ the coefficient is nonzero for every $i,j\ge0$, by prime factorization. Thus $Z_m$ does not vanish identically on any minimal component. Cohen–Macaulayness of (9), followed by polynomial extension, proves the asserted regularity.

Applying (6) to $\overline C_{N,r}$ and the image of $\beta_m$ gives, for every $N\ge1$, $r\ge0$, and $m\ge N$,

$$
\boxed{\quad
\|\mathcal F_{N,r}\|_{Q,U,H}
\le\frac{1-Q^NU^NH^m}{1+Q^NU^NH^m}\,
U_{\overline C_{N,r}}(Q,U,H).
\quad}
\tag{19}
$$

Each choice of $m$ gives a valid bound. The proof does not allow multiplication of these factors over several $m$: regularity after a preceding determinant quotient has not been established.

## Secondary relation after zero-mode contraction

The [batch-35 exact certificate](ward-native-secondary-fusion-exact-35.json) at $(a,b,\kappa)=(2,3,5)$ gives $d(x-y)=-z$ in rank two, with $z=d_Ky$ of weight $q^2u^2h^2$. Every term of $x$ contains $\Theta_0$, so its image under (10) vanishes. Consequently

$$
d_{\rm cur}\overline y=0,\qquad
d\overline y=\overline z.
\tag{20}
$$

The remaining issue is regularity of $\overline z$, since the zero-mode ring is not a domain. There are five rank-two quantum-plane components. The following table evaluates $z$ on a point of each, using the common higher modes

$$
X_1=\begin{pmatrix}1&2\\3&4\end{pmatrix},\qquad
Y_1=\begin{pmatrix}5&6\\7&8\end{pmatrix},\qquad
X_2=Y_2=0.
\tag{21}
$$

All listed zero modes satisfy $F_0=0$.

| Component | $X_0$ | $Y_0$ | $z$ |
|---|---|---|---:|
| Two $X$ blocks | $\operatorname{diag}(2,7)$ | $0$ | $20739928099/71400$ |
| Two $Y$ blocks | $0$ | $\operatorname{diag}(2,7)$ | $2958773/42$ |
| One block of each kind | $\operatorname{diag}(2,0)$ | $\operatorname{diag}(0,7)$ | $1957785911/17850$ |
| Length-two $X$ string | $\operatorname{diag}(5,1)$ | $E_{12}$ | $101542608961/428400$ |
| Length-two $Y$ string | $E_{12}$ | $\operatorname{diag}(1,5)$ | $40385729/504$ |

These values are obtained directly from the saved 27-term trace expression for $y$: replace every $T_n$ there by

$$
F_n=\sum_{i+j=n}(2^jX_iY_j-5\,3^jY_iX_j)
\tag{22}
$$

and evaluate the traces. This is a new component-regularity calculation; the prior cohomology rank calculation was not rerun.

Every value is nonzero, so $\overline z$ avoids all five minimal primes. The Cohen–Macaulay argument therefore makes it regular on the zero-mode quotient with arbitrary higher jets. Equations (5) and (6) apply to the actual secondary relation for every physical source $r$, with $w=q^2u^2h^2$, after the full matrix zero-mode contraction. This establishes its functorial extension without asserting that the determinant relation and the secondary relation are the same polynomial or can be imposed as a regular pair.

## Size and limitation of the bound

For $0<Q,U,H<1$, forgetting constant-group invariants gives the explicit convergent upper bound

$$
\begin{aligned}
U_{\overline C_{N,r}}(Q,U,H)
\le\mathcal D_{N,r}:={}&
\frac{N^{2r}}{(1-H)^{2r}}
\frac{(1-QU)^{N^2}}{(1-Q)^{N^2}(1-U)^{N^2}}\\
&\times\prod_{n\ge1}
\frac{(1+QUH^n)^{N^2}(1+H^n)^{N^2-1}}
{(1-QH^n)^{N^2}(1-UH^n)^{N^2}}.
\end{aligned}
\tag{23}
$$

The zero-mode factor is the actual Hilbert series of the complete-intersection ring (9); the remaining factors count the positive matter and current modes without signs.

Keeping constant-group invariants gives a sharper bound. First, [the complete rational Schur contraction](ward-native-rational-schur-contraction-30.md) extends to every actual finite-dimensional rational $GL_N$-representation $W$:

$$
\operatorname{Hilb}(R_{N,\kappa}\otimes W)^{GL_N}(Q,U)
\le\mathcal Z_{Q,U}\dim W,
\qquad
\mathcal Z_{Q,U}=\frac1{(Q;Q)_\infty(U;U)_\infty}.
\tag{24}
$$

To see this, decompose $W$ into irreducible rational representations. For an integral dominant highest weight $\lambda$, choose $k\ge\max(0,-\lambda_N)$ and put $\mu=\lambda+(k^N)$. Its character is

$$
\chi_\lambda(Z)=s_\mu(Z)(\det Z)^{-k}
=s_\mu(Z)s_{(k^N)}(Z^{-1}).
$$

The rational Schur theorem applies to this product. The determinant representation has dimension one, and $s_\mu(1^N)=\dim W_\lambda$, so summing the bound over irreducible summands gives (24). A nonzero central character merely makes the corresponding invariant space vanish.

Every fixed graded piece of the positive-mode and source factor in (11) is such an actual representation. In particular, $\Lambda^j\mathfrak{sl}_N$ is an actual representation, so replacing it by exterior powers of $\operatorname{End}V$ is unnecessary. Applying (24) piece by piece and summing nonnegative convergent series yields

$$
\boxed{\quad
U_{\overline C_{N,r}}(Q,U,H)
\le\mathcal E_{N,r}:=
\mathcal Z_{Q,U}\frac{N^{2r}}{(1-H)^{2r}}
\prod_{n\ge1}
\frac{(1+QUH^n)^{N^2}(1+H^n)^{N^2-1}}
{(1-QH^n)^{N^2}(1-UH^n)^{N^2}}.
\quad}
\tag{25}
$$

Thus the zero-mode dimension factor in (23) can be replaced by the rank-independent rational vacuum envelope. No additional factor in $H$ is introduced. Combining (19) with (25) gives the strengthened unconditional estimate

$$
\boxed{\quad
\|\mathcal F_{N,r}\|_{Q,U,H}
\le\frac{1-Q^NU^NH^m}{1+Q^NU^NH^m}\,\mathcal E_{N,r},
\qquad m\ge N.
\quad}
\tag{26}
$$

The actual secondary relation gives the same numerical improvement factor in rank two when $m=N=2$.

At fixed positive fugacities, the logarithm of the determinant improvement with $m\ge N$ is of order $(QUH)^N$. It does not counter the order-$N^2$ logarithm still permitted by the positive-mode product in (25). The comparison retains both cohomological parities, as required by the [batch-32 odd-cohomology obstruction](ward-native-coupled-current-odd-obstruction-32.md). Positivity, a simultaneous family of sufficiently numerous regular exact relations, and a bound at the desired entropy scale remain open.
