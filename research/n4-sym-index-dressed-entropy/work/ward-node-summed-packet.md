# Summed boundary packet at the original node

Date: 2026-10-20. Summing the admissible Gaussian-binomial row packets of the complete node eigenvalue over every row gives an entire two-dimensional lattice product. Its order-\(D\) coefficient decays as \(\exp[-cD^{3/2}+O(D)]\), uniformly in the base partition and native rank. The packets vanish for \(D>N\), and their sum over all native ranks is finite for a nonempty base partition. Consequently a source reconstruction with polynomial cost in source degree per packet order would have only \(\exp[O(\log^3(r+2))]\) growth. Such a reconstruction is not established here. In particular, a coupled inverse-Pieri transfer length is not the packet order. The new deductions below await independent review.

## Packet and entire majorant

Use the complete eigenvalues and row packets from [the boundary-eigenvalue note](ward-node-boundary-eigenvalue.md):

\[
\mathcal A_\lambda(\xi;q,u)
=\sum_{N\ge0}\xi^N a_{N,\lambda}(q,u),
\qquad
\mathcal D_{i,d}
=\prod_{a=0}^{d-1}(q^a-E_i),
\tag{1}
\]

where \(E_i\) adds one box to row \(i\). Extend \(\lambda\) by zero parts. Let \(\mathscr A(\lambda)\) be the set of finitely supported vectors \(\mathbf d=(d_i)_{i\ge1}\) of nonnegative integers for which every \(\lambda+\mathbf e\), \(0\le e_i\le d_i\), remains a partition. Equivalently,

\[
\lambda_i+d_i\le\lambda_{i-1}
\quad\text{for every active row }i>1.
\tag{2}
\]

Put \(D=|\mathbf d|=\sum_i d_i\), \(\mathcal D_{\mathbf d}=\prod_i\mathcal D_{i,d_i}\), and

\[
\mathcal S_{N,D}(\lambda;Q,U)
=
\sum_{\substack{\mathbf d\in\mathscr A(\lambda)\\|\mathbf d|=D}}
\|\mathcal D_{\mathbf d}a_{N,\lambda}\|_{Q,U}.
\tag{3}
\]

For \(0\le Q,U<1\), write

\[
\mathcal B(Q,U)
=\prod_{\substack{a,b\ge0\\a+b>0}}
(1-Q^aU^b)^{-1},
\qquad c_*=1+QU.
\]

The completed packet estimate gives

\[
\|\mathcal D_{\mathbf d}a_{N,\lambda}\|_{Q,U}
\le
\mathcal B(Q,U)
\prod_i
Q^{d_i\lambda_i+\binom{d_i}{2}}
U^{(i-1)d_i}
(-QU;Q)_{d_i},
\qquad
\mathcal D_{\mathbf d}a_{N,\lambda}=0\quad(D>N).
\tag{4}
\]

Define the entire function

\[
\boxed{
\mathcal F_{Q,U}(z)
=\prod_{a,b\ge0}(1+c_*zQ^aU^b)
=\sum_{D\ge0}g_D(Q,U)z^D.
}
\tag{5}
\]

The product is locally uniformly convergent because
\(\sum_{a,b}Q^aU^b=((1-Q)(1-U))^{-1}<\infty\). Its coefficients are nonnegative.

Drop the factor \(Q^{d_i\lambda_i}\le1\), enlarge the admissible vectors to all finitely supported nonnegative vectors, and use \((-QU;Q)_d\le c_*^d\). Euler's \(q\)-binomial identity supplies the coefficientwise inequality

\[
\sum_{d\ge0}Q^{\binom d2}x^d
\preceq
\sum_{d\ge0}\frac{Q^{\binom d2}x^d}{(Q;Q)_d}
=(-x;Q)_\infty.
\tag{6}
\]

Apply (6) in each row, with \(x=c_*zU^{i-1}\). This proves

\[
\boxed{
\mathcal S_{N,D}(\lambda;Q,U)
\le\mathcal B(Q,U)g_D(Q,U),
\qquad
\mathcal S_{N,D}(\lambda;Q,U)=0\quad(D>N),
}
\tag{7}
\]

uniformly in the partition, its number of rows, its degree, and native rank. Thus for every real \(t\ge0\),

