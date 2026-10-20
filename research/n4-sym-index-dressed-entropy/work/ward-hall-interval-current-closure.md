# Interval closure of the native first current

The bulk adjoint of the native first power current acts on interval currents by an exact four-term rule. Its iterates have a rank-independent expansion with one factor $1-h$ per commutator and numerical coefficient mass at most $4^s s!$. The unilateral bottom boundary has a separate exact generating recurrence. A second estimate controls marked interior hops in each specified closed native word, using its exact occupation capacity; it excludes bottom-hop marks and does not sum over anchors. These statements hold at every order and do not estimate the full shared source. This derivation awaits independent review.

## Gap algebra

Use the native finite $q$-Whittaker space of [the boundary-commutator note](ward-hall-native-boundary-commutator.md). Fix $N\geq2$, put $L=N-1$, and let $n_i=\lambda_i-\lambda_{i+1}$ for $1\leq i\leq L$. Write $k=\lambda_N$ for the bottom occupation. The degree is

\begin{equation}
|\lambda|=\sum_{i=1}^L i n_i+Nk.
\tag{1}
\end{equation}

On the native orthonormal basis set

\begin{equation}
\begin{aligned}
b_i|n_i\rangle&=\sqrt{1-h^{n_i}}\,|n_i-1\rangle,\\
c_i|n_i\rangle&=\sqrt{1-h^{n_i+1}}\,|n_i+1\rangle,\\
Q_i|n_i\rangle&=h^{n_i}|n_i\rangle,\qquad
S|k\rangle=|k+1\rangle .
\end{aligned}
\tag{2}
\end{equation}

Here $c_i=b_i^*$ for real $0<h<1$. The square-root representation is only used to identify the native operators. All identities below follow from the polynomial relations

\begin{equation}
b_i c_i=1-hQ_i,\qquad
c_i b_i=1-Q_i,\qquad
b_iQ_i=hQ_i b_i,\qquad
Q_i c_i=h c_iQ_i,
\tag{3}
\end{equation}

and commutation of distinct sites. They therefore also hold in the algebraic representation $b_i|n_i\rangle=(1-h^{n_i})|n_i-1\rangle$, $c_i|n_i\rangle=|n_i+1\rangle$.

Put $c_0=I$ and define

\begin{equation}
E_j=c_{j-1}b_j\quad(1\leq j\leq L),
\qquad
D_{\mathrm{gap}}=\sum_{j=1}^L E_j.
\tag{4}
\end{equation}

The first native power current and its adjoint are

\begin{equation}
M_1=c_1+\sum_{i=1}^{L-1}b_i c_{i+1}+b_LS,
\qquad
D:=M_1^*=D_{\mathrm{gap}}+S^*c_L.
\tag{5}
\end{equation}

Every summand of $D$ decreases the degree in (1) by one.

## Interval identity

For $0\leq i<j\leq L$, define

\begin{equation}
F_{i,j}=c_iQ_{i+1}\cdots Q_{j-1}b_j.
\tag{6}
\end{equation}

An empty $Q$ product is the identity, so $F_{j-1,j}=E_j$. Any interval symbol with an endpoint outside the displayed range is interpreted as zero. Then

\begin{equation}
\boxed{
[D_{\mathrm{gap}},F_{i,j}]
=(1-h)\left(
F_{i-1,j}-F_{i,j+1}
+E_jF_{i,j}-F_{i,j}E_{i+1}
\right).
}
\tag{7}
\end{equation}

For a direct proof, the only possibly nonzero commutators with $E_a=c_{a-1}b_a$ occur at $a=i,i+1,j,j+1$. When $j\geq i+2$, their values are respectively

\begin{equation}
\begin{aligned}
[E_i,F_{i,j}]&=(1-h)F_{i-1,j},\\
[E_{i+1},F_{i,j}]&=-(1-h)F_{i,j}E_{i+1},\\
[E_j,F_{i,j}]&=(1-h)E_jF_{i,j},\\
[E_{j+1},F_{i,j}]&=-(1-h)F_{i,j+1}.
\end{aligned}
\tag{8}
\end{equation}

The first or last line is absent at the corresponding chain endpoint. A hop strictly inside the $Q$ string commutes with that string: the factor $h$ from its annihilator cancels the inverse factor from its creator. All other sites are disjoint. When $j=i+1$, the middle two terms in (7) cancel because $E_j=F_{i,j}=E_{i+1}$, and the remaining two neighboring-hop commutators give the same identity.

