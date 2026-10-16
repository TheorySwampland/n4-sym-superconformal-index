# One-box estimate at a mixed Macdonald boundary

This note extends the repeated-$p_1$ estimate of [ward-root-hall.md](ward-root-hall.md) from $q=0$ to every compact $q$ disk, while allowing the second modified Macdonald parameter to reach the entire unit circle. It proves a joint Wiener bound for this cycle type at all strict radii. The exponential constant depends on the chosen $q$ radius; the unrestricted mixed-cycle estimate is not proved here. This is a new derivation awaiting independent review.

## Statement

Use the operator and diagonal convention of [ward-gaussian.md](ward-gaussian.md):

$$
\mathsf R_\xi\widetilde H_\lambda
=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}
\widetilde H_\lambda,
\qquad
d_h(\xi;q,u)=[p_1^h]\mathsf R_\xi p_1^h.
$$

For $0\le Q<1$, define the convergent positive product

$$
\mathcal B(Q)=\prod_{a\ge1}\frac{1+Q^a}{1-Q^a}.
$$

Its growth is explicit: for $0<Q<1$, expanding the logarithm gives

$$
\log\mathcal B(Q)
=2\sum_{\substack{k\ge1\\k\text{ odd}}}\frac{1}{k(Q^{-k}-1)}
\le\frac{\pi^2}{4\log Q^{-1}}.
$$

For every $h\ge0$ and $0\le r<1$,

$$
\boxed{\quad
\sup_{|q|\le Q,\ |u|=1}
\sum_{n\ge0}|[\xi^n]d_h(\xi;q,u)|r^n
\le
\left[16\mathcal B(Q)^4\frac{1+r}{1-rQ}\right]^h.
\quad}
$$

Consequently, if $0\le\rho<r<1$, $0\le Q_0<Q<1$, and $0\le U<1$, then

$$
\boxed{\quad
\|d_h\|_{\rho,Q_0,U}
\le
\frac{\left[16\mathcal B(Q)^4(1+r)/(1-rQ)\right]^h}
{\sqrt{(1-\rho^2/r^2)(1-Q_0^2/Q^2)(1-U^2)}}.
\quad}
$$

The same conclusion holds with $q,u$ interchanged. This establishes the desired form of coefficient bound for repeated $p_1$ at every fixed strict pair of parameter radii, with an exponential base that may depend on those radii.

## Ordinary basis and paired matrix

Put $t=u^{-1}$ and use ordinary Macdonald polynomials $P_\lambda(X;q,t)$. Their relation to the modified basis is a scalar normalization followed by a plethystic substitution diagonal in the power-sum basis. Both operations preserve a power-sum diagonal. Write

$$
b_\lambda(q,t)
=\prod_{s\in\lambda}
\frac{1-q^{a(s)}t^{l(s)+1}}
{1-q^{a(s)+1}t^{l(s)}},
\qquad
\langle P_\lambda,P_\lambda\rangle_{q,t}=b_\lambda^{-1}.
$$

Let $M$ denote multiplication by $p_1$, and let $D=\partial_{p_1}$. Adjunction gives

$$
D_{\mu\lambda}
=\frac{1-t}{1-q}\frac{b_\mu}{b_\lambda}M_{\lambda\mu}.
$$

At generic $|t|=1$, define $G_\lambda=|b_\lambda(q,t)|$ and

$$
T_1
=\sqrt{\left|\frac{1-t}{1-q}\right|}
G^{-1/2}MG^{1/2}.
$$

Its entries obey

$$
|(T_1)_{\lambda\mu}|^2
=|M_{\lambda\mu}D_{\mu\lambda}|.
$$

The following calculation bounds these paired entries before taking any limit at a root of unity. The one-box Pieri product is the same product used in [macdonald-cycle.md](macdonald-cycle.md); only its grouping is changed.

## Forward coefficient

Suppose a box is added to a row of old length $i\ge0$, with $i=0$ denoting a new row. Let $b$ be the source multiplicity of rows of length $i+1$. Group the upper rows by their length difference $\delta\ge1$ from $i$. The elementary Pieri factor for an upper row at distance $d$ is

$$
F(\delta,d)
=\frac{(1-q^\delta t^{d-1})(1-q^{\delta-1}t^{d+1})}
{(1-q^\delta t^d)(1-q^{\delta-1}t^d)}.
$$

An upper block of multiplicity $c$ occupies consecutive distances $d=A+1,\ldots,A+c$. Its product telescopes exactly:

$$
\prod_{d=A+1}^{A+c}F(\delta,d)
=
\frac{1-q^\delta t^A}{1-q^\delta t^{A+c}}
\frac{1-q^{\delta-1}t^{A+c+1}}
{1-q^{\delta-1}t^{A+1}}.
$$

For the nearest-length block $\delta=1$, one has $A=0$ and $c=b$, so this is

$$
[b+1]_t\frac{1-q}{1-qt^b},
\qquad [k]_t=\frac{1-t^k}{1-t}.
$$

The expression is $1$ when $b=0$. For every remaining block $\delta\ge2$, its absolute value is bounded by

$$
\frac{1+Q^\delta}{1-Q^\delta}
\frac{1+Q^{\delta-1}}{1-Q^{\delta-1}}.
$$

There is at most one block of each length difference. Multiplying these bounds, including the nearest block, proves

$$
\boxed{\qquad
|M_{\lambda\mu}|
\le\mathcal B(Q)^2|[b+1]_t|.
\qquad}
$$

