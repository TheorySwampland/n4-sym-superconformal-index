# Quantum Lax obstruction in the Macdonald bound

The all-mode estimate bounds multiplication by $p_m$ in the finite-rank Macdonald basis by $NC^m$, with $C$ independent of rank. A parallel heap/polymer construction establishes this estimate and is being integrated into [macdonald-cycle.md](macdonald-cycle.md); that derivation awaits independent review. This note records a distinct attempted shortcut through a finite-rank quantum Ruijsenaars Lax matrix. An explicit two-variable calculation rules out identifying the required operator with the ordinary matrix trace of its powers. It also identifies why a promising estimate based on the separation of partition rows cannot be iterated directly. This obstruction concerns the attempted representation, not the all-mode multiplication estimate.

## Resolvent identity

Use $q=v$ for the first Macdonald parameter and retain $t$ for the second. Let $T_j$ replace $x_j$ by $qx_j$. Define

$$
a_j(x)=\prod_{l\ne j}\frac{tx_j-x_l}{x_j-x_l},
\qquad
L_{ij}(x)=\frac{(1-t)x_j}{x_i-tx_j}\,a_j(x)T_j.
$$

The diagonal kernel factor is one. For off-diagonal entries, the equivalent expression

$$
L_{ij}(x)=\frac{(1-t)x_j}{x_i-x_j}
\prod_{l\ne i,j}\frac{tx_j-x_l}{x_j-x_l}\,T_j
\qquad(i\ne j)
$$

must be used when the apparent pole $x_i=tx_j$ cancels a zero of $a_j$.

Write $D(u)=\sum_{r=0}^N u^rD_r$ for the usual forward-shift Macdonald operator, so that

$$
D(u)P_\mu=\prod_{j=1}^N(1+u q^{\mu_j}t^{N-j})P_\mu,
\qquad
D_1=\sum_j a_jT_j.
$$

