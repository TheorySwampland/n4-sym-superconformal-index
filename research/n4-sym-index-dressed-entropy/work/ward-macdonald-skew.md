# Normalized Macdonald skew estimate

This note proves a uniform bound for each normalized Macdonald power-sum coefficient when $|q|$ lies in a compact subdisk and the ordinary second parameter $t$ lies on the unit circle. Duality moves the compact parameter into the direction in which the existing row-interaction expansion converges. Restricting its active rows to a prescribed pair of endpoints removes the rank and background-degree factors. The same argument bounds skew evaluation at the alphabets $-1$ and $a-1$. Combined with [the gap valuation](ward-macdonald-gap.md), it gives summable geometric decay across empty columns. These are new deductions awaiting independent review.

## Statement

Let $\mu\subset\lambda$, $m=|\lambda|-|\mu|\ge1$, and define

$$
A_{\lambda\mu}^{(m)}=[P_\lambda]p_mP_\mu,
\qquad
J_{\lambda\mu}^{(m)}
=\frac{1-t^m}{1-q^m}A_{\lambda\mu}^{(m)},
$$

$$
\mathcal F_{\lambda\mu}^{(m)}
=(J_{\lambda\mu}^{(m)})^2\frac{b_\mu(q,t)}{b_\lambda(q,t)}.
$$

Fix $0\le Q<1$. One explicit positive radius is obtained from

$$
h_Q=\frac2{1-Q},
\qquad
B_Q=\frac{(1+Q)^2}{(1-Q)^2},
\qquad
K_Q=\frac{2B_Q}{1-Q},
$$

$$
\varepsilon_Q=\frac1{4e(K_Q+1)},
\qquad
z_Q=\frac{\varepsilon_Q}
{h_Q\exp(1+K_Q+2eK_Q)},
\qquad C_Q=z_Q^{-1}.
$$

Then

$$
\boxed{\quad
\sup_{|q|\le Q,\ |t|=1}
|J_{\lambda\mu}^{(m)}|
\sqrt{|b_\mu/b_\lambda|}
\le\frac m2 C_Q^m.
\quad}
$$

In fact the proof gives the stronger joint Wiener estimate

$$
\boxed{\quad
\|\mathcal F_{\lambda\mu}^{(m)}\|_{t=1,q=Q}
\le\frac{m^2}{4}C_Q^{2m}.
\quad}
$$

The normalized quantity is interpreted through its regular product expression at roots of unity; the proof initially uses generic parameters.

Let $g=g(\lambda/\mu)$ be the number of empty columns strictly between the first and last added columns. For $0\le Q<Q_1<1$, the bound sharpens to

$$
\boxed{\quad
|J_{\lambda\mu}^{(m)}(q,t)|\sqrt{|b_\mu/b_\lambda|}
\le\frac m2 C_{Q_1}^m
\left(\frac Q{Q_1}\right)^g,
\qquad |q|\le Q,\ |t|=1.
\quad}
$$

For $Q=0$ the usual convention gives zero when $g>0$ and factor one when $g=0$.

## Dual coefficient

Set $\alpha=\lambda'$ and $\beta=\mu'$. The dual ordinary Macdonald parameters are $(a,s)=(t,q)$. Macdonald duality gives