Thus one bulk commutator performs only four operations: extend the left endpoint, extend the right endpoint, multiply by the right endpoint hop, or multiply by the left endpoint hop. No sum over the rank remains in (7).

## Iterated estimate

Keep products of interval symbols as words, without expanding their $Q$ strings or evaluating occupation sums. For every integer $s\geq0$, repeated use of (7) and the Leibniz rule gives a finite expansion

\begin{equation}
\boxed{
\operatorname{ad}_{D_{\mathrm{gap}}}^{\,s}(F_{i,j})
=(1-h)^s\sum_w a_w\,w,
\qquad
\sum_w|a_w|\leq4^s s!,
\qquad
\operatorname{length}(w)\leq s+1.
}
\tag{9}
\end{equation}

Here each letter of $w$ is an interval current of the form (6), and the $a_w$ are numerical integers. Terms with vanishing out-of-range intervals can be omitted.

Indeed, after $t$ commutators every word has at most $t+1$ letters. Applying the derivation to a word therefore produces at most $4(t+1)$ terms, each with the additional factor $1-h$ and at most one additional letter. Starting from one letter, the numerical coefficient mass is bounded by

\begin{equation}
\prod_{t=0}^{s-1}4(t+1)=4^s s!.
\tag{10}
\end{equation}

This argument does not assume that distinct words are linearly independent. Combining equal words can only reduce the stated upper bound.

For real $0\leq h<1$, every $b_i,c_i,Q_i$ in the native representation is a contraction. Hence every interval current and every word in (9) is a contraction, and (9) also proves the genuine operator estimate

\begin{equation}
\boxed{
\left\|
\operatorname{ad}_{D_{\mathrm{gap}}}^{\,s}(F_{i,j})
\right\|_{\mathrm{op}}
\leq4^s s!(1-h)^s,
\qquad 0\leq h<1.
}
\tag{11}
\end{equation}

Both (9) and (11) are independent of $N,i,j$. Equation (11) is a real-parameter operator estimate, while (9) is an algebraic word estimate. Neither asserts that a traced word has joint $h,u$ coefficient norm at most one.

## Bottom recurrence

Let $E_{ab}^{\mathrm{bot}}=|a\rangle\langle b|$ act on the bottom coordinate, and put $P_0=E_{00}^{\mathrm{bot}}$. The exact first commutator from the native boundary calculation is

\begin{equation}
[D,M_1]=P_0f_L,\qquad f_L=1-hQ_L.
\tag{12}
\end{equation}

The bottom matrix units obey
$S^*E_{0j}^{\mathrm{bot}}=0$ and
$E_{0j}^{\mathrm{bot}}S^*=E_{0,j+1}^{\mathrm{bot}}$.
Consequently there are gap operators $A_{m,j}$, with $0\leq j\leq m$, such that

\begin{equation}
\boxed{
\operatorname{ad}_{D}^{\,m}(P_0f_L)
=\sum_{j=0}^m E_{0j}^{\mathrm{bot}}A_{m,j},
\qquad
A_{0,0}=f_L,
}
\tag{13}
\end{equation}

and their exact recurrence is

\begin{equation}
\boxed{
A_{m+1,j}
=[D_{\mathrm{gap}},A_{m,j}]
-A_{m,j-1}c_L .
}
\tag{14}
\end{equation}

Undefined coefficients are zero. In particular, the bottom row of the matrix unit remains zero at every order; only its column index increases.

Define $A_m(z)=\sum_{j=0}^m z^j A_{m,j}$. Equation (14) is equivalent to

\begin{equation}
A_{m+1}(z)
=D_{\mathrm{gap}}A_m(z)
-A_m(z)(D_{\mathrm{gap}}+zc_L).
\tag{15}
\end{equation}

Its formal exponential generating function is therefore

\begin{equation}
\boxed{
\sum_{m\geq0}\frac{t^m}{m!}A_m(z)
=e^{tD_{\mathrm{gap}}}\,f_L\,
e^{-t(D_{\mathrm{gap}}+zc_L)}.
}
\tag{16}
\end{equation}

These are coefficientwise formal identities in $t,z$; no analytic convergence of either exponential is needed. Combining (12) and (13) gives every higher first-current commutator $\operatorname{ad}_{M_1^*}^{\,m+1}(M_1)$.