The estimate is independent of the number of rows and of every row length.

## Reverse coefficient

The norm quotient for adding a box consists of a new-cell factor $(1-t)/(1-q)$, a product over the changed column, and a product over the changed row. The column product is precisely $M_{\lambda\mu}$. Adjunction therefore cancels both the new-cell and column products: $D_{\mu\lambda}$ is the inverse product of the changed-row factors.

For an old row cell of arm $a$ and leg $l$, its contribution to this inverse ratio is

$$
\frac{(1-q^a t^{l+1})(1-q^{a+2}t^l)}
{(1-q^{a+1}t^l)(1-q^{a+1}t^{l+1})}.
$$

If the move creates a row, there are no old row cells and $D_{\mu\lambda}=1$. Otherwise let $c\ge1$ be the source multiplicity of the old row length. The final cell has $a=0$ and $l=c-1$, so it contributes

$$
(1-t^c)
\frac{1-q^2t^{c-1}}
{(1-qt^{c-1})(1-qt^c)}.
$$

Every remaining arm $a\ge1$ occurs at most once. Hence the absolute value of the dressing after removing $1-t^c$ is at most

$$
\begin{aligned}
&\frac{1+Q^2}{(1-Q)^2}
\prod_{a\ge1}
\frac{(1+Q^a)(1+Q^{a+2})}{(1-Q^{a+1})^2}\\
&\hspace{25mm}=
\frac{\mathcal B(Q)^2}{1+Q}
\le\mathcal B(Q)^2.
\end{aligned}
$$

It follows that

$$
\boxed{\qquad
|D_{\mu\lambda}|
\le
\begin{cases}
\mathcal B(Q)^2|1-t^c|,&\text{an existing row moves},\\
1,&\text{a row is created}.
\end{cases}
\qquad}
$$

## Occupation estimate

The two boxed estimates dominate the absolute paired matrix by $\mathcal B(Q)^2$ times its Hall–Littlewood counterpart. To recall the degree estimate explicitly, put $\delta=|1-t|$ and $c_a=\min(a,2/\delta)$. The latter counterpart has a birth entry bounded by $\sqrt{c_{b+1}}$ and a hop entry bounded by

$$
\sqrt{\delta c_a c_{b+1}}.
$$

For a partition of degree $n$, its occupations $m_i$ satisfy $\sum_i i m_i=n$. Consequently

$$
\sum_i c_{m_i}\le\sqrt{4n/\delta},
\qquad
\#\{i:m_i>0\}\le\sqrt{2n}.
$$

These estimates, with Cauchy–Schwarz for the hop sum and the reverse sum, give row and column sums at most $4\sqrt{n+1}$ for the Hall–Littlewood degree block; the complete argument is in [ward-root-hall.md](ward-root-hall.md). The Schur test now yields

$$
\|T_1:\Lambda_n\longrightarrow\Lambda_{n+1}\|_{2\to2}
\le4\mathcal B(Q)^2\sqrt{n+1}.
$$

Let $A_\lambda=[P_\lambda]p_1^h$. The ordinary Macdonald scalar product of $p_1^h$ with itself is $h!((1-q)/(1-t))^h$, so the absolute projector mass is exactly

$$
\sum_{\lambda\vdash h}|\Pi_{\lambda,(1^h)}|
=\frac{\|T_1^h e_\varnothing\|_2^2}{h!}
\le[16\mathcal B(Q)^4]^h.
$$

All calculations may first be made away from roots of unity. The uniform bound then passes to the complete regular diagonal by continuity; no assertion that an individual singularly normalized projector has a preferred root limit is needed.

## Eigenvalue and coefficient norm

For $|q|\le Q$, $|u|=1$, the Wiener norm in $\xi$ of a single cell factor is at most $(1+r)/(1-rQ)$. Therefore

$$
\|R_\lambda\|_r
\le\left(\frac{1+r}{1-rQ}\right)^h.
$$

Combining this with the projector mass proves the first theorem. The regularity result of [ward-gaussian.md](ward-gaussian.md) makes every $\xi$ coefficient polynomial in $q,u$. Parseval on $|\xi|=r$, $|q|=Q$, $|u|=1$, followed by Cauchy–Schwarz with the three strict radius ratios, gives the joint Wiener estimate. The exchange symmetry of modified Macdonald polynomials gives the version with $q,u$ interchanged.

## Limitation

The argument uses the exact one-box Pieri product. At nonzero $q$, higher power-sum multiplication loses the contiguous-column support that underlies [ward-hall-allmode.md](ward-hall-allmode.md). For instance, for $L\ge2$,

$$
[P_{(L+1,1)}]p_2P_{(L)}
=
\frac{q^{L-1}(1+q)(t-q)(1-t)}
{(1-q^{L-1}t)(1-q^{L+1}t)}.
$$

The added columns are $1$ and $L+1$. Their coefficient is nonzero generically, although it decays geometrically in their separation at fixed $Q<1$. Thus an all-mode extension would need an estimate for these decaying interactions, together with the root cancellation, rather than the finite-support counting used at $q=0$.

For completeness, the displayed coefficient follows directly in two variables from $p_2=p_1^2-2e_2$: it is $F_L+F_{L+1}-2$, where

$$
F_L=\frac{(1-q^L)(1-q^{L-1}t^2)}
{(1-q^{L-1}t)(1-q^Lt)}.
$$

Combining the two fractions gives the stated rational function.