$$
\omega_{q,t}p_m
=(-1)^{m-1}\frac{1-q^m}{1-t^m}p_m,
\qquad
\omega_{q,t}P_\nu(q,t)=Q_{\nu'}(t,q),
$$

$$
b_{\nu'}(t,q)=b_\nu(q,t)^{-1}.
$$

These identities, with their primary source, are also recorded in [normalized-pieri.md](normalized-pieri.md#transposed-macdonald-insertion). Write

$$
a_P=[P_\alpha(a,s)]p_mP_\beta(a,s),
\qquad
a_Q=[Q_\alpha(a,s)]p_mQ_\beta(a,s).
$$

Applying $\omega_{q,t}$ to the original multiplication identity gives

$$
J_{\lambda\mu}^{(m)}=(-1)^{m-1}a_Q.
$$

Since $Q_\nu=b_\nu P_\nu$,

$$
a_Q=\frac{b_\beta(a,s)}{b_\alpha(a,s)}a_P,
$$

and therefore

$$
\boxed{\qquad
\mathcal F_{\lambda\mu}^{(m)}=a_Pa_Q,
\qquad
|J_{\lambda\mu}^{(m)}|\sqrt{|b_\mu/b_\lambda|}
=\sqrt{|a_Pa_Q|}.
\qquad}
\tag{1}
$$

Thus no absolute bound on a complete hook quotient is required. It is enough to bound the two raw multiplication coefficients in the dual bases, uniformly for $|a|\le1$ and $|s|\le Q$.

## Dual Pieri factor

Work temporarily with $L$ rows, where $L\ge\ell(\alpha)$. For a legal vertical strip $\kappa=\nu+\mathbf1_A$, define

$$
F(\delta,d)
=\frac{(1-a^\delta s^{d-1})(1-a^{\delta-1}s^{d+1})}
{(1-a^\delta s^d)(1-a^{\delta-1}s^d)}.
$$

In the $P$ basis the elementary coefficient is

$$
[P_\kappa]e_{|A|}P_\nu
=\prod_{\substack{i<j\\i\notin A,\ j\in A}}
F(\nu_i-\nu_j,j-i).
\tag{2}
$$

For the $Q$ basis, the hook quotient cancels this orientation of interaction and leaves

$$
[Q_\kappa]e_{|A|}Q_\nu
=\prod_{i\in A}H_i(\nu_i)
\prod_{\substack{i<j\\i\in A,\ j\notin A}}
F(\nu_i-\nu_j+1,j-i),
\tag{3}
$$

$$
H_i(n)=\frac{1-a^{n+1}s^{L-i}}{1-a^ns^{L-i+1}}.
$$

The exact hook-product derivation of (3) is in [ward-bound.md](ward-bound.md#elementary-multiplication-in-the-q-basis). Every denominator in (2) or (3), after the stated legal gap restriction, contains a strictly positive power of the compact parameter $s$. In particular, no pure-$a$ pole is being bounded here.

Use the full-lattice extension of [macdonald-cycle.md](macdonald-cycle.md#extension-of-the-pieri-operator). For (2), set the pair factor to zero if its gap is nonpositive and its row distance is one, and to one if its gap is nonpositive and its distance is larger. For (3), set a reverse pair factor to one when $\nu_i-\nu_j<0$, freeze $H_i(n)=1$ for $n<0$, and add a zero wall factor for an inactive upper row and active adjacent lower row with nonpositive gap. These extensions preserve the partition chamber and make every coefficient a local function of its supporting coordinates.

Let $\|\cdot\|_{1,Q}$ be the joint Wiener norm in $(a,s)$ at radii $(1,Q)$. Exact subtraction gives, for a positive gap,

$$
F(\delta,d)-1
=-\frac{(a-s)(1-s)a^{\delta-1}s^{d-1}}
{(1-a^\delta s^d)(1-a^{\delta-1}s^d)}.
$$

Consequently all extended edge corrections, including the adjacent wall, satisfy

$$
\|g_{ij}\|_{1,Q}\le b_d:=B_QQ^{d-1},
\qquad d=j-i\ge1,
$$

and $\|H_i\|_{1,Q}\le h_Q$. At $Q=0$, the convention $Q^0=1$ leaves only the distance-one bound. The total two-sided incidence sum is $2\sum_db_d=K_Q$.

## Polymer majorant

Expand each pair factor as $1+g$. Each connected graph component is a polymer $\gamma$, with nonempty active set $A_\gamma$, support $V_\gamma$, active degree $r_\gamma=|A_\gamma|$, and size $s_\gamma=|V_\gamma|$. Isolated active rows are allowed; isolated inactive rows are omitted. In either basis its operator has coefficient-norm majorant

$$
w_\gamma=h_Q^{r_\gamma}\prod_{e\in\gamma}b_{|e|}.
$$

This uses $h_Q\ge1$ also for the $P$ basis. Operators with disjoint supports commute, and the graph expansion of the elementary generating operator is exactly its compatible-family polynomial.

The activity calculation in [ward-bound.md](ward-bound.md#elementary-multiplication-in-the-q-basis) applies simultaneously to both bases. Briefly, the connected-graph sum is bounded by a spanning-tree sum times $\exp(K_Qr_\gamma)$. After including $e^{s_\gamma}$, the active-root and inactive-root majorants obey

$$
U=zh_Qe^{1+K_Q}e^{K_QV},
\qquad V=e\,e^{K_QU}.
$$

At $z=z_Q$ the region $U\le\varepsilon_Q$, $V\le2e$ is preserved. Subtract the inadmissible isolated inactive root. This gives, uniformly in $L$ and the prescribed row $i$,

$$
\boxed{\qquad
\sum_{\gamma:\,i\in V_\gamma}
z_Q^{r_\gamma}w_\gamma e^{s_\gamma}<\frac12.
\qquad}
\tag{4}
$$

The same estimate has the factor-two margin needed for absolute convergence of the scalar heap majorant.

## Endpoint restriction

Define

$$
S=\{i:\alpha_i>\beta_i\}.
$$

Every polymer shifts its active coordinates upward by one. Hence any operator product that contributes to the coefficient from $\beta$ to $\alpha$ can use active rows only in $S$, even if an intermediate lattice point lies outside the partition chamber. Also $|S|\le m$.

Restrict the polymer alphabet to those $\gamma$ with $A_\gamma\subset S$. Inactive helper rows may lie anywhere; they remain in the supports and in the activity sum (4). This restriction is imposed only when bounding the specified endpoint coefficient. It does not assert that the full elementary operator preserves this active set.

Put $u_\gamma=z_Q^{r_\gamma}w_\gamma$. The exact weighted heap identity expresses the logarithmic derivative of the elementary generating operator as a sum over pyramids, namely heaps with a unique minimal polymer, weighted by its active degree. On the partition chamber this derivative is $\sum_{m\ge1}(-1)^{m-1}z^mM_{p_m}$.

The scalar clique-ratio estimate from [macdonald-cycle.md](macdonald-cycle.md#heap-cancellation) bounds the positive total weight of pyramids with minimum $\gamma$ by $u_\gamma e^{s_\gamma}$. Charging its active degree only to the allowed rows gives

$$
\begin{aligned}
\sum_{\text{restricted pyramids }H}
r_{\min H}\prod_{\gamma\in H}u_\gamma
&\le\sum_{\gamma:\,A_\gamma\subset S}
r_\gamma u_\gamma e^{s_\gamma}\\
&=\sum_{i\in S}\sum_{\substack{\gamma:\,A_\gamma\subset S\\i\in A_\gamma}}
u_\gamma e^{s_\gamma}
\le\frac{|S|}{2}.
\end{aligned}
\tag{5}
$$

Helpers are not charged in this last count, although their activity was included in (4). Taking the degree-$m$ coefficient in (5) proves, in both dual bases,

$$
\|a_P\|_{1,Q},\ \|a_Q\|_{1,Q}
\le\frac{|S|}{2}z_Q^{-m}
\le\frac m2C_Q^m.
\tag{6}
$$

No factor depends on the sizes of $\alpha$ and $\beta$. Choosing $L\ge\ell(\alpha)$ is enough: all degree-increasing paths that leave this row cutoff cannot return to $\alpha$. The stable coefficients are therefore already recovered. Equations (1) and (6) prove the first theorem.

Since (6) is a coefficient-norm bound in both dual parameters, the product identity $\mathcal F=a_Pa_Q$ proves the stated joint Wiener estimate as well.

## Skew alphabet consequence

The same endpoint restriction controls all heaps, not just pyramids. Let $Z_S(u)$ be the scalar signed clique polynomial for the restricted alphabet. Its inverse is the generating series of all positive heaps. The clique-ratio estimate gives

$$
Z_S(u)^{-1}
\le\exp\!\left(\sum_{\gamma:\,A_\gamma\subset S}
u_\gamma e^{s_\gamma}\right)
\le e^{|S|/2}.
\tag{7}
$$

For example, the first inequality follows by deleting the polymer labels one at a time and multiplying the bounds $|Z_{T\setminus\{\gamma\}}/Z_T|\le e^{u_\gamma e^{s_\gamma}}$. Positivity and absolute convergence identify this scalar inverse with the positive heap sum. The sum over compatible families alone is bounded by the same exponential.

Since $E(-z)^{-1}=\sum_{m\ge0}h_mz^m$, (7) bounds each fixed-endpoint $h_m$ coefficient in both dual bases. The compatible-family estimate bounds $e_m$. With

$$
C_Q^{\mathrm h}=e^{1/2}C_Q,
$$

all four raw coefficients are bounded by $(C_Q^{\mathrm h})^m$.

The original Cauchy multiplication operator is

$$
\mathcal H(z)
=\exp\!\left(\sum_{k\ge1}
\frac{1-t^k}{1-q^k}\frac{z^kp_k}{k}\right).
$$

Its matrix coefficients are $z^{|\lambda|-|\mu|}Q_{\lambda/\mu}[1]$, and its inverse has coefficients $z^{|\lambda|-|\mu|}Q_{\lambda/\mu}[-1]$. Under $\omega_{q,t}$ these operators become $E(z)$ and $E(z)^{-1}=\sum_m(-1)^mh_mz^m$, respectively. As in (1), the original normalized coefficient is the geometric mean of the corresponding dual $P$ and $Q$ coefficients. Therefore

$$
\boxed{\quad
|Q_{\lambda/\mu}[\pm1;q,t]|
\sqrt{|b_\mu/b_\lambda|}
\le(C_Q^{\mathrm h})^m.
\quad}
\tag{8}
$$

Here $-1$ is the negative alphabet, with every power sum equal to $-1$.

The skew coproduct gives

$$
Q_{\lambda/\mu}[a-1]
=\sum_{\nu}a^{|\lambda|-|\nu|}
Q_{\lambda/\nu}[1]Q_{\nu/\mu}[-1].
$$

Only horizontal strips $\lambda/\nu$ contribute. There are at most $2^m$ such intermediate diagrams, and the normalized hook factors telescope through $\nu$. Hence

$$
\boxed{\quad
\sup_{|a|=1}|Q_{\lambda/\mu}[a-1;q,t]|
\sqrt{|b_\mu/b_\lambda|}
\le(2C_Q^{\mathrm h})^m.
\quad}
\tag{9}
$$

This is a polynomial of degree at most $m$ in $a$. Its derivative at $a=1$ equals $J_{\lambda\mu}^{(m)}$, so ordinary Bernstein also gives an exponential bound for $J$. The direct pyramid argument (6) gives the smaller constant and is the primary proof of the theorem.

## Geometric gap decay

The theorem in [ward-macdonald-gap.md](ward-macdonald-gap.md) gives $v_q(A_{\lambda\mu}^{(m)})\ge g$. Its paired consequence is $v_q(\mathcal F_{\lambda\mu}^{(m)})\ge2g$. All joint coefficients of $\mathcal F$ below this $q$ degree therefore vanish. Comparing the $q$ weights at $Q$ and $Q_1$ gives

$$
\boxed{\quad
\|\mathcal F_{\lambda\mu}^{(m)}\|_{t=1,q=Q}
\le\frac{m^2}{4}C_{Q_1}^{2m}
\left(\frac Q{Q_1}\right)^{2g},
\qquad 0\le Q<Q_1<1.
\quad}
$$

This is stronger than the corresponding pointwise Schwarz estimate. Taking square roots of the pointwise bound proves the second theorem. The root regularity of [ward-macdonald-root.md](ward-macdonald-root.md) extends it to every $t$ on the unit circle.

## Taylor localization of the one-body factor

For a coefficient through order $q^a$, the auxiliary row cutoff may be chosen with $L>\max S+a$. Every active one-body factor then satisfies

$$
H_i(n)=\frac{1-t^{n+1}q^{L-i}}{1-t^nq^{L-i+1}}
\equiv1\pmod{q^{a+1}}.
$$

Thus it contributes no absolute-height exponent at that Taylor order. The remaining $Q$-basis reverse edge is

$$
-\frac{(t-q)(1-q)t^\delta q^{d-1}}
{(1-t^{\delta+1}q^d)(1-t^\delta q^d)},
\qquad \delta=\nu_i-\nu_j\ge0.
$$

Its $t$ exponents involve only height differences and the extra constant one. Every intermediate coordinate obeys $\nu_i=\beta_i+k_i$ with $0\le k_i\le m$. In original occupation variables,

$$
\beta_i-\beta_j=\mu'_i-\mu'_j
=\sum_{r=i}^{j-1}m_r(\mu).
$$

This identifies the occupation interval entering the Taylor degree of a reverse edge. Inactive helpers remain present; increasing the auxiliary cutoff removes only the one-body contribution at the requested order.

## Operator consequence

The preceding results control normalized skew coefficients uniformly in the background and give geometric tails in the number of empty columns. The full all-mode bound $\|T_m:\Lambda_n\to\Lambda_{n+m}\|\le C(Q)^m\sqrt{n+m}$ is proved in [ward-macdonald-allmode.md](ward-macdonald-allmode.md). That proof expands in $q$ first, bounds the local polynomial degree of each coefficient, and uses the root zeros to recover capped occupation factors before summing over column positions. The complementary weighted rational method is recorded in [ward-rational-division.md](ward-rational-division.md). The resulting exponential base depends on the fixed radius $Q<1$.
