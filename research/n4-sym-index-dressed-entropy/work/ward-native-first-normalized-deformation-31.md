# Positive first normalized geometric coefficient

Date: 2026-10-23. An exact Hall hopping commutator proves coefficientwise positivity of the first geometric coefficient of the complete normalized native packet, for every finite rank and every source degree. The proof includes all rational thermal degrees and both remaining fugacities; it does not rely on a finite coefficient computation. Its positive boundary defect also sharpens the first-order result to normalization $(1-h)^{-r}$. Higher geometric coefficients and the full generic positivity conjecture remain open. The first-order proof and the listed second-current boundary formulas have been independently checked within the research team.

## Packet and statement

Use the actual packet from [the normalized positivity conjecture](ward-native-normalized-packet-conjecture-30.md):

$$
\mathcal S_{N,r}(q,h,u)
=\frac1{(h;h)_\infty}\int_{U(N)}
X_1^r\exp\!\left[\sum_{m\ge1}\frac1m
\left(1-\frac{(1-q^m)(1-u^m)}{1-h^m}\right)X_m\right]dU,
\qquad X_m=p_m(U)p_m(U^{-1}).
\tag{1}
$$

Write $\mathcal R_{N,r}(q,u)=\mathcal S_{N,r}(q,0,u)$ and $c=(1-q)(1-u)$. The exact first derivative established in [the first deformation note](ward-native-first-deformation-28.md) is

$$
[h]\mathcal S_{N,r}=\mathcal R_{N,r}-c\mathcal R_{N,r+1}.
\tag{2}
$$

Define the finite-rank defect

$$
\mathcal D_{N,r}
:=(r+1)\mathcal R_{N,r}-c\mathcal R_{N,r+1}.
\tag{3}
$$

The result is

$$
\boxed{\mathcal D_{N,r}\in\mathbb Z_{\ge0}[[q,u]],
\qquad N\ge1,\quad r\ge0.}
\tag{4}
$$

Consequently, for every integer $k\ge r$,

$$
\boxed{
[h]\frac{\mathcal S_{N,r}}{(1-h)^k}
=(k-r)\mathcal R_{N,r}+\mathcal D_{N,r}
\in\mathbb Z_{\ge0}[[q,u]].
}
\tag{5}
$$

In particular, (5) proves the $h^1$ coefficient of the proposed normalization with $k=2r$, at arbitrary thermal and Hall degree. The scalar normalization $(h;h)_\infty^{-1}$ in (1) is responsible for the first $\mathcal R_{N,r}$ term in (2).

## Exact hopping algebra

Represent a partition with at most $N$ parts by its occupation vector $m=(m_0,m_1,\ldots)$, where $m_a$ counts parts equal to $a$, including the zero parts. Then

$$
\sum_{a\ge0}m_a=N,
\qquad |m|:=\sum_{a\ge0}a m_a=|\nu|.
$$

On the unrestricted occupation basis, define local operators by

$$
b_a|m\rangle=\begin{cases}|m-e_a\rangle,&m_a>0,\\0,&m_a=0,\end{cases}
\qquad
b_a^\dagger|m\rangle=[m_a+1]_u|m+e_a\rangle,
\qquad [n]_u=\frac{1-u^n}{1-u}.
\tag{6}
$$

The dagger in (6) is an operator name; all identities are algebraic in the occupation basis. Define the diagonal operators $\mathsf n_a|m\rangle=m_a|m\rangle$. Operators at different sites commute, while

$$
b_ab_a^\dagger-u b_a^\dagger b_a=1,
\qquad
b_a^\dagger b_a=[\mathsf n_a]_u.
\tag{7}
$$

The exact rational finite Hall multiplication and adjoint matrices are

$$
M=\sum_{a\ge0}b_{a+1}^\dagger b_a,
\qquad
A=\sum_{a\ge0}b_a^\dagger b_{a+1}.
\tag{8}
$$

