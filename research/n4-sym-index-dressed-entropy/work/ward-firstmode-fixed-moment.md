# Degree bound for every fixed first-mode Ward moment

Every fixed factorial moment of the first power-sum mode has its scalar thermal leading term. The proof closes the class of analytic one-cell raising and lowering symbols under contraction, absorbs each Cartan product into the thermal weight, and decreases the number of remaining current pairs. The mark count is fixed throughout; the argument does not supply constants that can be summed over that count. This derivation is new exploration and awaits independent review.

## Statement

Use the convention of [ward-secondmark-degree.md](ward-secondmark-degree.md), and set

$$
p=p_1,\qquad \partial=\partial_{p_1},\qquad
\mathcal M_b(h)=\operatorname{Tr}(h^D p^b\partial^b\mathsf R_\xi),\qquad
\mathcal T=\mathcal M_0,\qquad c(h)=\frac h{1-h}.
$$

For every fixed integer $b\geq0$ and fixed strict radii $\rho,Q,U<1$,

$$
\boxed{
\left\|[h^d]\bigl(\mathcal M_b-b!c(h)^b\mathcal T\bigr)\right\|_{\rho,Q,U}
=o(p(d)).
}
\tag{1}
$$

In particular,

$$
\left\|\operatorname{Tr}_{\Lambda_d}
(p_1^b\partial_{p_1}^b\mathsf R_\xi)\right\|_{\rho,Q,U}
\leq C_b d^{b/2}p(d),
\tag{2}
$$

and, in the same coefficient norm,

$$
\boxed{
\frac{\operatorname{Tr}_{\Lambda_d}
(p_1^b\partial_{p_1}^b\mathsf R_\xi)}{d^{b/2}p(d)}
\longrightarrow
b!\left(\frac{\sqrt6}{\pi}\right)^bR_\infty,
\qquad
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty.
}
\tag{3}
$$

For $b=0$, interpret the normalization in (2) and (3) in the usual way. The constants in this note may depend on $b$ and the strict radii.

## Analytic current class

Put $a=qu$. For a function $f$ analytic near the relevant contents, let $E_f$ multiply a $p_1$ raising edge at content $\chi$ by $f(\chi)$. Likewise, let $F_g$ multiply a $\partial_{p_1}$ lowering edge at content $\chi$ by $g(\chi)$. Thus $E_1=p$ and $F_1=\partial$.

The exact commutator is

$$
\boxed{[F_g,E_f]=C_{fg},\qquad
C_v(\lambda)=\oint v(z)\frac{1-P_\lambda(1/z)}{1-a}\frac{dz}{2\pi iz}.}
\tag{4}
$$

For distinct added and removed cells, the two orders in the commutator carry the same scalar factor $f(\chi)g(\psi)$. Their off-diagonal terms therefore cancel by $[\partial,p]=1$. The diagonal terms give the same weighted corner sum as $[\partial,E_{fg}]$, proving (4). The contour version follows from the one-cell current formula in [ward-secondmark-degree.md](ward-secondmark-degree.md), equation (8). A contour encloses the corner contents of every intermediate partition used in the identity.

Write

$$
V_z(\lambda)=P_\lambda(1/z),\qquad
\zeta(t)=
\frac{(1-t/q)(1-t/u)(1-at)}
{(1-t/a)(1-qt)(1-ut)}.
$$

Adding a cell of content $x$ changes $V_z$ by the exact factor $\zeta(x/z)$. Consequently, moving a product

$$
V_{\mathbf z}=\prod_{j=1}^rV_{z_j}
$$

through a raising or lowering edge introduces products of $\zeta(x/z_j)$ or their inverses. These are analytic for $|x|$ sufficiently smaller than every $|z_j|$, and equal one at $x=0$.

