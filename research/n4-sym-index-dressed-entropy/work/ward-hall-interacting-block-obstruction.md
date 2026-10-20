# Interacting occupation block obstruction

An arbitrary contiguous occupation grid does not satisfy the desired joint coefficient bound with one thermal pole and a universal exponential constant per grid cell. An explicit rank-four family fails by evaluation near $u=-1$. A weaker estimate with two thermal poles per cell remains valid for every row profile and uses the Hall partition factor only once.

This is an obstruction to the proposed generic block lemma, not a counterexample to the native current or complete Schur source. Grid area need not equal source degree: the two-row profile used below already occurs in a current word of half that degree, with a different source normalization. A valid native assembly can therefore contain additional thermal powers or cancellations absent from the generic block expression. The results below await independent review.

## Generic row grid

Write

$$
W_N(h,u)=\frac1{(u;u)_N(u^Nh;h)_\infty},
\qquad
\mathcal Z(H)=\frac1{(H;H)_\infty},
\qquad
\delta=1-H,
\tag{1}
$$

and let $\|\cdot\|_{H,U}$ be the joint absolute Taylor-coefficient norm at $0\le H,U<1$. For integers $a_i\ge0$, $1\le i<N$, put

$$
a=\sum_{i=1}^{N-1}a_i,
\qquad
G_{N,\boldsymbol a}(h,u)
=
W_N(h,u)\,
\frac{(1-u)^a}{a!(1-h)^{2a}}
\prod_{i=1}^{N-1}
\frac{(h;h)_{a_i}}{(u^ih;h)_{a_i}}.
\tag{2}
$$

Each ratio in (2) is the normalized geometric trace of a complete occupation block, as derived in [the single-block denominator exchange](ward-hall-boundary-denominator-exchange.md). The issue is whether several such blocks admit the same bound:

$$
\|G_{N,\boldsymbol a}\|_{H,U}
\stackrel{?}{\le}
A(U)C^a\delta^{-a}\mathcal Z(H),
\tag{3}
$$

where $C$ is independent of the strict radii, rank, and row profile, and $A(U)$ is any finite function independent of $a$ and $H$. Equation (3) is false.

## Complete row estimate

The finite Gaussian partial-fraction identity is

$$
\boxed{
\frac{(h;h)_d}{(z;h)_{d+1}}
=
\sum_{k=0}^{d}
\frac{(-1)^k h^{k(k+1)/2}{d\brack k}_h}
{1-zh^k}.
}
\tag{4}
$$

For generic $h$, the coefficient at the pole $z=h^{-k}$ is obtained by multiplying the left side by $1-zh^k$:

$$
\frac{(h;h)_d}
{\displaystyle\prod_{\substack{0\le j\le d\\j\ne k}}(1-h^{j-k})}
=
(-1)^kh^{k(k+1)/2}
\frac{(h;h)_d}{(h;h)_k(h;h)_{d-k}}.
\tag{5}
$$

This proves (4) as a rational identity, and therefore as a formal Taylor identity. The Gaussian binomial is a polynomial with nonnegative coefficients, with value $\binom dk$ at $h=1$.

The native pure-Hall denominator supplies the $j=0$ factor required in each row:

$$
W_N
\prod_{i<N}\frac{(h;h)_{a_i}}{(u^ih;h)_{a_i}}
=
\frac1{(u^N;h)_\infty}
\prod_{i<N}
\frac{(h;h)_{a_i}}{(u^i;h)_{a_i+1}}.
\tag{6}
$$

Apply (4) to every finite row on the right. Each resulting term has one denominator $1-u^ih^{k_i}$ at each Hall charge $i<N$. Their collective coefficient norm is at most $(U;U)_{N-1}^{-1}$. The remaining bottom row obeys

$$
\left\|\frac1{(u^N;h)_\infty}\right\|_{H,U}
\le\frac{\mathcal Z(H)}{1-U^N}.
\tag{7}
$$

The sum of the norms of the Gaussian coefficients in row $i$ is at most

