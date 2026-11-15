# Unequal Rényi gradient from finite Petz moment

The two centered gradients in [conditional-midpoint-response.md](conditional-midpoint-response.md) admit dimension-independent bounds by explicit finite Petz moments of the original pair of states. The reference gradient has an exact modular filter; for $1<q\leq2$ this filter converts its BKM dual norm into an escort collision divergence with constant one. The required weighted trace inequality for the reference escort lies exactly on the endpoint of the negative-power Furuta range.

The resulting quadratic bounds can grow exponentially with the central charge. A separate entropy-pressure estimate avoids this loss for the thermal contribution: a centered Petz cumulant of order $(q-1)^2c_N$, together with a conditional source pressure of order $c_Nt^2$, gives an $O(c_N)$ derivative. These are sufficient conditions on actual regulated local SYM states, not verified SYM estimates. The note establishes finite matrix identities and inequalities; the required uniform continuum and rank bounds remain open.

## State and gradient

Let $\rho,\sigma$ be faithful density matrices, let $1<q\leq2$, and set

\[
\epsilon=q-1,\qquad
\gamma=\frac{q-1}{q},\qquad r=\frac\gamma2,
\qquad A=\sigma^{-r},\qquad X=A\rho A,
\qquad Z_q=\operatorname{Tr}X^q.
\tag{1}
\]

The Petz moment and its logarithm will be denoted by

\[
M_p=\operatorname{Tr}\rho^p\sigma^{1-p},
\qquad \psi_P(t)=\log M_{1+t}-tD(\rho\Vert\sigma).
\tag{2}
\]

In particular, $M_p$ is not the sandwiched moment $Z_p$. Let

\[
\eta_q=\frac{X^q}{Z_q},\qquad
\tau_q=\frac{(\rho^{1/2}\sigma^{-\gamma}\rho^{1/2})^q}{Z_q}.
\tag{3}
\]

For the gradients of $\widetilde D_q(\rho\Vert\sigma)$, use the centering convention

\[
P_q=G_\rho-\frac q{q-1}1,
\qquad Q_q=G_\sigma+1.
\tag{4}
\]

Then $\operatorname{Tr}\rho P_q=\operatorname{Tr}\sigma Q_q=0$. Write

\[
\|P\|_{\rho,1/2}^2
=\operatorname{Tr}(\rho^{1/2}P\rho^{1/2}P),
\qquad
\Omega_\sigma(B)=\int_0^1\sigma^uB\sigma^{1-u}\,du.
\tag{5}
\]

**Finite-order gradient theorem.** Under these hypotheses,

\[
\boxed{
\begin{aligned}
\|P_q\|_{\rho,1/2}^2
&=\left(\frac q{q-1}\right)^2
\left(e^{\widetilde D_2(\tau_q\Vert\rho)}-1\right)
\\
&\leq\left(\frac q{q-1}\right)^2
\left(\frac{M_{2q-1}}{Z_q^2}-1\right),
\\[2mm]
\operatorname{Tr}Q_q\Omega_\sigma(Q_q)
&\leq e^{\widetilde D_2(\eta_q\Vert\sigma)}-1
\\
&\leq\frac{M_{2q}}{Z_q^2}-1.
\end{aligned}}
\tag{6}
\]

All constants are independent of matrix dimension and smallest eigenvalue. The inputs on the right can nevertheless diverge when a continuum regulator is removed. The thermal inequality in (6) in fact holds for every $q>1$; the stated range on $q$ is needed for the reference filter estimate with constant one.

## Thermal proof and the weighted trace input

The exact escort identity is

\[
\rho^{1/2}P_q\rho^{1/2}
=\frac q{q-1}(\tau_q-\rho).
\tag{7}
\]

Substitution into (5) proves the first equality in (6), including its subtraction of one. For any Hermitian $T$,

\[
\operatorname{Tr}(\rho^{1/2}T\rho^{1/2}T)
\leq\operatorname{Tr}\rho T^2;
\tag{8}
\]