\[
\boxed{
\sum_{D=0}^N t^D\mathcal S_{N,D}(\lambda;Q,U)
\le
\mathcal B(Q,U)\sum_{D=0}^N g_D(Q,U)t^D
\le
\mathcal B(Q,U)\mathcal F_{Q,U}(t).
}
\tag{8}
\]

This is an estimate of the full collection of admissible packets, not a count of separately estimated spectral projectors.

## Decay in packet order

Suppose \(0<Q,U<1\), and put

\[
\alpha=\log(1/Q),\qquad
\beta=\log(1/U),\qquad
c_0=2e^{-3/2}\sqrt{\alpha\beta}.
\tag{9}
\]

There is a finite \(C_0=C_0(Q,U)\) such that

\[
\boxed{
g_D(Q,U)
\le \exp[-c_0D^{3/2}+C_0D],
\qquad D\ge0.
}
\tag{10}
\]

Here is a direct proof with an explicit permissible constant. Let \(w_{a,b}=Q^aU^b\), so \(g_D=c_*^D e_D(w)\). For \(0<p\le1\), subadditivity of the \(p\)-th power and the multinomial expansion imply

\[
e_D(w)^p
\le e_D(w^p)
\le\frac1{D!}
\left(\sum_{a,b\ge0}w_{a,b}^p\right)^D
=\frac1{D!}
\left[\frac1{(1-Q^p)(1-U^p)}\right]^D.
\tag{11}
\]

The inequality \(1-e^{-x}\ge x/(1+x)\) gives
\[
\log\frac1{(1-Q^p)(1-U^p)}
\le-\log(\alpha\beta)-2\log p+(\alpha+\beta)p.
\]
Together with \(\log D!\ge D\log D-D\), (11) yields

\[
\log g_D
\le
\frac Dp\bigl[1-\log(\alpha\beta Dp^2)\bigr]
+D(\log c_*+\alpha+\beta).
\tag{12}
\]

When \(D\ge e^3/(\alpha\beta)\), choose \(p=e^{3/2}/\sqrt{\alpha\beta D}\le1\). The bracket in (12) is then \(-2\), proving (10) with \(C_0=\log c_*+\alpha+\beta\) in this range.

For smaller positive \(D\), the bound
\[
g_D\le
\left[\frac{c_*}{(1-Q)(1-U)}\right]^D
\]
and \(c_0\sqrt D\le2\) handle the remaining values. Thus one may take

\[
C_0=
\max\left\{
\log c_*+\alpha+\beta,\,
\log\frac{c_*}{(1-Q)(1-U)}+2
\right\}.
\tag{13}
\]

The value \(D=0\) gives \(g_0=1\). If a radius is zero, the exact product (5) and bound (7) still apply; a bound of the form (10) also follows by increasing that radius to any fixed positive value below one.

## Rank sum and boundary refinement

For \(\lambda\ne\varnothing\), the completed packet denominator contains no lattice origin. Every denominator site is distinct, including the sites added by the packet. Therefore one may set the grand radius to one before estimating the packet numerator. The proof of (4) then bounds the sum of its coefficient norms over all ranks, rather than just one coefficient. Repeating (6) gives

\[
\boxed{
\sum_{N\ge0}\mathcal S_{N,D}(\lambda;Q,U)
\le\mathcal B(Q,U)g_D(Q,U),
\qquad \lambda\ne\varnothing.
}
\tag{14}
\]

In particular,
\[
\sum_{N\ge0}\sum_{D\ge0}
t^D\mathcal S_{N,D}(\lambda;Q,U)
\le\mathcal B(Q,U)\mathcal F_{Q,U}(t).
\tag{15}
\]
The vacuum base is excluded from (14)–(15) because its completed denominator retains \(1-\xi\). It remains covered by the fixed-rank bound (8).

For a more local rank estimate, retain the boundary weight
\[
w_\lambda=\max_{0\le i\le\ell(\lambda)}
Q^{\lambda_{i+1}}U^i<1
\qquad(\lambda\ne\varnothing).
\]
For \(0<\theta<1\), every augmented denominator site has weight at most \(w_\lambda\). The boundary estimate at grand radius \(w_\lambda^{-(1-\theta)}\) therefore gives