$$
\sum_{k=0}^{a_i}
H^{k(k+1)/2}{a_i\brack k}_H
\le
\sum_{k=0}^{a_i}\binom{a_i}{k}
=2^{a_i}.
\tag{8}
$$

Equations (6)–(8), retaining the factorial in (2), prove the all-profile bound

$$
\boxed{
\|G_{N,\boldsymbol a}\|_{H,U}
\le
\frac{2^a(1+U)^a}{a!\,\delta^{2a}}
\frac{\mathcal Z(H)}{(U;U)_N}
\le
\frac{4^a}{a!\,\delta^{2a}}
\frac{\mathcal Z(H)}{(U;U)_\infty}.
}
\tag{9}
$$

Thus repeated occupation rows do not force repeated Hall partition factors. For $a\ge1$ and $a\delta\ge1$, the inequality $a!\ge(a/e)^a$ also gives

$$
\boxed{
\|G_{N,\boldsymbol a}\|_{H,U}
\le
(4e)^a\delta^{-a}
\frac{\mathcal Z(H)}{(U;U)_\infty}.
}
\tag{10}
$$

The counterexample below lies in the remaining regime where $a\delta$ is small.

## Rank-four counterfamily

Fix $N=4$ and take

$$
a_1=0,\qquad a_2=a_3=L,\qquad a=2L.
\tag{11}
$$

The corresponding expression is

$$
G_L(h,u)
=
W_4(h,u)
\frac{(1-u)^a(h;h)_L^2}
{a!(1-h)^{2a}(u^2h;h)_L(u^3h;h)_L}.
\tag{12}
$$

For every thermal level $1\le j\le L$, the two occupation denominators and the bath denominator have the contiguous Hall charges $2,3,4$. Hence (12) is already a contiguous-column grid.

Let $0<U<1$, set $u=-U$, and for a fixed $\kappa>0$ define

$$
H_a=e^{-\kappa/a},
\qquad
\delta_a=1-H_a,
\qquad
D(U)=\operatorname{Li}_2(1)-\operatorname{Li}_2(U^4)>0.
\tag{13}
$$

Here $\operatorname{Li}_2(v)=\sum_{m\ge1}v^m/m^2$. All factors in the evaluated expression $G_L(H_a,-U)$ are positive. In particular, the occupation factors at charges $2$ and $3$ become $1-U^2H_a^j$ and $1+U^3H_a^j$, while the bath retains the positive charge $U^4$.

The exact exponential rate is

$$
\boxed{
\begin{aligned}
E(U,\kappa)
&:=
\lim_{L\to\infty}\frac1a
\log\frac{|G_L(H_a,-U)|}
{\delta_a^{-a}\mathcal Z(H_a)}
\\
&=
1+\log\frac{1+U}{\kappa}
-\frac{D(U)}{\kappa}
\\
&\quad+
\int_0^{1/2}
\log
\frac{(1-e^{-\kappa x})^2}
{(1-U^2e^{-\kappa x})(1+U^3e^{-\kappa x})}
\,dx.
\end{aligned}
}
\tag{14}
$$

To derive (14), first note that $a\delta_a\to\kappa$. Stirling's formula therefore gives

$$
\lim_{a\to\infty}\frac1a
\log\frac{(1+U)^a}{a!\delta_a^a}
=
1+\log\frac{1+U}{\kappa}.
\tag{15}
$$

The logarithm of the finite occupation product in (12), divided by $a$, converges to the integral in (14). The logarithmic singularity at $x=0$ is integrable and gives the usual improper Riemann sum.

For the infinite product, termwise integration of the positive logarithmic series gives

$$
\int_0^\infty-\log(1-ve^{-x})\,dx
=\operatorname{Li}_2(v),
\qquad 0\le v\le1.
\tag{16}
$$

Consequently,

$$
\begin{aligned}
\lim_{a\to\infty}\frac1a
\log\frac{W_4(H_a,-U)}{\mathcal Z(H_a)}
&=
\frac{\operatorname{Li}_2(U^4)-\operatorname{Li}_2(1)}
{\kappa}
\\
&=-\frac{D(U)}{\kappa}.
\end{aligned}
\tag{17}
$$