Both preserve total occupation $N$. Their entries are the destination-population $u$-integers from [the rational thermal resummation](ward-native-rational-p1-thermal-resummation-27.md#finite-hall-hopping-matrix), including the finite reverse hop into site zero.

Terms in the two sums (8) commute unless they act on the same bond. On that bond,

$$
\begin{aligned}
[b_a^\dagger b_{a+1},b_{a+1}^\dagger b_a]
&=[\mathsf n_a]_u[\mathsf n_{a+1}+1]_u
-[\mathsf n_{a+1}]_u[\mathsf n_a+1]_u\\
&=[\mathsf n_a]_u-[\mathsf n_{a+1}]_u.
\end{aligned}
$$

The occupation vector has finite support, so summing these differences telescopes exactly:

$$
\boxed{[A,M]=[\mathsf n_0]_u
=\frac{1-u^{\mathsf n_0}}{1-u}.}
\tag{9}
$$

## Thermal commutation identity

Keep the actual diagonal bath factor

$$
T|m\rangle=t_m|m\rangle,
\qquad
t_m=\frac{q^{|m|}}{(u;u)_{m_0}}.
\tag{10}
$$

Then the complete rational packet is the trace at fixed total occupation $N$:

$$
\mathcal R_{N,r}=\operatorname{Tr}_N(TA^rM^r).
\tag{11}
$$

Every forward hop raises $|m|$ by one. For a hop across bond $a\ge1$, $m_0$ is unchanged and the ratio of the destination to source bath weight is $q$. Across bond zero, the ratio is $q(1-u^{m_0})$. With

$$
M_0=b_1^\dagger b_0,
\qquad
J=M_0u^{\mathsf n_0},
\tag{12}
$$

the exact matrix identity is therefore

$$
\boxed{TM=q(M-J)T.}
\tag{13}
$$

The ordering in (12) matters: $u^{\mathsf n_0}$ is evaluated before the zero-site particle leaves. Formula (13) includes the complete zero-part denominator; replacing $T$ by a pure geometric thermal weight would omit its second term.

## Positive defect formula

Put $B=[A,M]$. The elementary commutator identity gives

$$
A^{r+1}M
=MA^{r+1}+\sum_{j=0}^{r}A^{r-j}BA^j.
$$

Multiplying by $M^r$, taking the trace with $T$, and using (13) and cyclicity yields

$$
(1-q)\mathcal R_{N,r+1}
=\sum_{j=0}^{r}\operatorname{Tr}_N(TA^{r-j}BA^jM^r)
-q\operatorname{Tr}_N(JTA^{r+1}M^r).
\tag{14}
$$

Cyclicity here is valid as a formal power-series identity: a fixed thermal degree has only finitely many occupation states, and the source words have fixed finite length. Substitution of $(1-u)B=1-u^{\mathsf n_0}$ into (14) proves the exact positive formula

$$
\boxed{
\begin{aligned}
\mathcal D_{N,r}
={}&\sum_{j=0}^{r}
\operatorname{Tr}_N\!\left(TA^{r-j}u^{\mathsf n_0}A^jM^r\right)\\
&+q\operatorname{Tr}_N\!\left(J\widetilde T A^{r+1}M^r\right),
\end{aligned}}
\tag{15}
$$

where the diagonal operator $\widetilde T$ may be defined by

$$
\widetilde T|m\rangle=
\begin{cases}
\displaystyle\frac{q^{|m|}}{\prod_{j=2}^{m_0}(1-u^j)}|m\rangle,&m_0\ge1,\\[6pt]
0,&m_0=0.
\end{cases}
\tag{16}
$$

Indeed, $J$ annihilates every state with $m_0=0$, and on the remaining states $\widetilde T=(1-u)T$. Hence $J\widetilde T=(1-u)JT$, as required to pass from (14) to (15).

Every matrix in each trace on the right of (15) has nonnegative coefficients: $A,M$ have $u$-integer entries, $u^{\mathsf n_0}$ has monomial entries, $J$ has nonnegative polynomial entries, and both bath operators (10), (16) have nonnegative series. Thus (15) proves (4), and then (2) gives (5). No individual generic Macdonald bath contribution has been declared positive.

## Second-current identity

There is also an exact local description of the next current. Set $a_j=b_{j+1}^\dagger b_j$ and let $E$ be multiplication by $e_2$. The Hall vertical-strip formula gives

$$
E=\sum_{i<j}a_i a_j+\frac1{1+u}\sum_i a_i^2.
\tag{17}
$$

The ordering $i<j$ in (17) is important; it prevents a newly moved particle from moving again in the same vertical strip. The denominator $1+u$ divides the entries of $a_i^2$. This is the degree-two case of the ordered hopping hierarchy in [van Diejen and Emsiz, equations (3.1)–(3.2)](https://arxiv.org/pdf/1308.2237#page=3), specialized to the half lattice and written in the present Hall parameter $u$.

Since $[A,a_i]=[\mathsf n_i]_u-[\mathsf n_{i+1}]_u$, direct telescoping in (17) gives $[A,E]=BM$. Thus multiplication by $p_2$ satisfies

$$
\begin{aligned}
P:=M_{p_2}&=M^2-2E\\
&=\sum_{a\ge0}b_{a+2}^\dagger u^{\mathsf n_{a+1}}b_a
-\frac{1-u}{1+u}\sum_{a\ge0}(b_{a+1}^\dagger)^2b_a^2,\\
[A,P]&=MB-BM=M_0u^{\mathsf n_0-1},\\
[P^{\dagger_N},M]&=A_0u^{\mathsf n_0},
\qquad A_0=b_0^\dagger b_1.
\end{aligned}
\tag{18}
$$

In the third line, $M_0$ vanishes unless $\mathsf n_0\ge1$, so no negative exponent occurs in a nonzero matrix entry. Both mixed commutators in (18) are coefficientwise positive boundary hops, although $P$ itself is signed.

The self-commutator is diagonal:

$$
\boxed{
[P^{\dagger_N},P]
=[\mathsf n_0]_u
+u^{2\mathsf n_0}[\mathsf n_1]_u
+\frac{(1-u)^2}{1+u}
[\mathsf n_0]_u[\mathsf n_0-1]_u.
}
\tag{19}
$$

The last term is taken to be zero for $\mathsf n_0<2$. One way to prove (19) is to extend the same Hall hopping hierarchy to the full integer lattice, where the two currents are multiplication by $p_2(Z)$ and $p_2(Z^{-1})$ and commute. Compression to configurations supported on the nonnegative lattice leaves only a lowering move outside that lattice followed by a return. Formula (18) permits exactly three such types: one particle moves from $0$ to $-2$, one from $1$ to $-1$, or two from $0$ to $-1$. Their respective return products are the three displayed terms in (19); each outside type has a unique returning inside configuration. This also proves diagonality.

The right side of (19) is not coefficientwise positive by itself. On a state with $m_0=2,m_1=0$ it equals $2-u+u^2$. Thus the successful first-current proof cannot extend by simply declaring each higher-current commutator positive.

## Higher-order gap

For $c_2=(1-q^2)(1-u^2)$, expanding the complete scalar normalization and all modes of (1) gives the exact second coefficient of the proposed normalization:

$$
\begin{aligned}
[h^2]\frac{\mathcal S_{N,r}}{(1-h)^{2r}}
={}&(2r^2+3r+2)\mathcal R_{N,r}
-(2r+2)c\mathcal R_{N,r+1}\\
&+\frac{c^2}{2}\mathcal R_{N,r+2}
-\frac{c_2}{2}\mathcal R_N[p_1^rp_2,p_1^rp_2].
\end{aligned}
\tag{20}
$$

Here $\mathcal R_N[F,G]$ is the full rational thermal functional with paired sources $F,G$. The $X_1^2$ and $X_2$ terms in (20) must remain combined: individual mixed cycle packets need not be coefficientwise nonnegative even at $h=0$. Multiplying the positive defects (15) by $c$ also does not preserve coefficient positivity, since $c$ has signed coefficients.

Equations (18)–(19) locate the next boundary terms but do not supply a positive reorganization of the complete expression (20). The first-order theorem therefore does not prove the full series in $h$, and no all-order extension or consequence for the original entropy proposition is claimed here.
