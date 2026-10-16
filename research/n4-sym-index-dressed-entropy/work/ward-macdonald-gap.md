# Macdonald gap valuation from connected heaps

This note proves the gap-valuation statement proposed in [ward-macdonald-root.md](ward-macdonald-root.md). It uses the exact extended Pieri and heap identities of [macdonald-cycle.md](macdonald-cycle.md), without an analytic convergence assumption. The result gives finite propagation at each order in $q$. It does not yet give a degree-uniform bound for the paired multiplication matrix on $|t|=1$. The proof is a new derivation awaiting independent review.

## Statement

Let $P_\lambda(X;q,t)$ be the ordinary Macdonald basis, let $\mu\subset\lambda$, and put

$$
m=|\lambda|-|\mu|\ge1,
\qquad
A_{\lambda\mu}^{(m)}(q,t)=[P_\lambda]p_mP_\mu.
$$

Write $d_c=\lambda'_c-\mu'_c$ for the number of added boxes in column $c$. Let $s$ and $r$ be the first and last columns for which $d_c>0$, and set

$$
g(\lambda/\mu)
=\#\{c:s<c<r,\ d_c=0\}.
$$

The $q$ valuation is taken over the coefficient field $K=\mathbb Q(t)$; the zero function has infinite valuation. Then

$$
\boxed{\qquad
v_q\!\left(A_{\lambda\mu}^{(m)}\right)
\ge g(\lambda/\mu).
\qquad}
$$

In particular,

$$
[q^a]A_{\lambda\mu}^{(m)}\ne0
\quad\Longrightarrow\quad
r-s+1\le m+a.
$$

Indeed, at most $m$ columns contain added boxes, and at most $a$ further columns in their hull can be empty. At $a=0$ this recovers the contiguous-column support of Hall–Littlewood power-sum multiplication. The family $\mu=(L)$, $\lambda=(L+1,1)$ in [ward-macdonald-root.md](ward-macdonald-root.md) attains the valuation bound $g=L-1$.

## Formal Pieri extension

Fix $N\ge\ell(\lambda)$ and pad both partitions by zero rows. Work on the lattice basis $e_\eta$, $\eta\in\mathbb Z^N$, over $K[[q]]$. For $i<j$ write $d=j-i$ and define

$$
F(\delta,d)
=\frac{(1-q^\delta t^{d-1})(1-q^{\delta-1}t^{d+1})}
{(1-q^\delta t^d)(1-q^{\delta-1}t^d)},
$$

$$
F_*(\delta,d)=
\begin{cases}
F(\delta,d),&\delta\ge1,\\
0,&\delta\le0,\ d=1,\\
1,&\delta\le0,\ d>1,
\end{cases}
\qquad g_*=F_*-1.
$$

For $\delta\ge1$, subtraction gives

$$
g_*(\delta,d)
=-\frac{(q-t)(1-t)q^{\delta-1}t^{d-1}}
{(1-q^\delta t^d)(1-q^{\delta-1}t^d)}.
$$

All denominators here are units in $K[[q]]$, including $1-t^d$ when $\delta=1$. Thus

$$
v_q(g_*(\delta,d))=\delta-1\quad(\delta\ge1).
$$

For $\delta\le0$, the correction is either $-1$ or $0$, and has nonnegative valuation.

The extended elementary generating operator is

$$
E_*(w)e_\eta
=\sum_{S\subset\{1,\ldots,N\}}w^{|S|}
\left[\prod_{\substack{i<j\\i\notin S,\ j\in S}}
F_*(\eta_i-\eta_j,j-i)\right]e_{\eta+\mathbf1_S}.
$$

An illegal addition to a partition has an adjacent equal-row pair with its upper row inactive and its lower row active; its coefficient vanishes because $F_*(0,1)=0$. For every legal addition the coefficient is the elementary Macdonald Pieri coefficient. Therefore the partition chamber is invariant and the restriction of $E_*(w)$ is multiplication by $\sum_{j=0}^N e_jw^j$.

## Connected heap contribution

Expand each factor as $1+g_*$. An interaction edge joins an inactive upper row to an active lower row. Every connected component with at least one active row is a polymer; a singleton active row is allowed, and isolated inactive vertices are discarded. Its operator shifts each active coordinate by one and multiplies the corresponding interaction factors.

Operators supported on disjoint sets of rows commute. Hence $E_*(w)$ is the clique polynomial for these polymers. The exact weighted heap identity established in [macdonald-cycle.md](macdonald-cycle.md) says that

$$
wE_*'(w)E_*(w)^{-1}
$$

is a signed sum of heaps with a unique minimal polymer, each weighted by the number of active rows in that minimal polymer. The identity follows by summing over subsets of the minimal pieces: the coefficient is zero when there is more than one minimal piece.

Such a heap has a connected overlap graph of polymers. In a finite partially ordered set with a unique minimum, every piece is connected to that minimum by a chain of the defining order relations, and those relations come from overlapping supports. Each polymer has a connected row graph. Consequently the union of the row interaction graphs of a contributing heap is connected.

