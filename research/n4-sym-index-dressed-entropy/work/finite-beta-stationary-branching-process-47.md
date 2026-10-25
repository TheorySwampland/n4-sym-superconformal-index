# Stationary branching process and coupling tilt

Date: 2026-10-25. Batch 47, baseline `6ef4c95`. The positive stationary coefficient equations define an exact branching process. Its mean offspring matrix is similar to the stationary optical feedback matrix. The retained residual defines a single probability law at the root, so different paths are aggregated without assigning the residual independently to each one.

For coprime color counts, every finite residual tree has \(kq\) minority constant leaves, \(nq\) majority monic leaves, and exactly \(lq-2\) optical internal vertices. This gives a uniform comparison of its coefficient weight at \(\delta>0\) with its weight at \(\delta=0\). At \(\delta=t/l^2\), the comparison is at most an exponential factor \(e^{2tq}\). It reduces control of the critical residual to a specific lower bound on the zero-coupling series at a fixed fraction of its convergence radius.

That lower bound, a finite expected tree size at the physical target, and the corresponding positive-frequency weighted estimate remain unproved. The construction is a general process representation and a quantitative transport theorem, not an endpoint M-matrix conclusion.

The [entry](../ENTRY.md) was reread in full. Inputs are the [positive coefficient equation](finite-beta-escape-positive-coefficient-schur-44.md), [general cycle rooting](finite-beta-optical-cycle-stationary-rooting-46.md), and [uniform two-cycle sum](finite-beta-optical-two-cycle-sum-46.md). The two-cycle theorem is used as established context and is not rerun. This is a new analytic derivation, with no computation or independent review.

## Positive production equation

Let \(1\le n\le k\), \(l=n+k\), and write

\[
A(z)=z^n-\sum_{i=0}^{n-1}a_i z^i,
\qquad B(z)=z^k+\sum_{j=1}^{k-1}b_jz^j-1,
\qquad a_i,b_j\ge0,
\tag{1}
\]

with terminal coefficients \(a_0=\eta>0\), \(b_k=1\). Take

\[
\lambda=1+\delta,\qquad 0\le\delta<\frac1{2k},\qquad c=\lambda l.
\tag{2}
\]

The optical coordinate set is

\[
I=\{1,\ldots,n-1,n+1,\ldots,l-1\},
\]

and its variables and positive stationary pivots are

\[
x_v=
\begin{cases}a_v,&v<n,\\b_{v-n},&v>n,\end{cases}
\qquad
d_v=\begin{cases}
v(n-v-k\delta),&v<n,\\
(l-v)(v-n-n\delta),&v>n.
\end{cases}
\tag{3}
\]

For \(i<n\), \(1\le j\le k\), define

\[
F_\delta(i,j)=
-\bigl[(i+j)(i+j-l)+\lambda(ki-nj)\bigr].
\tag{4}
\]

If \(v=i+j\in I\), its production coefficient is

\[
\kappa_v(i,j;\delta)=\frac{F_\delta(i,j)}{d_v}
=\begin{cases}
1+cj/d_v,&v<n,\\
1+c(n-i)/d_v,&v>n.
\end{cases}
\tag{5}
\]

All these coefficients are positive. The optical stationary equations are the positive polynomial fixed-point system

\[
\boxed{
x_v=T_{\eta,\delta,v}(x)
=\sum_{i+j=v}\kappa_v(i,j;\delta)a_i b_j,
\qquad v\in I.
}
\tag{6}
\]

Each monomial has two ordered children: the minority coefficient \(a_i\) and the majority coefficient \(b_j\). The children \(a_0=\eta\) and \(b_k=1\) are terminal leaves; all other children are optical variables.

The positive part of the retained residual is

\[
\overline R_{\eta,\delta}(x)
=\sum_{p=1}^n W_p(\delta)a_{n-p}b_p,
\qquad
W_p(\delta)=\lambda lp-nk\delta>0.
\tag{7}
\]

An actual stationary cell satisfies the additional equation

\[
\boxed{\overline R_{\eta,\delta}(x)=nk\delta.}
\tag{8}
\]

The optical fixed-point system (6) alone does not impose (8).

## Positivity in the coprime catalog