An ordered block with $k$ raising and $k$ lowering currents may have an arbitrary joint analytic scalar symbol in its $2k$ content variables. This convention permits symbols that do not factor into a separate raising part and lowering part. All identities below first hold for polynomial symbols, by multilinearity in the currents. They extend to analytic symbols by absolutely convergent Taylor expansion on a slightly smaller polydisc. For a fixed number of variables, the passage from the supremum on a larger polydisc to its Taylor coefficient norm costs only a fixed factor.

## Thermal inverse with a Cartan product

Let $W=h^D\mathsf R_\xi$, and let $\Pi$ project onto Durfee side at least $L$. In a trace containing an exterior Cartan product $V_{\mathbf z}$, use $WV_{\mathbf z}$ as the thermal weight. Its one-cell ratio is

$$
h\,r(x)Z_{\mathbf z}(x),\qquad
r(x)=\frac{1-\xi x}{1-a\xi x},\qquad
Z_{\mathbf z}(x)=\prod_{j=1}^r\zeta(x/z_j).
\tag{5}
$$

For a raising block $X$ of degree $k$, its complete thermal inverse therefore multiplies its symbol by

$$
G_{k,\mathbf z}(x_1,\ldots,x_k)
=\frac{h^k\prod_{i=1}^k r(x_i)Z_{\mathbf z}(x_i)}
{1-h^k\prod_{i=1}^k r(x_i)Z_{\mathbf z}(x_i)}.
\tag{6}
$$

For a lowering block $Y$ of the same degree, the exact cutoff identity is

$$
\operatorname{Tr}(WV_{\mathbf z}\Pi XY)
=\operatorname{Tr}(WV_{\mathbf z}\Pi[Y,\mathcal A_X^{V_{\mathbf z}}])
-\operatorname{Tr}(WV_{\mathbf z}[\Pi,Y]\mathcal A_X^{V_{\mathbf z}}).
\tag{7}
$$

This is the paired matrix-element proof of equation (13) in [ward-secondmark-degree.md](ward-secondmark-degree.md), with $W$ replaced by $WV_{\mathbf z}$. It avoids commuting the exterior Cartan product through $Y$ as a separate commutator. In particular, it does not leave a term with the original number of pairs.

Only edges touching the high-Durfee support or its fixed-width boundary are needed. On these edges $V_{\mathbf z}$ is nonzero, since $V_z=a+o(1)$ on the contours chosen below. The inverse is defined there by its convergent geometric series. No continuation of a separately meromorphic block is used elsewhere.

## Finite contraction lemma

Fix a pair bound $b$. Choose larger strict parameter radii as in [ward-fixed-mark.md](ward-fixed-mark.md), with a quadratic irrational logarithmic ratio. Let $|h|=e^{-\varepsilon}$ and

$$
L=\lceil\varepsilon^{-1/2}\rceil.
$$

Every intermediate partition in a word with at most $b$ raising and $b$ lowering letters has Durfee side at least $L-2b$ whenever it contributes to the high cutoff or its boundary. Its corner sum satisfies

$$
\Theta_\lambda\leq C_be^{-cL},\qquad
|V_z(\lambda)-a|\leq C_b\Theta_\lambda/|z|.
\tag{8}
$$

The following finite reduction will be used. Start with a normally ordered block of at most $b$ raising and lowering currents, a joint analytic symbol, and a bounded number of exterior Cartan factors. Apply (7), normal-order its commutator using (4), move the resulting Cartan factors to the left, and repeat on each residual paired block. This process terminates after at most $b$ contractions along every branch, and gives diagonal contour integrals plus fixed-width cutoff terms.

Here is why the reduction closes.