\[
\mathcal S_{N,D}(\lambda;Q,U)
\le
\mathcal B(Q^\theta,U^\theta)
w_\lambda^{(1-\theta)(N-D)}
g_D(Q,U),
\qquad N\ge D.
\tag{16}
\]

Consequently,

\[
\boxed{
\sum_{D=0}^N t^D\mathcal S_{N,D}(\lambda;Q,U)
\le
\mathcal B(Q^\theta,U^\theta)
w_\lambda^{(1-\theta)N}
\sum_{D=0}^N
g_D(Q,U)\bigl(tw_\lambda^{-(1-\theta)}\bigr)^D.
}
\tag{17}
\]

The sum in (17) can be bounded by the entire function (5), or left truncated when retaining the relation \(D\le N\) is more useful. If the base partition has Durfee size \(d\), then \(w_\lambda\le\max(Q,U)^d\); the exact boundary weight is often sharper.

## Conditional source cost

Equation (10) implies an explicit growth bound for the entire product. Let
\[
L(t)=\max\{0,C_0+\log t\}\quad(t>0),
\qquad
K_{c_0}=\sum_{D\ge0}e^{-c_0D^{3/2}/2}<\infty.
\]
The elementary maximization
\[
\sup_{x\ge0}\left(Lx-\frac{c_0}{2}x^{3/2}\right)
=\frac{16L^3}{27c_0^2}
\]
gives

\[
\boxed{
\sum_{D=0}^N g_Dt^D
\le
\min\left\{
(N+1)e^{NL(t)},\,
K_{c_0}\exp\!\left(\frac{16L(t)^3}{27c_0^2}\right)
\right\}.
}
\tag{18}
\]

The value \(t=0\) gives one directly.

For precision, a sufficient source reconstruction would be an inequality, proved for the actual matrix or contracted source \(T_{N,r}\), of the form

\[
\|T_{N,r}\|
\le
A_N
\sum_{D=0}^N t_r^D
\sup_\lambda\mathcal S_{N,D}(\lambda;Q,U),
\qquad
t_r=C(r+2)^b,
\tag{19}
\]

where \(b,C\) depend only on the strict parameter radii and \(A_N\) has an allowed rank dependence. This condition includes any sum over base partitions and all reconstruction operators; these costs cannot be omitted by merely using a uniform bound for one base partition.

If (19) holds, (7) and (18) prove

\[
\boxed{
\|T_{N,r}\|
\le A_N A(Q,U)
\exp\!\bigl(C(Q,U,b,C)\log^3(r+2)\bigr).
}
\tag{20}
\]

Thus polynomial loss per actual packet order is affordable, even with no fixed row-count restriction. The sharper truncated bound in (18) also retains the alternative cost \(O(N\log(r+2))+\log(N+1)\). When \(\log A_N=o(N^2)\), (20) has the degree-subexponential and subquadratic-rank form sufficient for the thermal transfer in [the thermal skew-trace note](ward-node-thermal-skew-trace.md). This last implication is conditional on the reconstruction (19), which is not proved here.

## Transfer order is different

The independent row packets in (1) change partition size. Inverse-Pieri transitions instead transfer boxes between rows while preserving size. Their distance cannot be substituted for \(D\) in (7) or (19).

A concrete example already occurs at native rank one. Let \(T\) follow
\[
(4)\longmapsto(3,1)\longmapsto(2,2).
\]
The exact first complete eigenvalue is
\[
a_{1,\lambda}
=\frac{1-qu}{1-q}\sum_{i\ge1}u^{i-1}q^{\lambda_i}.
\]
Along this transfer sequence the first two ordinates scale by \(q^{-1}\) and \(q\), respectively, while the tail is unchanged. Hence

\[
\boxed{
(1-T)(q-T)a_{1,(4)}
=q^2(1-qu)(1-q^2)\ne0.
}
\tag{21}
\]

A genuine order-two addable-row packet vanishes at \(N=1\), by (4). The nonzero expression (21) shows that a two-step compensated transfer is a different operation, even with the same Gaussian-binomial weights. A valid application to the full source must construct and bound the coupled packet decomposition, rather than identify its order with the raw transfer length.
