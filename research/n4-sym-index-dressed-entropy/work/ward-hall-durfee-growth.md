# Durfee growth along a Hall path

Date: 2026-10-20. The Durfee size is nondecreasing along every nonzero Hall Schur transition, and increases by at most one at a step. A path of endpoint intersection deficit at most $b$ consequently has at most $\lfloor\sqrt b\rfloor$ rank increases. Positive valuation also pays for the difference between the Durfee size and the positive-loss prefix. These are unrestricted structural statements; they do not close the joint tableau and character contraction.

## One transition

Let $\alpha\to\beta$ be a nonzero off-diagonal transition. Its exact positive-loss prefix has length $q\geq1$, and its complete coefficient is

$$
[s_\beta]T_us_\alpha
=(-1)^q u^r(1-u^h),
\qquad
r=\beta_{q+1}-q\geq0,
\qquad
h=\beta_q-\beta_{q+1}+1\geq1.
\tag{1}
$$

Use the [two-term identity](ward-hall-tableau-normalization.md#two-term-transition) and let $\nu$ be the unique horizontal-strip remainder in its minimal-exponent term:

$$
\alpha/\nu\text{ is a horizontal }r\text{-strip},
\qquad
B_rs_\nu=(-1)^q s_\beta.
\tag{2}
$$

Write $D(\lambda)$ for Durfee size. Horizontal interlacing gives

$$
\alpha_i\geq\nu_i\geq\alpha_{i+1},
\qquad
D(\nu)\in\{D(\alpha)-1,D(\alpha)\}.
\tag{3}
$$

For $r\geq1$, Bernstein insertion transforms the Maya occupied set by

$$
S_\beta=(S_\nu-1)\cup\{r-1\}.
\tag{4}
$$

There is no collision because the Bernstein term is nonzero. Since $r-1\geq0$, this implies

$$
D(\beta)=D(\nu)+1-\mathbf1_{\{0\in S_\nu\}}.
\tag{5}
$$

If $D(\nu)=D(\alpha)-1=D-1$ and $D\geq2$, interlacing forces $\nu_{D-1}\geq\alpha_D\geq D$. The smallest Frobenius arm of $\nu$ is therefore positive, so $0\notin S_\nu$. If $D=1$ and $D(\nu)=0$, then $\nu$ is empty and again $0\notin S_\nu$. Thus a decrease during the stripping step is always restored by the insertion step. Equations (3)--(5) prove

$$
\boxed{D(\beta)\in\{D(\alpha),D(\alpha)+1\}.}
\tag{6}
$$

When $r=0$, the transition is the deterministic $B_0$ step, which preserves Durfee size by [the zero-run formula](ward-hall-fermionic-zero-run.md#zero-valuation-block). Hence (6) also covers valuation zero.

There is a shorter proof of monotonicity alone. If $D(\beta)<D(\alpha)=D$, row $D$ loses a cell, so $q\geq D$. But $\beta_q\geq\beta_{q+1}=q+r\geq q$ gives $D(\beta)\geq q$, a contradiction.

## Endpoint deficit

Consider a path with initial shape $\alpha$, final shape $\beta$, and endpoint intersection deficit

$$
\delta=|\alpha|-|\alpha\cap\beta|.
$$

Put $D_0=D(\alpha)$ and $D_1=D(\beta)$. All cells in the square

$$
D_0<i,j\leq D_1
$$

belong to $\beta$ and not to $\alpha$. Therefore

$$
(D_1-D_0)^2\leq|\beta\setminus\alpha|=\delta.
$$

Since each increase in (6) is exactly one, this proves

$$
\boxed{
\#\{\text{Durfee-increasing transitions}\}
=D_1-D_0\leq\lfloor\sqrt\delta\rfloor.
}
\tag{7}
$$

For a character-retained path, the established selection rule gives $\delta\leq b$, where $b=|\mu|-\mu_1$. Hence the number of increases is at most $\lfloor\sqrt b\rfloor$, independently of external degree.

## Valuation and loss prefix

Let $D_t$ be the Durfee size after transition $t$, and let $q_t,r_t$ be its loss-prefix length and least exponent. If $r_t>0$, then $\beta_{q_t+1}=q_t+r_t\geq q_t+1$, so $D_t\geq q_t+1$. Monotonicity of the rows then gives

$$
r_t=\beta_{q_t+1}-q_t
\geq\beta_{D_t}-q_t
\geq D_t-q_t.
$$

For a valuation-zero transition, the target has $\beta_{q_t+1}=q_t$ and $\beta_{q_t}\geq q_t$, so $D_t=q_t$. Thus every transition satisfies

$$
\boxed{0\leq D_t-q_t\leq r_t,}
\tag{8}
$$

with equality $D_t=q_t$ precisely in the valuation-zero case. In particular, at fixed rank $D$, a positive transition of valuation one must have $q=D-1$. A valuation-one transition that increases the rank must have $q$ equal to the preceding rank.

Here is a mixed length consequence that retains the endpoint deficit. Let

$$
V=\sum_t r_t,\qquad j=\text{path length}.
$$

For any integer $1\leq R\leq D_0$, every transition with $q_t\geq R$ increases the cumulative prefix loss at row $R$ by at least $R$. Prefix monotonicity and its endpoint upper bound $\delta$ imply that there are at most $\delta/R$ such transitions. For each remaining transition, (6) and (8) give

$$
r_t\geq D_t-q_t\geq D_0-R+1.
$$

Consequently

$$
\boxed{
j\leq\frac{\delta}{R}+\frac{V}{D_0-R+1},
\qquad 1\leq R\leq D_0.
}
\tag{9}
$$

Taking $R=\lceil D_0/2\rceil$ yields the convenient bound

$$
D_0j\leq2(\delta+V).
\tag{10}
$$

This complements the [deterministic suffix bound](ward-hall-fermionic-zero-run.md#total-suffix-length): it pays for a long path at high initial Durfee rank using endpoint loss or positive valuation.

## Remaining gap

The rank history now has at most $\sqrt b$ increases, and excursions of the loss prefix below the current rank are charged to valuation by (8). These facts restrict how high-prefix and low-prefix transitions can be interleaved.

They do not control the number of horizontal-strip choices during positive-valuation transitions. In particular, they do not remove the source removal-tableau factor from the known intersection contraction, nor replace its sum by a universal exponential in $b$. A dimension-normalized or signed estimate of that remaining paired branching is still required.