## Interior capacity

There is also a coefficient estimate for each specified closed hopping word. Use the algebraic representation following (3), and define the individual native hopping letters by

\begin{equation}
\begin{aligned}
C_1&=c_1,& A_1&=b_1,\\
C_i&=b_{i-1}c_i,& A_i&=c_{i-1}b_i
&& (1<i<N),\\
C_N&=b_{N-1}S,& A_N&=S^*c_{N-1}.
\end{aligned}
\tag{17}
\end{equation}

Thus $M_1=\sum_i C_i$ and $D=\sum_i A_i$. Their diagonal word values agree with the native orthonormal representation: at each closed gap path the paired square-root factors multiply to the factors $1-h^\ell$ of the algebraic representation.

Let $W$ contain $s\geq1$ positive letters $C_i$ and $s$ negative letters $A_i$. If its diagonal is nonzero, diagonal closure first at the bottom and then successively at the gaps implies that the number of $C_i$ occurrences equals the number of $A_i$ occurrences, separately at every anchor. Denote this common number by $p_i$, so $\sum_i p_i=s$. Gap $i$ contains exactly

\begin{equation}
d_i=p_i+p_{i+1},
\qquad
d:=\sum_{i<N}d_i=2s-p_1-p_N\leq2s
\tag{18}
\end{equation}

annihilation factors. Choose integers $0\leq a_i\leq p_i$ for $1\leq i<N$, and put $a=\sum_{i<N}a_i\leq s$. These are interior marks; no mark at anchor $N$ is allowed.

Write $\mathsf L$ for the degree operator in (1), and define the joint coefficient norm by
$\|\sum_{j,k\geq0}q_{jk}h^ju^k\|_{H,U}=\sum_{j,k\geq0}|q_{jk}|H^jU^k$.
Then

\begin{equation}
\boxed{
\left\|
\frac{(1-u)^a}{(1-h)^a}
\operatorname{Tr}(u^{\mathsf L}W)
\right\|_{H,U}
\leq
\frac{64^s(6s)^a}{(U;U)_\infty},
\qquad 0\leq H,U<1.
}
\tag{19}
\end{equation}

If the word has zero diagonal, the bound is immediate. Otherwise its zero-extended diagonal factors into closed single-gap diagonals and a bottom indicator $1_{\{k\geq k_0\}}$. A gap word with $d_i$ annihilations contributes a product of $d_i$ factors $1-h^\ell$ on its allowed starting occupations.

The one-variable estimate used here is the following. Let $g(n)$ be the diagonal of a closed one-gap word with $d_0\geq1$ annihilations, extended by zero outside its allowed occupations. For $0\leq q\leq d_0$, every translated $q$th unit finite difference satisfies

\begin{equation}
\left\|
\frac{\Delta^qg(n)}{(1-h)^q}
\right\|_H
\leq2^{d_0+1}(3d_0)^q,
\qquad n\in\mathbb Z.
\tag{20}
\end{equation}

For a difference window entirely above the walk boundary, expand the product into at most $2^{d_0}$ monomials. The exponent depending on the starting occupation has slope between $0$ and $d_0$. Taking $q$ differences supplies $(1-h^j)^q$ for such a slope $j$; division by $(1-h)^q$ has coefficient norm at most $d_0^q$. The remaining monomial has nonnegative exponent, using the lowest occupation in the window as the starting point. If the window crosses the boundary, every nonzero term has starting occupation at most $2d_0$, because the walk boundary and the difference order are each at most $d_0$. Every walk level is therefore at most $3d_0$. Extracting $1-h$ from any $q$ of the $d_0$ factors bounds its quotient by $(3d_0)^q2^{d_0-q}$; the finite-difference coefficient mass is $2^q$. This proves (20), including polynomial divisibility at the boundary. A site with $d_i=0$ is unmarked and contributes the unchanged indicator of nonnegative occupation.

To apply this estimate, let $x=(n_1,\ldots,n_{N-1},k)$, let $f(x)$ be the zero-extended diagonal of $W$, and put

\begin{equation}
v_1=e_1,\qquad
v_i=e_i-e_{i-1}\quad(1<i<N),\qquad
T_vf(x)=f(x-v).
\tag{21}
\end{equation}

Each vector has degree $\mathsf L(v_i)=1$. Summing over the whole integer lattice therefore gives the exact identity