For fixed $N$ the polymer alphabet is finite. Each polymer shifts at least one row, so a contribution of total $w$ degree $m$ contains at most $m$ polymers. All sums relevant to this coefficient are finite. This argument uses neither a small-activity estimate nor an exchange of infinite sums.

On the invariant partition chamber, Newton's identity gives

$$
wE_*'(w)E_*(w)^{-1}
=\sum_{m\ge1}(-1)^{m-1}w^mM_{p_m}.
$$

It therefore suffices to bound the valuation of each connected heap contribution from $\mu$ to $\lambda$.

## Empty-column cut

Choose one linear extension of the heap and apply its operators in their action order. Every coordinate is nondecreasing, even if an intermediate lattice point is not a partition. If the final point is $\lambda$, every intermediate row length $\eta_i$ satisfies

$$
\mu_i\le\eta_i\le\lambda_i.
$$

Fix an empty column $c$ strictly inside the added-column hull. Since row $i$ acquires no box in column $c$, it belongs permanently to one of two sets:

$$
H_c=\{i:\mu_i\ge c\},
\qquad
L_c=\{i:\lambda_i\le c-1\}.
$$

These sets partition all row indices. Since $\mu$ is a partition, $H_c$ is an initial interval of row indices. There are added boxes on both sides of column $c$, so the connected union row graph has active vertices in both sets and must contain an interaction edge across this cut.

Every edge is oriented from an inactive upper row $i$ to an active lower row $j$. A crossing edge therefore has $i\in H_c$, $j\in L_c$. At the moment it is evaluated, write

$$
b=\eta_i,
\qquad
a=\eta_j+1.
$$

The lower row is about to acquire a box in column $a$. Thus

$$
b\ge c,
\qquad
a\le\lambda_j\le c-1.
$$

The row gap is $\delta=b-a+1\ge2$. This interaction has valuation

$$
v_q(g_*)=\delta-1=b-a,
$$

which is exactly the size of the integer interval

$$
I_e=\{a+1,\ldots,b\}.
$$

The interval contains the empty column $c$. For any other edge, use the same interval when its row gap is at least two, and the empty interval otherwise. Applying the argument to every empty column shows that the union of the interaction intervals covers all $g(\lambda/\mu)$ empty columns. Hence, counting repeated edges at their respective evaluation times,

$$
g(\lambda/\mu)
\le\sum_e |I_e|
\le v_q\!\left(\prod_e g_{*,e}\right).
$$

Edges with nonpositive row gap contribute nonnegative valuation and are irrelevant to this covering argument. A zero interaction factor simply kills its term. Thus every contributing heap has valuation at least $g(\lambda/\mu)$. Summing the finitely many terms and using Newton's identity proves the theorem.

The argument explicitly allows inactive helper rows and intermediate points outside the partition chamber. Their presence does not alter the permanent empty-column cut.

## Paired consequence and analytic limitation

Use the normalization of [ward-macdonald-root.md](ward-macdonald-root.md):

$$
V_{\lambda\mu}^{(m)}
=(A_{\lambda\mu}^{(m)})^2\frac{b_\mu}{b_\lambda},
\qquad
\mathcal F_{\lambda\mu}^{(m)}
=\left(\frac{1-t^m}{1-q^m}\right)^2V_{\lambda\mu}^{(m)}.
$$

The norm quotient $b_\mu/b_\lambda$ is a unit at $q=0$ over $K$. It follows that

$$
\boxed{\qquad
v_q(V_{\lambda\mu}^{(m)})\ge2g(\lambda/\mu),
\qquad
v_q(\mathcal F_{\lambda\mu}^{(m)})\ge2g(\lambda/\mu).
\qquad}
$$

The root-selection theorem removes the pure-$t$ poles of $\mathcal F$, so this identity extends continuously to $|t|=1$ for $|q|<1$. If $0<Q<Q_1<1$, Schwarz's lemma in the $q$ disk consequently gives the exact conditional estimate

$$
|\mathcal F_{\lambda\mu}^{(m)}(q,t)|
\le
\left(\frac{Q}{Q_1}\right)^{2g(\lambda/\mu)}
\sup_{|z|=Q_1}|\mathcal F_{\lambda\mu}^{(m)}(z,t)|,
\qquad |q|\le Q,\ |t|=1.
$$

This displays how valuation can produce geometric tails once the normalized coefficient on the larger circle is bounded. The theorem does not bound that supremum uniformly in the external partition degree. The remaining all-mode tasks are a bound of the form $C(Q_1)^{2m}$ for this normalized quantity and a rational derivative estimate whose cost is controlled by local occupations. The nonzero-arm poles of $\mathcal F$ stay outside the unit $t$ disk, but can approach its boundary when their leg exponents grow. The $q$ valuation and the pure-$t$ root cancellation solve distinct parts of the problem; neither alone supplies the missing paired operator norm.