in a $\rho$ eigenbasis this is the arithmetic-geometric mean inequality. For $T=AX^{q-1}A$,

\[
\operatorname{Tr}\rho T=Z_q,
\qquad
\operatorname{Tr}\rho T^2
=\operatorname{Tr}X^{2q-1}\sigma^{-\gamma}.
\tag{9}
\]

Centering before applying (8) therefore gives

\[
\|P_q\|_{\rho,1/2}^2
\leq\left(\frac q{q-1}\right)^2
\left(\frac{\operatorname{Tr}X^{2q-1}\sigma^{-\gamma}}{Z_q^2}-1\right).
\tag{10}
\]

The two weighted trace inequalities used here and below are

\[
\begin{aligned}
\operatorname{Tr}(B^{1/2}CB^{1/2})^pB
&\leq\operatorname{Tr}C^pB^{p+1},&&p\geq1,
\\
\operatorname{Tr}(B^{1/2}CB^{1/2})^pB^s
&\leq\operatorname{Tr}C^pB^{p+s},
&&p>2,\quad s=\frac p{p-2}.
\end{aligned}
\tag{11}
\]

The first is the reverse BLP inequality, obtained from Theorem 2 of [Matsumoto, Nakamoto, and Fujii, *Reverse of Bebiano–Lemos–Providência inequality and complementary Furuta inequality*](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1596-12.pdf) by exterior powers and log-majorization. The second follows from [Tanahashi, *The Furuta inequality with negative powers*, Theorem 3](https://doi.org/10.1090/S0002-9939-99-04705-X). Here is its parameter check. Normalize

\[
B^{(p+s)/2}C^pB^{(p+s)/2}\leq1,
\]

and apply that theorem with its ordered matrices $\mathsf Y=C^p\leq\mathsf X=B^{-(p+s)}$, its two positive exponents both $\alpha=1/p$, and its negative exponent $t=-1/[2(p+s)]$. The limiting parameter condition is an equality because

\[
\frac1{p+s}=\frac{p-2}{p(p-1)}.
\]

It yields $(B^{1/2}CB^{1/2})^p\leq B^{-s}$. Conjugation by $B^{s/2}$ gives the largest-eigenvalue comparison. Applying this comparison to exterior powers and using equal determinants gives log-majorization and hence (11). The endpoint is also explicitly included in [Vuong, *Sharp Hyperbolic Cutoffs and Dimension-Sharp Counterexamples for Reverse Araki-Type Inequalities*, Theorem 3.3](https://arxiv.org/html/2607.01263v1#S3.Thmtheorem3).

In the first line of (11), take $B=\sigma^{-\gamma}$, $C=\rho$, and $p=2q-1$. Since $\gamma(p+1)=p-1$,

\[
\operatorname{Tr}X^{2q-1}\sigma^{-\gamma}
\leq M_{2q-1}.
\tag{12}
\]

This proves the thermal bound. The extra weight in (11) is essential: ordinary unweighted ALT does not justify this step by itself.

## Exact reference filter

The reference gradient before centering is

\[
G_\sigma=
\frac{q}{(q-1)Z_q}
D(\sigma^{-r})
\left[\rho AX^{q-1}+X^{q-1}A\rho\right].
\tag{13}
\]

Because the matrix inside the derivative equals $Z_q\{\sigma^r,\eta_q\}$, divided differences give, in a $\sigma$ eigenbasis with eigenvalues $x,y$,

\[
(G_\sigma)_{xy}
=-\frac{\sinh(r\log(x/y))}{r(x-y)}(\eta_q)_{xy}.
\tag{14}
\]

The coefficient at $x=y$ is interpreted continuously as $-1/x$. Equivalently,

\[
\boxed{
Q_q=-m_r(\operatorname{ad}_{\log\sigma})
\left[\sigma^{-1/2}(\eta_q-\sigma)\sigma^{-1/2}\right],
\quad
m_r(u)=\frac{\sinh(ru)}{2r\sinh(u/2)},\quad m_r(0)=1.
}
\tag{15}
\]

This formula retains the noncommuting Fréchet derivative of the reference state. Replacing that derivative by an ordinary scalar power rule would miss the filter.

Let $u=\log(x/y)$. In the BKM dual norm, the entrywise coefficient of $|(\eta_q-\sigma)_{xy}|^2$ is

\[
\frac{\sinh^2(ru)}{r^2u(x-y)}.
\tag{16}
\]

Relative to the midpoint collision coefficient $1/\sqrt{xy}$, its ratio is

\[
F_r(u)=\frac{\sinh^2(ru)}{2r^2u\sinh(u/2)}.
\tag{17}
\]

For $0<r\leq1/4$, monotonicity of $\sinh(ru)/r$ in $r$ and $\tanh v\leq v$ give

\[
0<F_r(u)\leq F_{1/4}(u)
=\frac{4\tanh(u/4)}u\leq1.
\tag{18}
\]

Every expression is even in $u$ and has continuous value one at zero. Thus

\[
\operatorname{Tr}Q_q\Omega_\sigma(Q_q)
\leq
\operatorname{Tr}\left[
\sigma^{-1/4}(\eta_q-\sigma)\sigma^{-1/4}\right]^2
=e^{\widetilde D_2(\eta_q\Vert\sigma)}-1.
\tag{19}
\]

For $r>1/4$, $F_r(u)$ is unbounded as $|u|\to\infty$; the same comparison cannot be extended to $q>2$ with a dimension-independent constant.

The arithmetic-geometric mean inequality also gives

\[
e^{\widetilde D_2(\eta_q\Vert\sigma)}
\leq\operatorname{Tr}\eta_q^2\sigma^{-1}
=\frac{\operatorname{Tr}X^{2q}\sigma^{-1}}{Z_q^2}.
\tag{20}
\]

Apply the second line of (11) with

\[
B=\sigma^{-\gamma},\quad C=\rho,
\quad p=2q,\quad s=\gamma^{-1}=\frac p{p-2}.
\]

Since $\gamma(p+s)=p-1$, the numerator in (20) is at most $M_{2q}$. This completes the proof of (6).

## Entropy-pressure estimate for the thermal term

The thermal escort has a logarithmic information bound that is often more useful than its quadratic norm:

\[
\boxed{
D(\tau_q\Vert\rho)
\leq \widetilde D_2(\tau_q\Vert\rho)
\leq B_q:=\log M_{2q-1}-2\log Z_q
\leq\psi_P(2\epsilon).
}
\tag{21}
\]

The middle inequality follows from (6). The last uses $\widetilde D_q(\rho\Vert\sigma)\geq D(\rho\Vert\sigma)$. These comparisons are the usual monotonicity in the sandwiched order; see [Müller-Lennert et al., *On quantum Rényi entropies*](https://arxiv.org/abs/1306.3142). In particular $B_q\geq0$.

Let $W=W^*$ satisfy $\operatorname{Tr}\rho W=0$, and define its noncommutative pressure

\[
\Psi_\rho(t;W)=\log\operatorname{Tr}\exp(\log\rho+tW).
\tag{22}
\]

Positivity of $D(\tau_q\Vert e^{\log\rho+tW}/\operatorname{Tr}e^{\log\rho+tW})$ gives, for every $t>0$,

\[
\boxed{
|\operatorname{Tr}(\tau_q-\rho)W|
\leq\frac{B_q+\max\{\Psi_\rho(t;W),\Psi_\rho(-t;W)\}}t.
}
\tag{23}
\]

This is an exact finite-order estimate. It requires no commuting-state approximation and no ordinary thermal variance substituted for a modular norm.

For a family indexed by $N$, suppose at the chosen $q=1+\epsilon$ that

\[
\psi_P(2\epsilon)\leq b\,c_N\epsilon^2,
\qquad
\Psi_\rho(\pm t;W)\leq\frac a2c_Nt^2
\quad(0\leq t\leq t_0).
\tag{24}
\]

If $t_* =\epsilon\sqrt{2b/a}\leq t_0$, then (21)–(23) imply

\[
|\operatorname{Tr}(\tau_q-\rho)W|
\leq c_N\epsilon\sqrt{2ab}.
\tag{25}
\]

Only the two pressure values at $\pm t_*$ are needed; the interval condition in (24) is a convenient sufficient hypothesis. For $W=E_V=\mathcal E_B(V^c)$, the exact midpoint formula consequently gives

\[
\boxed{
|\mathcal J_q^{\rm mid}|
\leq\beta q\,c_N\sqrt{2ab}.
}
\tag{26}
\]

Thus a centered relative-modular cumulant and a conditional source pressure can close the thermal gradient factor with linear rank scaling. In contrast, using (6) and Cauchy–Schwarz directly would give a factor involving $\sqrt{e^{B_q}-1}$.

On the exact compensated path of [isentropic-marginal-transport.md](isentropic-marginal-transport.md), take $W=\mathcal E_B(V_\perp)$ with $V_\perp=V-\alpha H$ and $\alpha=\operatorname{Cov}_\beta(V,H)/\operatorname{Var}_\beta(H)$, with the source centered as in (22). The same estimate then tests the remaining component after the conserved-energy response has been removed. This substitution does not establish the conditional pressure hypothesis from the ordinary thermal equation of state.

There is also a global form of (23). With the CPTP Petz map $\mathcal R_B$ of [conditional-midpoint-response.md](conditional-midpoint-response.md), data processing yields

\[
D(\mathcal R_B(\tau_q)\Vert\mathsf R)
\leq D(\tau_q\Vert\rho)\leq B_q.
\tag{27}
\]

Applying the same entropy argument to $V^c$ and $\mathsf R$ bounds the exact recovered-state expectation by the global pressure $\log\operatorname{Tr}\exp(\log\mathsf R\pm tV^c)$. For a spatially uniform source this pressure is generally extensive in the full spatial volume. Equation (27) localizes the information cost but does not localize that pressure. The conditional pressure (22) must therefore be retained for the uniform-source flat-limit problem.

## Consequence and remaining SYM input

At a common finite regulator, the theorem applies to the actual thermal and vacuum restrictions on a gauge-invariant local algebra, using the compatible finite trace or central-block convention. It combines with the previously obtained vacuum BKM tangent bound as

\[
|\delta_\sigma\widetilde D_q|
\leq\sqrt{I_\sigma(\delta_\sigma)}
\sqrt{\frac{M_{2q}}{Z_q^2}-1}.
\tag{28}
\]

This is a concrete sufficient moment condition for that unequal reference pairing. It does not establish that its right side is $O(c_N)$ for SYM.

Three distinctions remain material:

* An $O(c_N)$ bound on $\log M_{2q}$ produces an exponential bound through (28). The linear thermal estimate (26) uses logarithmic information and source pressure instead of that quadratic route.
* The moment $M_{2q}$ has order strictly above two. Petz moments at these orders do not have a general data-processing theorem under restriction. A global moment bound cannot simply be passed to the local algebra, and ordinary ALT gives $Z_p\leq M_p$, the opposite direction needed to replace these hypotheses by sandwiched moments of the same order.
* The first derivative at $q=1$ is well behaved: $\psi_P(2\epsilon)=2\epsilon^2\operatorname{Var}_\rho(\log\rho-\log\sigma)+O(\epsilon^3)$ at a fixed faithful regulator. This Taylor expansion gives neither a uniform remainder nor the finite-$\epsilon$ estimate (24) in the growing-rank continuum theory.

The new open inputs are therefore explicit scalar quantities on the actual local states: the centered Petz cumulant in (24), the conditional pressure in (22), and either the reference escort norm in (19) or a controlled higher Petz ratio in (28). This note supplies their exact noncommutative connection to the paired derivative. It does not estimate the separate cross-cut boundary functional and does not promote protected vacuum two-point data to interacting thermal control.