When \(\gcd(n,k)=1\), every nonnegative solution of (6) with \(\eta>0\) has strictly positive optical coordinates. To see this, let \(S\) be the set of positive minority deficits \(p\), meaning \(a_{n-p}>0\), and let \(T\) be the set of positive majority degrees \(j\), meaning \(b_j>0\). Initially \(n\in S\) and \(k\in T\). Equation (6) and positivity of (5) imply

\[
p\in S,\ j\in T,\ p>j\ \Longrightarrow\ p-j\in S,
\qquad
j>p\ \Longrightarrow\ j-p\in T.
\tag{9}
\]

The subtractive Euclidean algorithm therefore puts \(\gcd(n,k)=1\) in both sets. Repeated subtraction of that one gives every allowed deficit and degree. Thus all divisions by \(x_v\) below are legitimate in the coprime catalog.

The case \(n=1\) has only a triangular majority optical block and needs no branching stability estimate. For \(n\ge2\), the mean graph described below is irreducible: every minority vertex connects to the smallest majority optical vertex, that vertex connects back to every minority vertex, higher majority vertices can descend one degree at a time, and the highest minority vertex can reach each majority vertex.

## Exact offspring law

At a positive solution of (6), let an individual of optical type \(v\) choose the production \((i,j)\), \(i+j=v\), with probability

\[
\boxed{
\pi_v(i,j)=
\frac{\kappa_v(i,j;\delta)a_i b_j}{x_v}.
}
\tag{10}
\]

Equation (6) makes these probabilities sum to one. The individual produces the two ordered children specified above, and terminal children stop reproducing. Thus each individual has zero, one, or two optical children.

