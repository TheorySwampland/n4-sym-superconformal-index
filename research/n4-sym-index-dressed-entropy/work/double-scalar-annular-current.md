# Pure annular attached current

Date: 2026-10-18. The complete auxiliary product chain has an exact representation using only closed annular boundary differences. The representing polynomial is the relevant Abel–Goncharov polynomial, rather than a power of one annular difference. Its normalized coefficient mass is at most $2^{D-1}$. This removes residual inner-circle factors algebraically, but does not yet justify separate angular-sector norms or discard unanchored auxiliary components. The new deduction awaits independent review.

## Contour convention

Use the kernel and source assumptions of [double-scalar-outward-current.md](double-scalar-outward-current.md), and the chain $L_D$ of [double-scalar-auxiliary-stop.md](double-scalar-auxiliary-stop.md). In particular,

$$
1<q_{\min}\le |t|,|u|\le q_{\max},\qquad
\frac{v_{\max}}{v_{\min}}<q_{\min},
$$

$$
\frac{v_{\max}}{q_{\min}}<R_-<v_{\min},\qquad
R_0>v_{\max},\qquad
R_j>q_{\max}R_{j-1}\quad(1\le j\le D).
\tag{1}
$$

Write $b=C_-$ and $c_j=C_j$ for the positively oriented circles with these radii, and define the closed annular boundary chain

$$
A_j=C_j-C_-.
\tag{2}
$$

The source is holomorphic on a fixed neighborhood of the required product annulus. It is enough that it be symmetric in the auxiliary variables; the frozen roots may be treated as parameters. Products of circle symbols below are evaluated against the symmetric differential form

$$
\Omega_D(X;V)=K_{D\mid r}(X;V)F(V;X)\,d\mu(X).
$$

Thus the assignment of a displayed contour multiset to the auxiliary labels is immaterial for its period. Equivalently, every polynomial identity can be interpreted after symmetrizing its labeled product chains.

## Polynomial identity

Define $P_0=1$ and

$$
\boxed{
P_n(c_1,\ldots,c_n)
=-\sum_{d=0}^{n-1}(-1)^{n+d}\binom nd
P_d(c_1,\ldots,c_d)c_n^{n-d}.
}
\tag{3}
$$

The collective chain satisfies the corresponding recurrence with an extra initial term:

$$
L_n(b;c_1,\ldots,c_n)
=(-1)^n b^n
-\sum_{d=0}^{n-1}(-1)^{n+d}\binom nd
L_d(b;c_1,\ldots,c_d)c_n^{n-d}.
\tag{4}
$$

Two polynomial expansions will be useful:

$$
L_n(b;c_1,\ldots,c_n)
=\sum_{k=0}^n(-b)^k\binom nk
P_{n-k}(c_{k+1},\ldots,c_n),
\tag{5}
$$

$$
P_n(c_1-b,\ldots,c_n-b)
=\sum_{k=0}^n(-b)^k\binom nk
P_{n-k}(c_1,\ldots,c_{n-k}).
\tag{6}
$$

Equation (5) follows directly by substituting the induction hypothesis into (4) and using $\binom nd\binom dk=\binom nk\binom{n-k}{d-k}$.

For (6), set

$$
G_n(x;c_1,\ldots,c_n)
=\sum_{d=0}^n(-1)^d\binom nd
P_d(c_1,\ldots,c_d)x^{n-d}.
$$

Then $G_0=1$, $G_n'=nG_{n-1}$, and (3) says $G_n(c_n)=0$. These conditions determine the polynomials recursively. Translation of $x$ and every node gives

$$
G_n(x;c_1-b,\ldots,c_n-b)
=G_n(x+b;c_1,\ldots,c_n).
$$

Evaluate at $x=0$ to obtain (6). This is the required Abel–Goncharov translation relation; no identity between the formal chains (5) and (6) is claimed.

## Equality of period

For each $k$, the corresponding summands of (5) and (6) have equal periods:

$$
\int b^kP_{D-k}(c_{k+1},\ldots,c_D)\,\Omega_D
=\int b^kP_{D-k}(c_1,\ldots,c_{D-k})\,\Omega_D.
\tag{7}
$$

To prove this, keep the $k$ inner-circle variables fixed on $C_-$. In each monomial, simultaneously move every remaining contour level $C_{k+i}$ to $C_i$, preserving equal levels and their strict ordering. One explicit homotopy uses

$$
\log R_i(s)=(1-s)\log R_{k+i}+s\log R_i,
\qquad 0\le s\le1.
$$

Every positive level stays outside $R_1>q_{\max}v_{\max}$. Hence it stays outside all root poles and all scalar translates of the inner-circle variables. Distinct positive levels remain separated by a ratio greater than $q_{\max}$, while equal-level ratios have modulus one. No auxiliary pair divisor is crossed. Source holomorphy supplies the remaining deformation condition. This proves (7), including for sources that couple all variables.

Combining (5)–(7) with the exact product-chain representation yields

$$
\boxed{
\int_{P_D(A_1,\ldots,A_D)}\Omega_D
=\int_{L_D}\Omega_D
=D!\,a_D^{(r)}[F](V).
}
\tag{8}
$$

The first examples are

$$
P_1(A_1)=A_1,
$$

$$
P_2(A_1,A_2)=2A_1A_2-A_2^2,
$$

$$
P_3(A_1,A_2,A_3)
=6A_1A_2A_3-3A_1A_3^2-3A_2^2A_3+A_3^3.
\tag{9}
$$

For $D=2$, the discrepancy between the original formal chain and $P_2$ is $2C_-(C_1-C_2)$. Its period vanishes because the shell variable has no root or scalar-translated inner-circle pole between $C_1$ and $C_2$. Equation (7) is the general form of that observation.

## Coefficient count

For a composition $n_1+\cdots+n_k=D$, write $s_j=n_1+\cdots+n_j$. Iterating (3) gives

$$
P_D(A_1,\ldots,A_D)
=\sum_{k=1}^D\ \sum_{\substack{n_1+\cdots+n_k=D\\n_j\ge1}}
(-1)^{D+k}\frac{D!}{n_1!\cdots n_k!}
\prod_{j=1}^k A_{s_j}^{n_j}.
\tag{10}
$$

Equivalently, sum over ordered set partitions $(B_1,\ldots,B_k)$ of the labeled auxiliary set, with sign $(-1)^{D+k}$ and contour level $s_j=|B_1|+\cdots+|B_j|$ on the labels in $B_j$.

The coefficient mass before expanding each annular difference is

$$
S_D=\sum_{k=1}^D k!\left\{\!\begin{matrix}D\\k\end{matrix}\!\right\}
\le D!\,2^{D-1}.
\tag{11}
$$

The inequality encodes an ordered set partition by a permutation and a set of cuts. Thus $S_D/D!\le2^{D-1}$. Expanding every $A_j=C_j-C_-$ introduces at most another factor $2^D$. These are coefficient bounds, not bounds on the periods.

## Angular boundary

An annular difference is a sum of the closed boundaries of any finite angular-sector subdivision of its annulus. At the one-variable chain level, all shared radial faces cancel exactly. This observation does not yet provide an admissible product contour for the meromorphic $D$-variable kernel. Sector-product boundaries can meet auxiliary scalar divisors; a joint indentation and its residue tubes must be supplied before evaluating the subdivided product current.

Nor do unanchored auxiliary components vanish term by term in (10). Already at $D=2$ and with no original roots, separate annular products can have nonzero periods, although their combination $2A_1A_2-A_2^2$ has zero period by (8). Any local removal of an unanchored component must preserve this signed combination and its angular faces.

Consequently (8) removes the inner-circle remainder exactly, and (11) gives an acceptable initial combinatorial mass. It does not yet establish a local phase-product representation with uniform pole separation. The next required step is a common angular subdivision and deformation of the complete polynomial current, retaining the side faces and all scalar-pole correction tubes before applying phase-capacity or norm estimates.
