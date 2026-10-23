# Stable cyclic contraction and the trace-identity obstruction

Date: 2026-10-23. For multiplicatively independent numerical parameters $a,b,\kappa$, the stable vacuum complex of [the skew current construction](ward-native-skew-current-complex-31.md) has only the even classes of weights $q^d$ and $u^d$. The contraction can be seen in the quantum super Koszul complex, in every multidegree. This identifies the stable mechanism but leaves finite-rank trace-identity homology uncontrolled. All statements below concern the vacuum source unless otherwise stated.

## Quantum super Koszul calculation

Let

$$
B=\mathbb C\langle t,\xi,\eta\rangle/
(\xi^2,\eta^2,\xi t-at\xi,\eta t-bt\eta,\eta\xi+\kappa\xi\eta),
$$

with $t$ even and $\xi,\eta$ odd. Give these generators weights $h,q,u$, respectively. Multiplicative independence means that $a^i b^j\kappa^k=1$ for integers $i,j,k$ only when $i=j=k=0$; this is sufficient for all the nonresonance statements below.

The super Hochschild complex has a quantum Koszul model

$$
K^{\mathrm{HH}}=B\otimes\Lambda_{\mathrm{skew}}(dt,d\xi,d\eta).
\tag{1}
$$

Here $dt$ is exterior and $d\xi,d\eta$ have arbitrary nonnegative powers. Their commutation factors are the signed dual factors dictated by the defining relations. This is the graded version of the quantum Koszul construction in [Wambst, Sections 3–6](https://www.numdam.org/item/10.5802/aif.1366.pdf); the super sign in the cyclic face must be retained. The PBW basis gives the usual exact quantum Koszul bimodule resolution.

Fix total multidegree $\gamma=(r,s,v)$, counting occurrences of $t,\xi,\eta$ across the two factors of (1). In each supported coordinate there are exactly two possible states. For $t$ they are $t^r$ and $t^{r-1}dt$. For $\xi$ they are $(d\xi)^s$ and $\xi(d\xi)^{s-1}$, and similarly for $\eta$. Thus a nonzero multidegree summand is a cube with $2^{|\operatorname{supp}\gamma|}$ basis vectors.

The differential along each direction is a nonzero monomial factor times the corresponding scalar

$$
\begin{aligned}
c_t(\gamma)&=1-a^{-s}b^{-v},\\
c_\xi(\gamma)&=1-a^r\kappa^{-v},\\
c_\eta(\gamma)&=1-b^r\kappa^s.
\end{aligned}
\tag{2}
$$

For a repeated odd generator there is also a positive integer multiplicity, which is invertible in characteristic zero. The super sign cancels the self-commutation sign: in particular there is no spurious factor $1-(-1)^s$ on the $\xi$ axis. After rescaling the cube basis, this is an ordinary Koszul cube on the supported scalars in (2).

If at least two coordinates of $\gamma$ are positive, multiplicative independence makes at least one supported scalar nonzero. Contracting along that cube direction gives

$$
HH_\bullet(B)_\gamma=0
\qquad\text{when }|\operatorname{supp}\gamma|\ge2.
\tag{3}
$$

The axis summands are

$$
\begin{array}{c|c|c}
\text{weight}&\text{Hochschild class}&\text{Hochschild degree}\\ \hline
h^m&t^m,\ t^{m-1}dt&0,1\\
q^d&\xi(d\xi)^{d-1},\ (d\xi)^d&d-1,d\\
u^d&\eta(d\eta)^{d-1},\ (d\eta)^d&d-1,d
\end{array}
\tag{4}
$$

Here $m,d\ge1$. In each row Connes' operator carries the first class to a nonzero multiple of the second. Consequently reduced cyclic homology has precisely one class $t^m$ in degree zero at weight $h^m$, one class $\xi(d\xi)^{d-1}$ in degree $d-1$ at weight $q^d$, and its $\eta$ counterpart at weight $u^d$. There is no mixed-support cyclic homology, by (3) and the Connes exact sequence.

The independent diagnostic [ward-skew-super-hochschild-check-32.py](ward-skew-super-hochschild-check-32.py) constructs the normalized super bar differential directly, rather than assuming (1). With $a=2,b=3,\kappa=5$ over $\mathbb F_{1009}$, it verifies $b^2=0$ and the dimensions in (3)–(4) for all 34 nonzero multidegrees of total weight at most four. This checks the super sign and low-degree dimensions; the all-degree argument is the cube contraction.

## Stable current complex

Let $\mathcal L_N=\mathfrak{gl}_N(B)$ and take cochains relative to its constant $\mathfrak{gl}_N$. Write $\mathcal C^{\mathcal L}_\infty$ for the stable trace cochain algebra, with its positive multigrading. The graded Loday–Quillen–Tsygan theorem identifies its stable primitive classes with the dual of reduced cyclic homology shifted by one. A statement for general differential graded algebras is [Hennion, Theorem 1.1.9](https://jep.centre-mersenne.org/item/10.5802/jep.161.pdf#page=9); the augmentation removes the constant-algebra contribution.

It follows from (4) that

$$
H(\mathcal C^{\mathcal L}_\infty)
\cong\Lambda(s_1,s_2,\ldots)
\otimes\mathbb C[P_1,P_2,\ldots,Q_1,Q_2,\ldots].
\tag{5}
$$

The class $s_m$ is the scalar current trace of weight $h^m$, cochain degree one and odd total parity. The classes $P_d,Q_d$ have weights $q^d,u^d$ and cochain degree $d$. Their internal parity is also $d$, so their total parity is even. They are represented by zero-mode traces $\operatorname{Tr}(X_0^d)$ and $\operatorname{Tr}(Y_0^d)$.

The complex $\mathcal C_\infty$ for $\mathfrak Q_N$ is obtained by setting all $s_m$ to zero. This step needs an argument: the omitted scalar currents act nontrivially on the matter sectors and are not central in $\mathcal L_N$.

Each $s_m$ is a closed cochain, because the trace of the $\xi=\eta=0$ augmentation of a bracket is zero. Thus $\mathcal C^{\mathcal L}_\infty$ is an algebra over $\Lambda(s_1,s_2,\ldots)$, and its graded underlying module is free. Resolve the trivial module over this exterior algebra by adjoining even variables $e_m$ with $de_m=s_m$ and weight $h^m$. At any fixed total weight this resolution and both relevant spectral sequences are finite. Eliminating the pairs $(e_m,s_m)$ gives the quotient $\mathcal C_\infty$. Taking cohomology in the other order uses the freeness in (5) and gives

$$
\boxed{\quad
H(\mathcal C_\infty)
\cong\mathbb C[P_1,P_2,\ldots,Q_1,Q_2,\ldots].
\quad}
\tag{6}
$$

The positive multigrading is essential to this change-of-rings argument: it supplies finite convergence and prevents a weight-zero connection from invalidating the quotient calculation. Equation (6) is an all-mode stable contraction, not a claim about a central direct-product decomposition.

The stable total Hilbert series is therefore

$$
\frac1{(q;q)_\infty(u;u)_\infty},
\tag{7}
$$

and has no positive $h$ degree. Ordinary matrix invariant theory also gives a sufficient finite-rank stability range: at tridegree $q^A u^B h^C$, the entire cochain space involves at most $A+B+C$ matrix letters, so $N\ge A+B+C$ excludes trace identities throughout that tridegree. In this range the finite-rank vacuum cohomology agrees with (6).

## Exact finite-rank remainder

Let $\mathcal C_N=C^\bullet(\mathfrak Q_N,\mathfrak{gl}_N;\mathbb C)$. The trace invariant theorem gives a surjective map of multigraded complexes

$$
0\longrightarrow I_N\longrightarrow\mathcal C_\infty
\longrightarrow\mathcal C_N\longrightarrow0,
\tag{8}
$$

where $I_N$ is the differential ideal of finite-rank trace identities, including the traceless-current convention. Since (6) has no positive loop degree, the long exact cohomology sequence gives

$$
\boxed{\quad
H^k(\mathcal C_N)_{A,B,C}
\cong H^{k+1}(I_N)_{A,B,C}
\qquad(C>0).
\quad}
\tag{9}
$$

The connecting map reverses total parity. Therefore finite-rank vacuum odd-parity vanishing at positive loop degree is equivalent to even-parity vanishing for the trace-identity complex there. This is a new purity requirement; it is not a consequence of (2).

One cannot simply require the stable contraction to preserve every $I_N$: that would force the finite-rank complex to be acyclic at all positive loop degrees, which is stronger than the proposed even-parity concentration and incompatible with known nonzero finite-rank Euler coefficients. The stable contraction must fail to descend whenever a finite-rank positive-loop class exists.

A related precise obstruction occurs in [Berest–Ramadoss, Theorem 5.3](https://arxiv.org/pdf/1304.1753#page=19): the derived kernel of the finite-dimensional trace map enters a long exact sequence between the symmetric algebra on cyclic homology and invariant representation homology. Their result does not supply purity of that kernel. Their fixed-polynomial-degree stability theorem likewise addresses eventual rank stability, not arbitrary finite rank. The elementary exact sequence (8) is the appropriate trace-identity version for the present relative current complex, without assuming a derived representation-theoretic identification that has not been proved here.

## Scope

This calculation supplies the generic cyclic-word contraction in the stable vacuum algebra. It does not establish finite-rank trace-identity purity or a framed version of (6). The separate [positive-weight Koszul lemma](ward-positive-weight-koszul-rigidity-32.md) addresses the first higher Koszul class after a non-complete-intersection truncation and is relevant to detecting a framed obstruction to stronger concentration claims.