* In the commutator of a lowering block and a raising block, the branch containing no contraction is the opposite normally ordered product. It cancels exactly. Every surviving branch contracts at least one pair by (4).
* Moving the new Cartan factors to the left changes the residual joint symbol only by rational exchange factors $\zeta$ or $\zeta^{-1}$. It does not add a current pair. In particular, a Cartan factor passing a lowering current changes its analytic lowering symbol; it need not be expanded as a new commutator.
* After each contraction choose its Cartan contour outside every later content contour. With a sufficiently small constant $\eta_b>0$, a valid hierarchy is

  $$
  s_j=(\eta_b\varepsilon)^{j+1},\qquad 0\leq j\leq b.
  \tag{9}
  $$

  At stage $j$, every residual content contour is at most $s_j$, while each earlier Cartan contour has radius at least $s_{j-1}$. All corner contents are exponentially smaller than $s_b$. Thus (4) is valid, every exchange factor is analytic, and every factor in (6) has modulus bounded away from its thermal pole:

  $$
  \left|h^k\prod_i r(x_i)Z_{\mathbf z}(x_i)\right|
  \leq e^{-k\varepsilon/2}.
  \tag{10}
  $$

* Consequently (6) costs at most $C_b\varepsilon^{-1}$. The exchange factors and their inverses have bounded norm on polydiscs with fixed reserve margins. There are finitely many branches, integrals and changes of radius, depending only on $b$. Their complete cost is therefore at most $C_b\varepsilon^{-A_b}$ for some finite $A_b$.

For clarity, the nesting in (9) is indexed by contractions, including contractions performed while normal-ordering one commutator. It is not indexed only by applications of (7). A contraction can always use the next smaller contour because its integrand is analytic between that circle and the finitely many enclosed corner contents; the existing exchange poles lie outside it. Polynomial approximation justifies this assertion for general analytic joint symbols without choosing a basis of separate Pieri paths.

Suppose now that the initial symbol has strictly positive total scaling degree: after simultaneously replacing all its content variables by $t$ times themselves, it is analytic for $|t|\leq1$ and vanishes at $t=0$. This property is preserved by the finite reduction. The exchange factors have total scaling degree zero, contractions identify one raising and one lowering content, and the thermal factors (6) are analytic in $t$ at zero. Their denominators remain separated from zero by (10).

Replace every final Cartan factor $V_z$ by $a$. Each resulting scalar integrand has no term of total scaling degree zero. Simultaneously rotating all contour variables leaves the product of circles and their logarithmic measures unchanged. Averaging this rotation extracts precisely the absent degree-zero term. Hence every such scalar integral is zero.

At least one factor $V_z-a$ consequently remains in the difference between the actual diagonal integral and its scalar replacement. By (8) and (9), the entire active diagonal contribution is bounded by

$$
\boxed{C_b\varepsilon^{-A_b}\Theta_\lambda.}
\tag{11}
$$

The same reasoning applies to symbols whose initial norm has a polynomial cost in $\varepsilon^{-1}$; that cost is absorbed into $A_b$. All cutoff terms have at most $2b$ off-diagonal letters and scalar decorations with polynomial majorants. The finite-word estimate of [ward-fixed-mark.md](ward-fixed-mark.md) therefore bounds their thermal sum by

$$
C_b\varepsilon^{-A_b}
\exp\!\left[C_b(L+1)\log\frac{L+2}{\varepsilon}\right].
\tag{12}
$$

Both (11) and (12) are pointwise on the selected larger parameter torus. Coefficient extraction is applied only after the full trace is recombined.

## Moment recurrence

For the first application of (7), there is no exterior Cartan factor, and the complete inverse of $p^b$ has the ordered raising symbol

$$
G_b(x_1,\ldots,x_b)
=\frac{h^b\prod_i r(x_i)}{1-h^b\prod_i r(x_i)}.
$$

Split it as

$$
G_b=\frac{h^b}{1-h^b}+G_b^{\mathrm{act}}.
\tag{13}
$$

The active symbol is analytic on the small polydisc used above, has norm bounded by a fixed power of $\varepsilon^{-1}$, and has strictly positive total scaling degree. Applying the finite contraction lemma to the commutator with this active block gives (11).

The scalar part is evaluated exactly using

$$
[\partial^b,p^b]
=\sum_{r=1}^b\binom br^2r!\,p^{b-r}\partial^{b-r}.
$$