Changing $q\mapsto q^{-1}$ and $t\mapsto t^{-1}$ in [Nazarov–Sklyanin, arXiv:1703.02794v1, equations (39)–(44) and the following corollary](https://arxiv.org/html/1703.02794v1#S2.SS6), and rescaling their spectral parameter by $t^{N-1}$, gives the identity

$$
\frac{D(u/t)}{D(u)}
=1+\frac{1-t}{t}u\,(a_1T_1,\ldots,a_NT_N)
(1+uL)^{-1}{\bf 1}
$$

on symmetric polynomials. The quotient and inverse are formal series in $u$. This is a resolvent formula for a quotient of commuting operators, not an assertion that $\operatorname{Tr}L^m$ has the power-sum eigenvalue.

The operator with the desired spectral eigenvalue is instead

$$
\mathscr P_m=(-1)^{m-1}m[u^m]\log D(u),
\qquad
\mathscr P_mP_\mu=
\left(\sum_{j=1}^N q^{m\mu_j}t^{m(N-j)}\right)P_\mu.
$$

Equivalently,

$$
\log\frac{D(u/t)}{D(u)}
=\sum_{m\ge1}\frac{(-1)^{m-1}}m(t^{-m}-1)u^m\mathscr P_m.
$$

Thus the logarithm, including its cancellations, remains necessary unless an additional quantum-trace identity is proved.

## Dual lattice and tentative matrix estimate

Let $x_j=q^{\lambda_j}t^{N-j}$ for a partition $\lambda$. Macdonald evaluation symmetry converts the action of $\mathscr P_m$ on this lattice into multiplication by $p_m$ after changing the normalization of the partition basis. For the first operator the relation is particularly explicit. Set

$$
h_\lambda=P_\lambda(t^{N-1},\ldots,1;q,t).
$$

For a valid addition $\lambda\mapsto\lambda+e_j$, the coefficient in $p_1P_\lambda$ is

$$
c_j(\lambda)=a_j(x(\lambda))\frac{h_\lambda}{h_{\lambda+e_j}}.
$$

The elementary Pieri bound in [slab.md](slab.md) bounds $c_j$ uniformly in $N,\lambda,j$ on fixed parameter polydisks. Formally conjugating $L$ by this scalar normalization leaves the additional kernel

$$
K_{ij}(\lambda)=\frac{(1-t)x_j}{x_i-tx_j}.
$$

For $i<j$, put $d=j-i$ and $\delta=\lambda_i-\lambda_j$. For $i>j$, put $d=i-j$ and $\delta=\lambda_j-\lambda_i$. Then

$$
K_{ij}=
\begin{cases}
\displaystyle-\frac{1-t}{t(1-q^\delta t^{d-1})},&i<j,\\[6pt]
\displaystyle\frac{(1-t)q^\delta t^d}{1-q^\delta t^{d+1}},&i>j.
\end{cases}
$$

When the addition in row $j$ is valid, $\delta\ge1$ in the upper-triangular case. On $|q|\le Q<1$, $|t|=T<1$, its magnitude is at most $(1+T)/(T(1-Q))$. The lower-triangular magnitude is at most $(1+T)T^d/(1-T^2)$. Conjugating in the auxiliary index by $S_{ii}=t^{i/2}$ multiplies these entries by $t^{(j-i)/2}$, giving a summable bound proportional to $T^{|i-j|/2}$ on both sides of the diagonal. A choice of square-root branch is immaterial for these modulus estimates.

Consequently, if one discards all shifts leaving the partition chamber, this matrix has bounded row and column sums on the auxiliary-index/partition space. This is only a statement about a truncated matrix on a fixed parameter torus. Two problems prevent transferring it to the required operator:

* The full $L$ does not preserve that truncated space. An apparent zero in a forbidden Pieri shift can cancel the denominator in $K_{ij}$, leaving a nonzero transition outside the partition chamber.
* The resolvent formula has endpoint vectors. Under $S^{-1}LS$, the right endpoint becomes $S^{-1}{\bf 1}$, whose norm grows exponentially in $N$ at fixed $T<1$. The uniform bound for the conjugated matrix alone therefore does not give an $NC^m$ bound for these open matrix products.

The first problem already occurs at the vacuum in rank two. With $\lambda=(0,0)$ and $(x_1,x_2)=(t,1)$,

$$
a_2=0,
\qquad
L_{12}=\frac{(1-t)x_2}{x_1-x_2}T_2=-T_2.
$$

The latter shift takes $(0,0)$ to $(0,1)$, which is not a partition. It cannot be set to zero inside the matrix identity. At the next step the variables are $(t,q)$, and factors with denominator $t-q$ can occur. The separation estimate valid for partition rows no longer applies.

## Explicit failure of the ordinary trace

For $N=2$ write $x=x_1$, $y=x_2$, and

$$
a_1=\frac{tx-y}{x-y},
\qquad
a_2=\frac{ty-x}{y-x}.
$$

The operator matrix is

$$
L=
\begin{pmatrix}
a_1T_1&\dfrac{(1-t)y}{x-y}T_2\\[6pt]
\dfrac{(1-t)x}{y-x}T_1&a_2T_2
\end{pmatrix}.
$$

Since $D_2=tT_1T_2$, the true second spectral power sum is

$$
\mathscr P_2=D_1^2-2tT_1T_2.
$$

Both $\operatorname{Tr}L^2$ and $\mathscr P_2$ have the same $T_1^2$ and $T_2^2$ coefficients. Their mixed coefficients, however, differ by

$$
\boxed{\quad
\operatorname{Tr}L^2-\mathscr P_2
=-\frac{xy(q-1)(q+1)(t-1)}{(qx-y)(x-qy)}\,T_1T_2.
\quad}
$$

For completeness, the mixed coefficient in the trace is

$$
-\frac{(1-t)^2xy}{x-y}
\left(\frac1{x-qy}+\frac1{qx-y}\right).
$$

The mixed coefficient in $\mathscr P_2$ is

$$
\frac{tx-y}{x-y}\frac{qx-ty}{qx-y}
+\frac{x-ty}{x-y}\frac{tx-qy}{x-qy}-2t.
$$

Subtracting and reducing to the common denominator gives the boxed expression. These formulas were also reduced symbolically with SymPy; the calculation is elementary and is fully specified here.

Now apply both operators to the constant polynomial and evaluate at the dual vacuum $(x,y)=(t,1)$. The true operator is regular:

$$
(\mathscr P_2 1)(t,1)=1+t^2.
$$

The difference is

$$
-\frac{t(q^2-1)(t-1)}{(qt-1)(t-q)},
$$

which has a genuine pole at $q=t$ for every $0<|t|<1$. Therefore the ordinary trace is not even a symmetric-polynomial-preserving replacement for $\mathscr P_2$. At the Schur specialization $q=t$, the correct multiplication operator is regular while this naive trace remains singular. No finite coefficient-majorant estimate on a bidisk can repair this identification.

## Remaining route

[Arutyunov–Klabbers–Olivucci, arXiv:1902.06755v2](https://arxiv.org/html/1902.06755v2#S3.SS2) propose trace expressions with additional quantum dynamical $R$-matrices and discuss deformed relations to Macdonald operators. The paper explicitly labels the general trace construction conjectural and reports finite-rank checks. These formulas cannot be imported as a proved all-mode identity for the present bound; their parameter-dependent matrix factors would also require estimates through chamber walls.

A continuation of this Lax route would need a regular representation on a larger marked or partially symmetric Macdonald space, together with a proved expression for $\mathscr P_m$ whose auxiliary indices close into cycles. Such an expression would have to remove the explicit $q=t$ pole above before absolute values are taken. The known resolvent identity by itself does not accomplish this. The direct ordinary-trace shortcut is excluded. The separate heap/polymer proof of the $NC^m$ multiplication estimate does not depend on this shortcut; its derivation and status belong in [macdonald-cycle.md](macdonald-cycle.md).