Let \(J=T'_{\eta,\delta}(x)\) be the optical derivative and \(X=\operatorname{diag}(x_v)\). The mean offspring matrix \(\mathsf B\), with parent type as row and child type as column, is exactly

\[
\boxed{\mathsf B=X^{-1}JX.}
\tag{11}
\]

Indeed, differentiating a monomial with respect to one of its optical factors and multiplying by that child's value divided by its parent's value gives precisely the production probability (10).

If \(D=\operatorname{diag}(d_v)\), and the stationary optical block is \(\mathcal M_0=D-\mathcal A_0\), then

\[
J=D^{-1}\mathcal A_0,
\qquad
N_0=\mathcal A_0D^{-1}=DJD^{-1}.
\tag{12}
\]

Here \(N_0\) is the column-normalized feedback matrix. Consequently

\[
\boxed{
\rho(\mathsf B)=\rho(N_0),
\qquad
\mathcal M_0\text{ is a nonsingular M-matrix}
\Longleftrightarrow\rho(\mathsf B)<1.
}
\tag{13}
\]

This is an exact equivalence with subcritical mean reproduction, rather than a bound obtained by summing individual cycles.

For an actual cell satisfying (8), the root chooses its residual production with the single probability law

\[
\boxed{
\pi_*(p)=\frac{W_p(\delta)a_{n-p}b_p}{nk\delta}.
}
\tag{14}
\]

Each root again has a minority and a majority child. Formula (14) assigns the residual budget once. All later branching uses (10), so paths that share an initial residual monomial are handled by the same probability space.

## Minimal solution and extinction

Hold \(\eta,\delta\) fixed. If a positive solution \(x\) exists, monotone iteration

\[
x^{(0)}=0,\qquad x^{(m+1)}=T_{\eta,\delta}(x^{(m)})
\tag{15}
\]

is bounded above by \(x\), and converges to the least nonnegative fixed point \(x^{\min}\). The extinction generating map of (10) is

\[
G_v(z)=\frac{T_{\eta,\delta,v}(Xz)}{x_v},
\]

where terminal values remain fixed. Therefore its extinction probability vector is exactly

\[
\boxed{q_v=\frac{x_v^{\min}}{x_v}.}
\tag{16}
\]

The probability that the residual-root tree is finite is

\[
\boxed{
q_*=
\frac{\overline R_{\eta,\delta}(x^{\min})}{nk\delta}.
}
\tag{17}
\]

Thus an actual minimal solution has extinction probability one. A nonminimal solution can have a positive probability of an infinite tree; existence of a positive stationary cell alone does not establish subcriticality.

At a positive least fixed point, \(\rho(J)\le1\). For a direct proof in the irreducible case, suppose \(Jv=\rho v\) with \(v>0\) and \(\rho>1\). Since \(T\) is quadratic,

\[
T(x-\epsilon v)=x-\epsilon\rho v+O(\epsilon^2)
\le x-\epsilon v
\]

for small positive \(\epsilon\). Monotone iteration below this positive supersolution produces a fixed point smaller than the least one, a contradiction. This argument allows \(\rho(J)=1\). Critical extinction with infinite mean tree size is exactly the remaining distinction.

## Charge and finite tree size

Assign charge \(n-i\) to a minority coefficient \(a_i\), charge \(-j\) to a majority coefficient \(b_j\), and charge zero to the residual root. Every production conserves charge, since its two child charges sum to

\[
(n-i)-j=n-(i+j),
\]

the charge of its parent. The two terminal charges are \(n\) for \(a_0\) and \(-k\) for \(b_k\). Hence a finite residual tree has leaf counts satisfying

\[
nL_A=kL_B.
\tag{18}
\]

For coprime \(n,k\), this means

\[
\boxed{
L_A=kq,\qquad L_B=nq,\qquad q\ge1.
}
\tag{19}
\]

Every internal vertex has exactly two children when terminal leaves are included. A finite tree with \(lq\) leaves therefore has \(lq-1\) internal vertices. One is the retained residual root; the remaining number of optical internal vertices is

\[
\boxed{V_O=lq-2.}
\tag{20}
\]

No probabilistic assumption is needed for this count. In particular, it remains true for every tree in a coefficient expansion before imposing the residual equation.

## Positive residual series and mean size

Expanding (6) by iteration gives rooted ordered trees with positive production weights. For fixed leaf counts, the number of vertices is fixed by (20), so there are only finitely many labeled trees contributing to each coefficient. The minimal residual series consequently has the form

\[
\boxed{
\mathscr R_\delta(\eta)
:=\overline R_{\eta,\delta}(x^{\min})
=\sum_{q\ge1}C_q(\delta)\eta^{kq},
\qquad C_q(\delta)\ge0.
}
\tag{21}
\]

On a convergent minimal branch this is the actual positive residual. For a finite tree, multiplying (10) and (14) cancels every internal coefficient value. Its probability is its unnormalized tree weight divided by \(nk\delta\). Thus the finite-tree mass at an actual cell is \(\mathscr R_\delta(\eta)/(nk\delta)\), recovering (17).

At an actual minimal cell, this is a probability distribution on finite trees. Differentiation with respect to \(\eta\), with \(\delta\) fixed, counts minority leaves. By (19)–(20),

\[
\boxed{
\mathbb E V_O=
\frac lk\frac{\eta\mathscr R'_\delta(\eta)}{\mathscr R_\delta(\eta)}-2.
}
\tag{22}
\]

The identity permits the value \(+\infty\), by monotone convergence. If \(\mathbf r\) is the root's expected optical offspring row vector, then in the subcritical case it is also

\[
\mathbb E V_O=\mathbf r(I-\mathsf B)^{-1}\mathbf1.
\tag{23}
\]

In the irreducible case the root reaches the critical component, so \(\rho(\mathsf B)=1\) gives infinite mean size. Thus a finite bound on the logarithmic derivative in (22) would establish the stationary endpoint M-matrix property. No such bound is supplied here.

## Uniform coupling tilt of every tree

Define

\[
Q_\delta=\frac{1+\delta}{1-k\delta},
\qquad
g_\delta=1+\delta-\frac{nk\delta}{l}>0.
\tag{24}
\]

Every optical production coefficient satisfies

\[
\boxed{
\kappa_v(i,j;0)
\le\kappa_v(i,j;\delta)
\le Q_\delta\kappa_v(i,j;0).
}
\tag{25}
\]

For the lower inequality, the expression \(1+cs/d_v\) in (5) increases with \(\delta\). For the upper inequality, \(c(\delta)/c(0)=1+\delta\), and
\(d_v(\delta)/d_v(0)\ge1-k\delta\), in either color. The constant one obeys the same comparison because \(Q_\delta\ge1\).

The residual root weight has the sharper bounds

\[
\boxed{
g_\delta\le\frac{W_p(\delta)}{W_p(0)}
=1+\delta-\frac{nk\delta}{lp}
\le1+\delta.
}
\tag{26}
\]

Apply (25) at the exactly \(lq-2\) optical vertices and (26) at the root. Summing over the finite set of trees of leaf count \(q\) gives

\[
\boxed{
g_\delta C_q(0)
\le C_q(\delta)
\le(1+\delta)Q_\delta^{lq-2}C_q(0).
}
\tag{27}
\]

Equivalently, as inequalities of nonnegative power series,

\[
\boxed{
g_\delta\mathscr R_0(\eta)
\le\mathscr R_\delta(\eta)
\le(1+\delta)Q_\delta^{-2}
\mathscr R_0\!\left(\eta Q_\delta^{l/k}\right).
}
\tag{28}
\]

This compares all residual trees at once and retains their shared production structure.

## Radius and critical residual reduction

Let \(x=\eta^k\), and write \(R_\delta(x)=\sum_{q\ge1}C_q(\delta)x^q\). Suppose its zero-coupling convergence radius satisfies \(0<x_c(0)<\infty\). Then (27) proves

\[
\boxed{
\frac{x_c(0)}{Q_\delta^l}\le x_c(\delta)\le x_c(0).
}
\tag{29}
\]

Define the critical series value by the monotone limit
\(R_{\rm crit}(\delta)=\lim_{x\uparrow x_c(\delta)}R_\delta(x)\), allowing \(+\infty\). Positivity and (28) imply

\[
\boxed{
R_{\rm crit}(\delta)
\ge g_\delta R_0\!\left(\frac{x_c(0)}{Q_\delta^l}\right).
}
\tag{30}
\]

This is a lower bound in terms of the zero-coupling series at an interior fraction of its own radius. It is not a lower bound by a numerical constant uniform in the color counts.

At \(\delta=t/l^2\) with \(k\delta\le1/2\),

\[
l\log Q_\delta
\le l(\delta+2k\delta)
=\frac{(1+2k)t}{l}\le2t.
\tag{31}
\]

Therefore

\[
\boxed{
R_{\rm crit}(t/l^2)
\ge g_{t/l^2}\,R_0\!\left(e^{-2t}x_c(0)\right).
}
\tag{32}
\]

The stronger original fraction in (30) is also available. In the \(\eta\) coordinate, (29) reads
\(\eta_c(\delta)\ge\eta_c(0)Q_\delta^{-l/k}\).

To use (30) or (32) for the physical target, one still needs a uniform lower bound that puts the critical residual above \(nk\delta\), and a quantitative derivative or inverse bound before it. Neither follows from positivity of the series alone. The one-minority case has a triangular optical system and can have a polynomial residual series; it does not require the finite-radius reduction.

## Positive-frequency weighted offspring

The same stationary probability law also represents the frequency-dependent optical matrix, but with positive weights attached to children. Write \(f_\theta(e)\) for the unnormalized optical coefficient on an edge, \(f_0(e)=F_\delta(i,j)\), and \(d_\theta(v)\) for its row pivot, as in the [rooting theorem](finite-beta-optical-cycle-stationary-rooting-46.md). Multiply the contribution of the child edge \(e\) in (10) by

\[
r_\theta(e)=
\frac{f_\theta(e)}{f_0(e)}\frac{d_v}{d_\theta(v)},
\qquad v=\text{parent output row}.
\tag{33}
\]

The resulting weighted mean matrix is exactly

\[
\mathsf B_\theta
=X^{-1}D_\theta^{-1}\mathcal A_\theta X,
\qquad
\rho(\mathsf B_\theta)=\rho(N_\theta).
\tag{34}
\]

Thus the half-frequency endpoint requires subcriticality of this weighted offspring mean. At \(\theta=0\), the child weights are one. At positive frequency they are not probabilities, and extinction of the unweighted process does not by itself imply the needed weighted estimate.

The process formulation removes the double charging inherent in independent path bounds. The unresolved quantitative step is to control its total progeny and its frequency weights uniformly over the catalog. The zero-coupling critical-series lower bound in (30) is a concrete intermediate target. Longer optical cycles, the retained full-symbol Schur factor, and actual complex-path continuation remain open.