After including the original low-Durfee pieces and cutoff terms, this yields

$$
\boxed{
\mathcal M_b
=\frac{h^b}{1-h^b}
\sum_{r=1}^b\binom br^2r!\,\mathcal M_{b-r}
+\mathcal E_b,
}
\tag{14}
$$

where, with $\mathcal Z(H)=\prod_{n\geq1}(1-H^n)^{-1}$,

$$
|\mathcal E_b|
\leq C_b\varepsilon^{-A_b}\mathcal Z(e^{-\varepsilon})e^{-c\varepsilon^{-1/2}}
+C_b\exp\!\left[C_b\varepsilon^{-1/2}\log(2/\varepsilon)\right].
\tag{15}
$$

The bounded interval of larger $\varepsilon$ is immaterial to coefficient asymptotics. All estimates are uniform in the phases of $h,q,u,\xi$ on the chosen tori.

The scalar sequence $B_b=b!c^b$ obeys the same recurrence without $\mathcal E_b$. Indeed,

$$
\sum_{r=1}^b\binom br^2r!(b-r)!c^{b-r}
=b!\bigl[(1+c)^b-c^b\bigr],
$$

and $c=h(1+c)$. Induction on fixed $b$ therefore gives (15), with changed polynomial exponent and constants, for

$$
\mathcal M_b-b!c^b\mathcal T.
\tag{16}
$$

## Coefficient extraction

The full marked traces are holomorphic and absolutely summable in $h$ at every strict radius by [ward-fixed-mark.md](ward-fixed-mark.md). Cauchy extraction on the larger parameter radii consequently transfers the recombined bound (15) to the desired coefficient norm. Put $A_0=\pi^2/6$ and choose $\varepsilon=\sqrt{A_0/d}$. Using

$$
\mathcal Z(e^{-\varepsilon})\leq e^{A_0/\varepsilon},\qquad
p(d)\geq c d^{-1}e^{2\sqrt{A_0d}},
$$

the first term of (15), after $h$-coefficient extraction and division by $p(d)$, is bounded by a polynomial in $d$ times $e^{-c'd^{1/4}}$. The second has logarithm at most $-\sqrt{A_0d}+O_b(d^{1/4}\log(d+2))$. Both vanish. This proves (1).

For $b\geq1$,

$$
[h^k]c^b=\binom{k-1}{b-1}\quad(k\geq b).
$$

The partition-ratio bound gives

$$
\sum_{k=b}^d\binom{k-1}{b-1}p(d-k)
\leq C_b d^{b/2}p(d).
\tag{17}
$$

The scalar trace estimate in [ward-firstmark-degree.md](ward-firstmark-degree.md) replaces $[h^n]\mathcal T$ by $R_\infty p(n)$ with a stretched-exponentially small relative error. Its convolution with the fixed polynomial coefficients of $c^b$ is $o(p(d))$. Finally, the local partition ratio on the scale $k=t\sqrt d$, with the global ratio estimate supplying domination, gives

$$
\frac1{d^{b/2}p(d)}
\sum_{k=b}^d\binom{k-1}{b-1}p(d-k)
\longrightarrow
\frac1{(b-1)!}\int_0^\infty t^{b-1}e^{-\sqrt{A_0}t}\,dt
=A_0^{-b/2}.
$$

Equations (2) and (3) follow.

## Scope

The finite contraction lemma uses analyticity of the one-cell symbols at zero. An unmarked higher mode $p_m$ is not an analytic nonnegative-mode word in $p_1$ currents of total scaling degree zero; its primitive shuffle structure must first be retained or its active conjugation rewritten. The second-mode calculation is a separate step. The contour hierarchy and branch count in this proof are also nonuniform in $b$. Thus (1) establishes every fixed first-mode moment, while a summable multimode estimate $C^{\sum m\gamma_m}\gamma!$ remains open.
