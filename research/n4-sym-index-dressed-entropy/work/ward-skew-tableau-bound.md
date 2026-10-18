# Skew Macdonald tableau bound at bounded Durfee side

For an outer diagram of Durfee side at most $r$, every tableau weight in an $r$-variable skew Macdonald polynomial has a bound of the form $\exp(C_*(r+1)^4)(d+1)^{O(r^2)}$ on a fixed auxiliary Diophantine torus. The estimate is uniform in the number of added boxes. It also bounds the coefficient norm after counting tableaux. The south parameter monomial cancels in each $P$-branching factor; for $Q$ it telescopes to one explicit endpoint factor, whose exponent is at most the added degree, rather than $r$ times that degree.

This derivation is by Lacia, in the `pbw_cone` exploration, on 2026-10-18. It is new exploration and has not undergone independent review. It bounds the skew polynomial and its tableau weights; it does not bound the finite-variable coefficient-extraction functional in the super-projector formula.

## Statement

Fix $Q=e^{-\alpha},U=e^{-\beta}$ with $\alpha,\beta>0$, and assume

$$
|m\alpha-k\beta|\geq\frac{c_0}{m+k}
\qquad(m,k\in\mathbb Z_{\geq0},\ m+k>0)
\tag{1}
$$

for a fixed $c_0>0$. Parameters range over the full torus $|q|=Q$, $|u|=U$. Constants denoted by $C_*,c_*>0$ may depend on this torus and $c_0$, but never on the diagram, its size, the tableau, or $r$.

Let $r\geq1$, let $\kappa\subseteq\lambda$ with $\lambda_{r+1}\leq r$, and put

$$
d=|\lambda|,\qquad n=|\lambda|-|\kappa|,
\qquad c=(qu)^{-1}.
$$

For any $\rho\subseteq\lambda$, define its south size relative to this fixed $r$-frame by

$$
s_r(\rho)=\sum_{i>r}\rho_i,
\qquad
\bar b_\rho=c^{-s_r(\rho)}b_\rho(q,u^{-1}).
\tag{2}
$$

The fixed frame is useful when $\kappa$ has smaller Durfee side than $\lambda$. Set $\Delta s=s_r(\lambda)-s_r(\kappa)$ and

$$
\overline Q_{\lambda/\kappa}
=c^{-\Delta s}Q_{\lambda/\kappa}(\,\cdot\,;q,u^{-1}).
\tag{3}
$$

Let $T$ be any semistandard skew tableau of shape $\lambda/\kappa$ with letters in $\{1,\ldots,r\}$. Write $\psi_T$ for its $P$-weight, $\varphi_T$ for its $Q$-weight, and $\bar\varphi_T=c^{-\Delta s}\varphi_T$. Then

$$
\boxed{
\begin{aligned}
\max\{|\psi_T|,|\psi_T|^{-1}\}
&\leq \exp\bigl(C_*(r+1)^4\bigr)(d+1)^{2r^2},\\
\max\{|\bar\varphi_T|,|\bar\varphi_T|^{-1}\}
&\leq \exp\bigl(C_*(r+1)^4\bigr)(d+1)^{4r^2}.
\end{aligned}
}
\tag{4}
$$

All factors are nonzero on this torus. For the ordinary monomial coefficient norm

$$
\|F\|_R=\sum_\gamma|[x^\gamma]F|R^{|\gamma|},
\qquad R>0,
$$

the tableau count gives

$$
\boxed{
\begin{aligned}
\|P_{\lambda/\kappa}(x_1,\ldots,x_r;q,u^{-1})\|_R
&\leq \exp\bigl(C_*(r+1)^4\bigr)(d+1)^{3r^2}R^n,\\
\|\overline Q_{\lambda/\kappa}(x_1,\ldots,x_r)\|_R
&\leq \exp\bigl(C_*(r+1)^4\bigr)(d+1)^{5r^2}R^n.
\end{aligned}
}
\tag{5}
$$

If no such tableau exists, both polynomials in (5) are zero. For every tableau that does exist,

$$
0\leq\Delta s\leq\min(n,r^2).
\tag{6}
$$

