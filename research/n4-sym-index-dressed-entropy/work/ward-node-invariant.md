# Node invariant formality and marked obstruction

The matrix Koszul complex with differential $d\Theta=XY$ has no positive homology after taking simultaneous conjugation invariants. Its invariant differential graded algebra is quasi-isomorphic to the coordinate ring of the symmetric power of the node $xy=0$. This strengthens the vacuum Euler-character identity to an actual homological statement. The corresponding assertion with an external endomorphism mark is false already at matrix size two. The proof below combines the general-linear Littlewood-complex theorem with an explicit quadratic-Casimir comparison; the deduction and its marked consequence await independent review.

## Complex and restriction

Work over $\mathbb C$ and let $V=\mathbb C^N$. Define

$$
K_N=\mathbb C[X_{ij},Y_{ij}]\otimes\Lambda(\Theta_{ij}),
\qquad d\Theta_{ij}=(XY)_{ij},\qquad dX=dY=0.
\tag{1}
$$

The homological degree of $\Theta$ is one. The bidegrees of $X,Y,\Theta$ are $(1,0),(0,1),(1,1)$, respectively. Let $G=GL(V)$ act by simultaneous conjugation.

Put

$$
B_N=\left(\mathbb C[x_i,y_i:1\le i\le N]/(x_i y_i:1\le i\le N)\right)^{\mathfrak S_N}.
\tag{2}
$$

Setting all off-diagonal matrix entries to zero and all $\Theta$ entries to zero defines a map of differential graded algebras

$$
\operatorname{res}:K_N^G\longrightarrow B_N.
\tag{3}
$$

The target is in homological degree zero. The relation $x_i y_i=0$ makes (3) a chain map.

**Theorem.** The map (3) is a quasi-isomorphism for every $N$. In particular,

$$
H_i(K_N)^G=0\quad(i>0),\qquad H_0(K_N)^G\cong B_N.
\tag{4}
$$

Taking invariants commutes with homology because $G$ is reductive in characteristic zero; each bidegree is a finite-dimensional rational representation.

## Littlewood decomposition