The finite pure-Hall factor in $W_4$ contributes zero to this limit. Equations (15)–(17) prove (14).

## Divergent exponential rate

Now let $U\uparrow1$ and choose

$$
\kappa=\kappa(U)=2D(U).
\tag{18}
$$

Writing $w=1-U^4$, one has

$$
D(U)
=
\int_0^w\frac{-\log y}{1-y}\,dy
=w(1-\log w)+O(w^2|\log w|).
\tag{19}
$$

It follows that $\kappa\to0$ and

$$
\rho_U:=\frac{1-U^2}{\kappa}\longrightarrow0.
\tag{20}
$$

Uniformly for $0<x\le1/2$,

$$
\begin{aligned}
1-e^{-\kappa x}&=\kappa x(1+O(\kappa)),\\
1-U^2e^{-\kappa x}&=\kappa(x+\rho_U)(1+o(1)),\\
1+U^3e^{-\kappa x}&=2(1+o(1)).
\end{aligned}
\tag{21}
$$

Since $\log(x+\rho_U)\to\log x$ in $L^1(0,1/2)$, (21) gives

$$
\begin{aligned}
&\int_0^{1/2}
\log
\frac{(1-e^{-\kappa x})^2}
{(1-U^2e^{-\kappa x})(1+U^3e^{-\kappa x})}
\,dx
\\
&\qquad=
\frac12\log\kappa-\log2-\frac12+o(1).
\end{aligned}
\tag{22}
$$

Substituting (18) and (22) into (14) yields

$$
\boxed{
E(U,2D(U))
=
-\frac12\log(2D(U))+o(1)
\longrightarrow+\infty.
}
\tag{23}
$$

This disproves (3) with its stated quantifiers. For any proposed finite universal $C$, first choose a fixed $U<1$ so close to one that the rate in (23) exceeds $\log C$. Keep this $U$ and $\kappa=2D(U)$ fixed, and then send $L\to\infty$. The normalized evaluation grows faster than $A(U)C^a$ for every finite value of $A(U)$. Finally,

$$
|G_L(H_a,-U)|\le\|G_L\|_{H_a,U},
\tag{24}
$$

so the point evaluation already contradicts the proposed joint coefficient estimate.

## Native source degree

The source normalization in (2) assigns one activity factor and two initial thermal poles to each occupation cell. That assignment is not automatic for the native current.

For example, in rank four the single-row current

$$
T_3=b_2b_3^\dagger
\tag{25}
$$

is one degree-one term of $M_{p_1}$. The diagonal word $(T_3^\dagger)^LT_3^L$ has complete occupation blocks of lengths $L$ at both sites $2$ and $3$. Its normalized occupation trace is

$$
u^{2L}
\frac{(h;h)_L^2}
{(u^2h;h)_L(u^3h;h)_L}.
\tag{26}
$$

Thus it has the row profile (11), of area $2L$, but occurs in a degree-$L$ current product. The first-mode source then supplies

$$
\frac{(1-u)^L}{L!(1-h)^{2L}},
\tag{27}
$$

rather than the area-based factor $(1-u)^{2L}/((2L)!(1-h)^{4L})$ in (12). Additional contractions and commutator cancellations also change the thermal budget. The obstruction therefore does not refute a native word bound under its actual source normalization, and does not refute the desired complete Schur-source estimate.

The useful conclusion is narrower: an argument that first replaces the full source by arbitrary independent occupation grids with normalization (2), and then seeks (3) for every such grid, cannot succeed. Source degree, oscillator pairing, and cancellation at $u=-1$ have to remain linked.

## Assembly target

The remaining proposed route is a connected thermal $q$-Wick expansion of rooted pyramid currents, with one shared pairing and attachment structure controlling both commutator formation and trace closure. The desired count is of order $O(r)^\ell$ for $\ell$ source cycles, with the original cycle centralizer retained. Counting the commutator and closure in separate chronological expansions can introduce two such factors; removing that duplication remains open. No complete collapse of the interacting current expression has been established here.