Thus restoring the uncentered $Q$ costs exactly $|c|^{\Delta s}$, which is at most $(QU)^{-n}$ and also at most $(QU)^{-r^2}$. There is no factor with exponent $rn$. In particular, at unit variable radius the centered bounds have no additional exponential in $n$.

## Branching formula

The source is [Macdonald, *A new class of symmetric functions*, equations (4.9)–(4.12) and (5.9)–(5.13)](https://www.mat.univie.ac.at/~slc/opapers/s20macdonald.pdf). The tableau expansion and the equivalent finite Pieri formulas are also given in [Borodin–Corwin, Section 2.1.6–2.1.7, equations (2.11), (2.13), and (2.15)](https://arxiv.org/pdf/1111.4408).

For a cell with arm $a$ and leg $l$, abbreviate

$$
b(a,l)=\frac{1-q^a u^{-l-1}}{1-q^{a+1}u^{-l}}.
\tag{7}
$$

For a horizontal strip $\tau/\sigma$, let $R$ and $C$ be the unions of its occupied rows and columns. The one-variable $P$-coefficient is

$$
\psi_{\tau/\sigma}
=\prod_{v\in R\setminus C}
\frac{b_\sigma(v)}{b_\tau(v)}.
\tag{8}
$$

Only old cells $v\in\sigma$ occur: each new cell belongs to $C$. At a contributing old cell the leg is unchanged, while the arm increases. A tableau is a chain

$$
\kappa=\lambda^{(0)}\subseteq\lambda^{(1)}
\subseteq\cdots\subseteq\lambda^{(r)}=\lambda
\tag{9}
$$

of horizontal strips, including empty strips, and $\psi_T$ is the product of (8) over this chain. The exact relation between the two skew normalizations gives

$$
\varphi_T=\frac{b_\lambda}{b_\kappa}\psi_T,
\qquad
\bar\varphi_T=\frac{\bar b_\lambda}{\bar b_\kappa}\psi_T.
\tag{10}
$$

## Normalized segment estimate

For nonnegative integers $m,k$ with $m+k>0$, put

$$
M(m,k)=\max\{1,Q^mU^{-k}\},
\qquad
F(m,k)=\frac{|1-q^m u^{-k}|}{M(m,k)}.
$$

Writing $\delta=m\alpha-k\beta$ shows

$$
1-e^{-|\delta|}\leq F(m,k)\leq1+e^{-|\delta|}.
\tag{11}
$$

For a fixed $k$, the numbers $m\alpha-k\beta$ form an arithmetic progression. The integer nearest to $k\beta/\alpha$ gives the only potentially small factor; by (1) its size in (11) is at least $c_* /(k+1)$. All other distances are bounded below by $\alpha/2$ and increase with step $\alpha$ away from the nearest integer. The corresponding two geometric products therefore have positive lower bounds and finite upper bounds independent of $k$. Consequently every finite segment satisfies

$$
\frac{c_*}{k+1}
\leq\prod_{m=A}^{A+L-1}F(m,k)
\leq C_*,
\tag{12}
$$

with the factor $(m,k)=(0,0)$ omitted if present. For $k=0$, the remaining product starts at $m\geq1$ and is controlled directly by the usual convergent $q$-products.

The adjacent parameter ratio in $b(a,l)$ has a stronger bound than two independent raw Pochhammer segments. Indeed

$$
1\leq\frac{M(a,l+1)}{M(a+1,l)}\leq(QU)^{-1},
\tag{13}
$$

and this ratio is exactly one once $a\alpha\geq(l+1)\beta$. There are at most $C_*(l+1)$ nontrivial ratios in a segment of consecutive $a$ values. Combining (12) and (13) proves

$$
\boxed{
H_{A,L,l}:=\prod_{a=A}^{A+L-1}b(a,l)
\quad\Longrightarrow\quad
\max\{|H_{A,L,l}|,|H_{A,L,l}|^{-1}\}
\leq\exp\bigl(C_*(l+1)\bigr).
}
\tag{14}
$$

The estimate is uniform in the segment location and length. It also holds after exchanging $q,Q,\alpha$ with $u,U,\beta$. Taking $L=1$ in the underlying argument gives the useful pointwise bound

$$
\max\{|b(a,l)|,|b(a,l)|^{-1}\}\leq C_*(l+1),
\tag{15}
$$

uniformly over $a\geq0$. The normalized factors in this case can be small only when $a=O_*(l+1)$, so (1) has a denominator of size $O_*(l+1)$.

## East contribution

Use the fixed regions $i,j\leq r$ for the core, $i\leq r<j$ for the east, and $j\leq r<i$ for the south. Every intermediate shape in (9) lies in these regions, because $\lambda_{r+1}\leq r$.

Fix one strip $\tau/\sigma$ and an active row $i\leq r$. On its old east cells, $l_\sigma(i,j)\leq r-1$ and the leg is piecewise constant in $j$ with at most $r$ blocks. The occupied east columns of the strip are a union of at most $r$ intervals: only its top $r$ rows can add east cells. Removing those intervals and splitting at the leg changes leaves at most $C r$ consecutive segments.

On such a segment the arm in $\sigma$ runs through consecutive integers, and the arm in $\tau$ differs by the fixed row increment $\tau_i-\sigma_i$. Its contribution to (8) is a quotient of two products from (14), so it and its inverse cost at most $\exp(C_*(r+1))$. There are at most $r$ active top rows and $r$ strips. The entire east contribution and its inverse are therefore bounded by

$$
\exp\bigl(C_*(r+1)^4\bigr).
\tag{16}
$$

## South contribution and exact monomial

For the exchanged parameters, write

$$
b^\vee(l,a)
=\frac{1-u^lq^{-a-1}}{1-u^{l+1}q^{-a}}.
$$

There is an exact identity

$$
\boxed{\quad b(a,l)=\frac{c}{b^\vee(l,a)}.\quad}
\tag{17}
$$

At any contributing south cell in (8), both the old and new arm are at most $r-1$. Applying (17) to numerator and denominator cancels $c$ exactly at that cell. The exchanged version of (15) bounds the resulting ratio and its inverse by $C_*(r+1)^2$, uniformly in its possibly long leg.

A horizontal strip activates at most $r$ south rows, because every such row receives a box in one of the first $r$ columns, and these columns are distinct within a horizontal strip. Each active south row contains at most $r$ old cells. Across $r$ strips there are therefore at most $r^3$ south-cell factors. The full south contribution and its inverse are bounded by

$$
\exp\bigl(C_*(r+1)^3\log(r+2)\bigr),
\tag{18}
$$

which is absorbed by the exponential in (16). Formula (17) is the cancellation that prevents an artificial parameter cost proportional to $rn$.

## Core contribution

The small divisors of a core cell must be grouped across the complete tableau. A separate degree bound at each strip would incorrectly charge $r$ powers of $d$ per core cell.

First record a finite-window consequence of (1). Let $\mathcal E$ be a set of at most $r+1$ distinct pairs $(m,k)$ of nonnegative integers, with $m+k>0$, $m+k\leq2d+3$, and all its second coordinates in an interval of length at most $r$. Then

$$
\boxed{
\prod_{(m,k)\in\mathcal E}F(m,k)
\geq\frac{\exp\bigl(-C_*(r+1)\log(r+2)\bigr)}{d+1}.
}
\tag{19}
$$

To prove this, discard for the moment pairs with $|m\alpha-k\beta|\geq1$, whose factors are at least $1-e^{-1}$. For two remaining pairs, the difference of their second coordinates has modulus at most $r$, and the difference of their first coordinates has modulus at most $(\beta r+2)/\alpha$. If these two coordinate differences have the same sign, (1), applied to their absolute values, bounds the difference of the two values $m\alpha-k\beta$ below by $c_* /(r+1)$. If the signs are opposite, their absolute contributions add and give the same bound after changing the constant. Distinct pairs thus give values separated by at least $c_* /(r+1)$. At most one can have absolute value smaller than half this separation. That one is bounded using (1) by $c_* /(d+1)$; every other normalized factor is at least $c_* /(r+1)$. Multiplication gives (19). This argument uses distinct exponent pairs, not merely a bound on their number.

Now fix a core cell $v=(i,j)$ once it has entered the chain (9). Its arm $a_t$ and leg $l_t$ are nondecreasing. Because each strip adds at most one box to column $j$, the total subsequent leg increase is at most $r$.

The cell contributes to (8) precisely when its arm increases and its leg does not. Group consecutive stages on which the leg has one fixed value $l$. Within such a plateau all its factors telescope. Ignoring plateaus with no arm increase, its complete contribution is

$$
B_v=\prod_{l\in I_v}\frac{b(A_l,l)}{b(B_l,l)},
\qquad 0\leq A_l<B_l,
\tag{20}
$$

where the values of $l$ are distinct, lie in an interval of length at most $r$, and $|I_v|\leq r+1$. A cell newly entering the chain contributes nothing at its entry step, because that step occupies its column; (20) then starts with its subsequent plateaus. Thus no undefined pre-entry arm or leg is used.

Expanding (20) using (7), its two denominator families have exponent pairs

$$
\mathcal E_1=\{(A_l+1,l):l\in I_v\},
\qquad
\mathcal E_2=\{(B_l,l+1):l\in I_v\}.
\tag{21}
$$

Each family separately consists of distinct pairs with a second-coordinate window of length at most $r$. None is $(0,0)$. The two numerator families, $(A_l,l+1)$ and $(B_l+1,l)$, have the same properties. Overlap between two different families is harmless; the argument permits two small factors in total, one per family.

The product of the maximum-modulus ratios in one factor $b(A_l,l)/b(B_l,l)$ lies between $(QU)$ and $(QU)^{-1}$ by (13). Its accumulated contribution is at most $\exp(C_*(r+1))$ in either direction. Every normalized numerator factor is at most two. Applying (19) separately to (21), and then to the numerator families for the inverse estimate, proves

$$
\max\{|B_v|,|B_v|^{-1}\}
\leq(d+1)^2
\exp\bigl(C_*(r+1)\log(r+2)\bigr).
\tag{22}
$$

There are at most $r^2$ core cells. Their combined contribution is therefore at most

$$
(d+1)^{2r^2}
\exp\bigl(C_*(r+1)^3\log(r+2)\bigr)
\tag{23}
$$

in either direction. Combining (16), (18), and (23) proves the first line of (4).

## Centered hook ratio and $Q$-weight

The fixed-frame variant of the centered hook estimate is

$$
\max\{|\bar b_\rho|,|\bar b_\rho|^{-1}\}
\leq\exp\bigl(C_*(r+1)^4\bigr)(d+1)^{r^2}
\qquad(\rho\subseteq\lambda).
\tag{24}
$$

For completeness, group east cells in each of the first $r$ rows by their leg. There are at most $r^2$ consecutive-arm segments, with leg at most $r-1$, so (14) bounds their product and its inverse. Remove one factor $c$ from every south cell using (17), and group each of the first $r$ south columns by arm. This gives at most $r^2$ exchanged segments with bounded dual leg. The removed monomial is exactly $c^{s_r(\rho)}$. Finally, each of the at most $r^2$ core factors is bounded by $C_*(d+1)$ in either direction: use (11), (13), and (1) at its two exponent pairs. These three estimates imply (24), including when $\rho$ does not contain the whole $r\times r$ core. This is the same mechanism as the centered normalization estimate in [ward-super-normalization-growth.md](ward-super-normalization-growth.md), with one common frame for both endpoints.

Apply (24) to $\lambda$ and $\kappa$ in (10). The resulting factor costs $(d+1)^{2r^2}$ and another allowed exponential in $r$, proving the second line of (4). The exact south monomial in the uncentered $Q$-weight is $c^{\Delta s}$ by (10), so its exponent telescopes across all strips.

## Tableau count and coefficient norm

The weakly increasing entries in a top row of length $L$ are determined by the counts of its first $r-1$ letters, giving at most $(L+1)^{r-1}$ possibilities. Thus the first $r$ rows admit at most $(d+1)^{r(r-1)}$ row fillings before imposing column constraints.

Every south skew cell belongs to one of the first $r$ columns. A column-strict tableau with $r$ letters has at most $r$ skew cells in each column. Hence the south skew part contains at most $r^2$ cells, proving (6), and has at most $r^{r^2}$ fillings if all constraints are ignored. Consequently

$$
\#\{T\}\leq
r^{r^2}(d+1)^{r(r-1)}.
\tag{25}
$$

Every tableau monomial has degree $n$. Summing the absolute tableau weights, then combining equal monomials, can only decrease the coefficient norm. Equations (4) and (25), with $r^{r^2}$ absorbed into the exponential, prove (5).

For $r=O(\log(d+2))$, the logarithm of the non-variable part of (5) is $O_*(\log^4(d+2))$. The theorem controls both factors occurring in the bounded-width skew expansion of the centered super-Macdonald polynomial: the ordinary $P$-skew factor and the exchanged ordinary $Q$ factor.

## Super-skew forward formula

For a shape $\rho$ in the same $r$-frame, write

$$
S_\rho=s_r(\rho),\qquad
E_\rho=\#\{(i,j)\in\rho:j>r\},\qquad
C_\rho=\#\{(i,j)\in\rho:i,j\leq r\}.
$$

These three regions partition $\rho$. With two $r$-letter alphabets $X,Y$, set

$$
A_m=\frac{1-u^{-m}}{1-q^m},\qquad
\phi_r(p_m)=p_m(X)-c^{m/2}A_m^{-1}p_m(Y),
$$

and define the centered forward skew specialization

$$
\Gamma_{\lambda/\kappa}(X,Y)
=c^{(S_\lambda-S_\kappa)/2}
\phi_r(P_{\lambda/\kappa}).
\tag{26}
$$

The exact formula is

$$
\boxed{
\Gamma_{\lambda/\kappa}
=\sum_{\kappa\subseteq\nu\subseteq\lambda}
(-1)^{|\nu/\kappa|}
c^{(S_\lambda-S_\kappa-|\nu/\kappa|)/2}
P_{\lambda/\nu}(X;q,u^{-1})
Q_{\nu'/\kappa'}(Y;u,q^{-1}).
}
\tag{27}
$$

To derive it, apply the skew coproduct to the two summands in $\phi_r$. Macdonald duality changes the second skew $P$ to $Q_{\nu'/\kappa'}(Y;u^{-1},q)$ with scalar $(-1)^k c^{k/2}$, where $k=|\nu/\kappa|$. Simultaneous parameter inversion leaves $P$ invariant and gives

$$
Q_{\nu'/\kappa'}(Y;u^{-1},q)
=c^{-k}Q_{\nu'/\kappa'}(Y;u,q^{-1}),
$$

which proves (27), including its sign and power of $c$.

In the exchanged $Q$ factor, the south-size difference is $E_\nu-E_\kappa$. Therefore

$$
Q_{\nu'/\kappa'}(Y;u,q^{-1})
=c^{E_\nu-E_\kappa}
\overline Q_{\nu'/\kappa'}(Y;u,q^{-1}).
$$

After this centering, the exponent of $c$ in a summand of (27) is exactly

$$
\frac{S_\lambda-S_\nu-(C_\nu-C_\kappa)
+(E_\nu-E_\kappa)}2
\leq\frac n2.
\tag{28}
$$

The inequality follows from $S_\lambda-S_\nu\leq|\lambda/\nu|$, $E_\nu-E_\kappa\leq|\nu/\kappa|$, and $C_\nu-C_\kappa\geq0$. Negative exponents only improve the modulus bound because $|c|>1$.

A partition in the $r$-fat hook is determined by its first $r$ row lengths and first $r$ column lengths. Hence there are at most $(d+1)^{2r}$ intermediate $\nu$ in (27). Applying (5) to its two factors and using the coefficient norm in all $2r$ variables gives

$$
\boxed{
\|\Gamma_{\lambda/\kappa}\|_R
\leq\exp\bigl(C_*(r+1)^4\bigr)
(d+1)^{8r^2+2r}
\bigl((QU)^{-1/2}R\bigr)^n.
}
\tag{29}
$$

On auxiliary tori with $QU\geq1/4$, the added-degree base in (29) is at most $2R$, uniformly in $r$. The precise residual monomial (28), rather than separate estimates of its factors, is what keeps this base independent of $r$.

## Scope

Equations (5) and (29) are forward coefficient bounds. The scalar reciprocal bounds in (4) concern individual nonzero tableau weights only. They assert no bound for the inverse Macdonald change of basis, the continued coefficient-extraction block functional, or the contracted spectral projector. In particular, these forward estimates do not imply a universal Durfee-independent exponential base for individual projector traces; large inverse or dual-functional amplification is compatible with every estimate proved here.