The needed input is [Sam, Snowden and Weyman, *Homology of Littlewood complexes*, Section 5, especially (5.2), Proposition 5.2 and Theorem 5.5](https://arxiv.org/html/1209.3509#S5). Their complex is

$$
\operatorname{Sym}(E\otimes V\oplus E'\otimes V^*)\otimes\Lambda(E\otimes E'),
\tag{5}
$$

with differential contracting the $V,V^*$ factors. Its endpoint-isotypical summand indexed by partitions $(\lambda,\mu)$ has homology

$$
S_\lambda(E)\otimes S_\mu(E')\otimes
S_{[\tau_N(\lambda,\mu)]}(V)
\tag{6}
$$

in the single degree $i_N(\lambda,\mu)$, or is acyclic. If $\ell(\lambda)+\ell(\mu)\le N$, the degree is zero and $\tau_N=(\lambda,\mu)$. Otherwise their modification rule repeatedly removes, from each partition, a bottom-left border strip of the same positive length

$$
L=\ell(\lambda)+\ell(\mu)-N-1.
\tag{7}
$$

A failed removal gives an acyclic summand; successful removal continues until an admissible pair is reached. The homological increment is the sum of the two strip widths minus one.

Apply (5) with $E=V^*$ and $E'=V$, initially regarded as independent endpoint spaces. The larger group is $GL(E)\times GL(V)\times GL(E')$; restricting to the diagonal gives (1). Thus a diagonal invariant in (6) requires the middle irreducible to occur in

$$
S_\lambda(V)\otimes S_\mu(V)^*.
\tag{8}
$$

The rest of the proof is a direct comparison of these representations.

## Casimir comparison

For a dominant integral $GL_N$ weight $a=(a_1,\ldots,a_N)$, use the quadratic-Casimir value

$$
\mathcal C_N(a)=\sum_{j=1}^N a_j(a_j+N+1-2j).
\tag{9}
$$

For a partition $\lambda$, padded by zeros, this is

$$
\mathcal C_N(\lambda)=N|\lambda|+
2\sum_{(i,j)\in\lambda}(j-i).
\tag{10}
$$

The dual representation has the same Casimir value. If $(\alpha,\beta)$ is admissible, the rational irreducible $S_{[\alpha,\beta]}(V)$ has highest weight $(\alpha,0,\ldots,0,-\beta^{\mathrm{rev}})$ and Casimir

$$
\mathcal C_N([\alpha,\beta])=
\mathcal C_N(\alpha)+\mathcal C_N(\beta).
\tag{11}
$$

Consider one successful modification step starting with lengths $r,s$ and strip length $L=r+s-N-1$. The contents of a bottom-left border strip of length $L$ in a partition of length $r$ are consecutively

$$
1-r,2-r,\ldots,L-r.
$$

Writing $\lambda',\mu'$ for the pair after removal, (10) gives

$$
\begin{aligned}
&\mathcal C_N(\lambda)+\mathcal C_N(\mu)
-\mathcal C_N(\lambda')-\mathcal C_N(\mu')\\
&\qquad=2NL+L(L+1-2r)+L(L+1-2s)\\
&\qquad=2L(N+L+1-r-s)=0.
\end{aligned}
\tag{12}
$$

Consequently every nonzero middle representation in (6), including those in positive homological degree, has Casimir exactly

$$
\mathcal C_N\bigl([\tau_N(\lambda,\mu)]\bigr)
=\mathcal C_N(\lambda)+\mathcal C_N(\mu).
\tag{13}
$$

The maximal highest weight in the endpoint tensor product (8) is the Cartan-component weight

$$
\eta_i=\lambda_i-\mu_{N+1-i}.
\tag{14}
$$

Every constituent has highest weight dominated by $\eta$. Casimir is strictly increasing along strict dominance among dominant weights with the same central weight: if $\eta-\gamma=\sum_i n_i(e_i-e_{i+1})$ with $n_i\ge0$, then

$$
\mathcal C_N(\eta)-\mathcal C_N(\gamma)
=\sum_i n_i(\eta_i-\eta_{i+1}+\gamma_i-\gamma_{i+1}+2),
\tag{15}
$$

which is positive unless $\eta=\gamma$. Therefore the largest possible Casimir in (8) is

$$
\mathcal C_N(\eta)
=\mathcal C_N(\lambda)+\mathcal C_N(\mu)
-2\sum_{i=1}^N\lambda_i\mu_{N+1-i}.
\tag{16}
$$

If $\ell(\lambda)+\ell(\mu)>N$, the final sum is strictly positive. Equations (13) and (16) then prohibit the middle representation from appearing in (8). Thus every inadmissible endpoint pair contributes zero diagonal invariants, regardless of its homological degree. Admissible pairs have homology only in degree zero by the Littlewood theorem. This proves the positive-degree vanishing in (4).

For an admissible pair, (14) equals the highest weight of $S_{[\lambda,\mu]}(V)$. That Cartan component occurs in (8) with multiplicity one. Hence

$$
\operatorname{Hilb}H_0(K_N)^G
=\sum_{\ell(\lambda)+\ell(\mu)\le N}q^{|\lambda|}u^{|\mu|}.
\tag{17}
$$

## Identification of the invariant ring

The monomial orbit basis of $B_N$ is indexed by pairs $(\lambda,\mu)$ of positive exponent partitions with $\ell(\lambda)+\ell(\mu)\le N$: an individual index can carry a positive power of $x_i$ or a positive power of $y_i$, but not both. Its Hilbert series is therefore (17).

The ring $B_N$ is generated by the pure power sums $\sum_i x_i^k$ and $\sum_i y_i^k$, $k\ge1$. One elementary proof expands products of these power sums by the partition of their labels having equal indices. Inclusion-exclusion on the finite partition lattice then expresses every distinct-index orbit sum in terms of power sums; mixed products at one index vanish. Characteristic zero permits division by the finite multiplicity factors converting ordered sums to orbit sums.

These generators are restrictions of $\operatorname{Tr}(X^k)$ and $\operatorname{Tr}(Y^k)$. Thus (3) induces a surjection on $H_0$, and equality of the finite-dimensional bidegree Hilbert functions proves it is an isomorphism. This completes the theorem.

The grand-rank character follows by recording the number of positive parts and allowing unused indices:

$$
\sum_{N\ge0}\xi^N\operatorname{Hilb}H_\bullet(K_N)^G
=\frac1{1-\xi}\prod_{k\ge1}
\frac1{(1-\xi q^k)(1-\xi u^k)}.
\tag{18}
$$

All homology in (18) has degree zero, so this is an ordinary Hilbert series as well as an Euler character. The left side equals the Molien Euler character of (1), namely the grand Haar vacuum with $c_m=q^m+u^m-(qu)^m$ from [ward-connected-diagonal.md](ward-connected-diagonal.md).

## One marked obstruction

The marked extension of (4) fails. At $N=2$ define the endomorphism-valued element

$$
T=\operatorname{adj}(X)\Theta\operatorname{adj}(Y)
-\frac12\operatorname{Tr}\!\left(\operatorname{adj}(X)\Theta\operatorname{adj}(Y)\right)I.
\tag{19}
$$

It is equivariant for conjugation, has homological degree one and bidegree $(2,2)$. The adjugate identity gives

$$
d\!\left(\operatorname{adj}(X)\Theta\operatorname{adj}(Y)\right)
=\det(X)\det(Y)I,
$$

so $dT=0$. To prove that it is not a boundary, evaluate its polynomial coefficients at

$$
X=\operatorname{diag}(1,0),\qquad
Y=\operatorname{diag}(0,1).
\tag{20}
$$

All entries of $XY$ vanish at this point, so every Koszul boundary evaluates to zero in the remaining exterior algebra. However,

$$
T\big|_{(20)}=\Theta_{21}E_{21}\ne0.
\tag{21}
$$

Consequently

$$
H_1\!\left((K_2\otimes\operatorname{End}V)^{GL(V)}\right)\ne0.
\tag{22}
$$

Here the trace pairing identifies endomorphism-valued equivariants with invariant tensors. The argument is an exact symbolic cycle and evaluation proof, not a numerical test. It shows why no contraction of the full marked complex onto diagonal node data can exist.

Even in degree-zero homology, an open chain retains the noncommutative relation: $\mathbb C\langle x,y\rangle/(xy)$ has basis $y^a x^b$, so the covariant $YX$ generally survives although it vanishes on diagonal node points. Finally, the parameter-degree-zero part with $r$ endomorphism marks is $(\operatorname{End}(V)^{\otimes r})^{GL(V)}$, of dimension $r!$ when $N\ge r$. No Koszul boundary reaches this part. These facts rule out a raw exponential dimension bound per mark and an unmodified node model for covariants. They do not rule out the connected, permutation-normalized estimate (13) of [ward-connected-diagonal.md](ward-connected-diagonal.md).

## Marked selection rule

Let $h\ge0$ be the number of endomorphism tensor slots. For a nonzero Littlewood summand, let $\zeta$ be the highest weight of its middle representation and let $\eta$ be (14). A necessary condition for this summand to contribute to $(H_i(K_N)\otimes\operatorname{End}(V)^{\otimes h})^G$ is

$$
\zeta\preceq\eta+h(e_1-e_N),\qquad N\ge2.
\tag{23}
$$

Indeed, the right side is the maximal highest weight of (8) tensored with $\operatorname{End}(V)^{\otimes h}$. Equivalently, all its dominant partial sums must satisfy

$$
\sum_{j=1}^k(\zeta_j-\eta_j)\le h,
\qquad 1\le k<N.
\tag{24}
$$

Applying the same Casimir maximum argument gives the additional necessary inequality

$$
\sum_{j=1}^N\lambda_j\mu_{N+1-j}
\le h\bigl(\lambda_1-\lambda_N+\mu_1-\mu_N+N-1+h\bigr).
\tag{25}
$$

These are selection rules, not a bound on multiplicities or on the sum of parameter degrees. In particular, arbitrarily long first rows can remain present at a fixed number of marks.

The Littlewood homological degree also admits a useful direct expression. Write $a_i=\lambda_i^\mathsf{t}$ and $b_j=\mu_j^\mathsf{t}$ for column lengths. The shifted-column sorting prescription in the source compares $a_i+1-i$ with $N-b_j+j$. If some pair has

$$
a_i+b_j=N+i+j-1,
\tag{26}
$$

the summand is acyclic. Otherwise the number of crossing inversions is

$$
i_N(\lambda,\mu)
=\#\{(i,j):a_i+b_j\ge N+i+j\}.
\tag{27}
$$

The crossing set is a finite Young diagram. Equations (24) and (27) give two exact combinatorial restrictions, but identifying their relation requires further work.

## Higher marked family

There is no general vanishing above homological degree $h$. For any $k\ge2$ and integer $t\ge0$, set

$$
N=2k+1,\qquad
\lambda=\mu=((t+k)^k,k,1^k).
\tag{28}
$$

Both partitions have length $N$. A single prescribed border strip has length $2k$ and width $k$ in each partition, and removes the bottom $k+1$ rows. The resulting pair is

$$
\tau_N(\lambda,\mu)=((t+k)^k,(t+k)^k),
\qquad i_N(\lambda,\mu)=2k-1.
\tag{29}
$$

The pair on the right is admissible. The endpoint Cartan highest weight and the middle highest weight are, respectively,

$$
\begin{aligned}
\eta&=((t+k-1)^k,0,-(t+k-1)^k),\\
\zeta&=((t+k)^k,0,-(t+k)^k).
\end{aligned}
\tag{30}
$$

The representation $\operatorname{End}(V)^{\otimes k}$ contains the irreducible of highest weight $\delta=(1^k,0,-1^k)$: take the Cartan component in $\Lambda^kV\otimes\Lambda^kV^*$, which is a direct summand of $V^{\otimes k}\otimes(V^*)^{\otimes k}$. Since $\eta+\delta=\zeta$, the Cartan component of this marked tensor contains the required middle representation. Therefore

$$
H_{2k-1}\!\left((K_{2k+1}\otimes\operatorname{End}(V)^{\otimes k})^G\right)\ne0.
\tag{31}
$$

The parameter $t$ makes this an unbounded family in parameter degree with the same number of marks and the same positive homological degree. The example rules out amplitude $\le h$; it does not rule out a larger amplitude bound or factorization of the long pure rows into one common background.

The remaining quantitative opportunity is to retain the permutation characters of the external tensor slots while applying (23)--(27). The unmarked theorem captures the vacuum exactly once, but supplies no bound for the transverse marked derivatives by itself.