\begin{equation}
(1-u)^a\operatorname{Tr}(u^{\mathsf L}W)
=
\sum_{x\in\mathbb Z^N}u^{\mathsf L(x)}
\prod_{i<N}(1-T_{v_i})^{a_i}f(x).
\tag{22}
\end{equation}

All sums have nonnegative total degree on their supports. For $i>1$, writing $T_i=T_{e_i}$ yields

\begin{equation}
1-T_{v_i}
=(1-T_i)+T_i(1-T_{i-1}^{-1}).
\tag{23}
\end{equation}

Expanding (23) for the $a$ marks has coefficient mass at most $2^a$. Every resulting term is a translate of a product of one-site differences with orders $q_i$ satisfying

\begin{equation}
\sum_{i<N}q_i=a,\qquad
q_i\leq a_i+a_{i+1}\leq p_i+p_{i+1}=d_i,
\tag{24}
\end{equation}

where $a_N=0$. Thus (20) applies at every differentiated site. The product of its bounds is at most $4^d(3d)^a$: there are at most $d$ sites with positive $d_i$, and each $d_i\leq d$.

The original mixed difference in (22), before the decomposition (23), is supported in a union of at most $2^a$ translates of the physical occupation orthant. Each translation is a nonnegative integer combination of the $v_i$, and hence has nonnegative total degree. Its geometric occupation sum is at most

\begin{equation}
\prod_{i=1}^N(1-U^i)^{-1}
\leq(U;U)_\infty^{-1}.
\tag{25}
\end{equation}

One can apply the pointwise bound obtained from (23) only on this original support, where (22) vanishes identically outside the union. The expansion cost, support cover, and one-site estimate now give

\begin{equation}
\frac{2^a\,2^a\,4^d(3d)^a}{(U;U)_\infty}
=\frac{4^{a+d}(3d)^a}{(U;U)_\infty}
\leq\frac{64^s(6s)^a}{(U;U)_\infty},
\tag{26}
\end{equation}

proving (19).

Retaining the scalar bath gives the immediate consequence

\begin{equation}
\boxed{
\left\|
\frac{1}{(u^Nh;h)_\infty}
\frac{(1-u)^a}{(1-h)^{2a}}
\operatorname{Tr}(u^{\mathsf L}W)
\right\|_{H,U}
\leq
\frac{64^s(6s)^a}{(U;U)_\infty}
(1-H)^{-a}\mathcal Z(H),
\quad
\mathcal Z(H)=(H;H)_\infty^{-1}.
}
\tag{27}
\end{equation}

Indeed, the scalar bath has nonnegative coefficients and norm at most $\mathcal Z(H)$; the remaining $(1-h)^{-a}$ contributes $(1-H)^{-a}$. This controls each specified closed native word with permitted interior marks. It neither treats bottom-hop marks nor bounds the sum over hopping anchors in the complete source.

## Remaining norm

The bulk rule (7) preserves an exact factor $1-h$ at every application to an interval current. The second term in (14), which advances the bottom column, has no such factor. In addition, the initial multiplier $f_L$ and the inserted creator $c_L$ are not themselves interval currents of the form (6). Equation (9) is therefore not a bound for the complete expression in (13).

The Hall source uses grouped commutators inside the degree trace

\begin{equation}
\frac{1}{(u^Nh;h)_\infty}
\sum_{\nu\vdash r}\frac{\chi^{\eta'}(\nu)}{z_\nu}
\frac{
\operatorname{Tr}\!\left(
u^{\mathsf L}
\operatorname{ad}_{M_{p_{m_\ell}}^*}\cdots
\operatorname{ad}_{M_{p_{m_1}}^*}
(M_{p_{m_1}}\cdots M_{p_{m_\ell}})
\right)}
{\prod_{m\in\nu}(1-h^m)^2},
\qquad \nu=(m_1,\ldots,m_\ell),
\tag{28}
\end{equation}

up to the global sign $(-1)^r$. The cycle centralizer $z_\nu$, the scalar bath, and the geometric occupation sums must remain in that estimate. Neither the factorial word mass in (9) nor the real operator estimate in (11) controls their joint Taylor-coefficient norm. The interior estimate (19) gives an actual joint norm for specified words, but excludes the bottom marks and the anchor sum. The precise unresolved step on this native route is to combine the bottom recurrence and the mixed-current assembly with those weights before taking absolute coefficients. No new all-rank Hall-source norm theorem is claimed here.
