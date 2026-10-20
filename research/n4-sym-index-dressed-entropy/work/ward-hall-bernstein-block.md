# Deterministic Bernstein block and positive valuation

Date: 2026-10-20. A nonzero Hall Schur transition of valuation zero is the unique transition selected by $B_0$. Consecutive such transitions have an explicit fermionic description. After a transition whose least $u$-exponent is $r\geq1$, the next consecutive block of valuation-zero transitions has length at most $r-1$. Consequently, after the first positive-valuation transition, the remaining path length is bounded by the total transition valuation. These statements are unrestricted in the loss-prefix length. They do not yet give the required dimension-normalized bound for the full path sum.

## Convention

Use the Hall operator and width-off-diagonal part from [the width reduction](ward-hall-width.md):

$$
D_u=\sum_{r\geq0}u^rB_rh_r^\perp,
\qquad
T_u=D_u-\operatorname{diag}(u^{\lambda_1}).
$$

All shapes have one fixed positive degree. Write $v(\alpha,\beta)$ for the least exponent of the nonzero polynomial $[s_\beta]T_us_\alpha$. Its constant term comes from $B_0$ alone. Since $B_0s_\alpha$ is either zero or one signed Schur function, a given source has at most one outgoing transition of valuation zero.

For a partition $\lambda$, let

$$
S_\lambda=\{\lambda_i-i:i\geq1\}
$$

be its Maya occupied set. Let $D(\lambda)$ be its Durfee size and write its Frobenius coordinates as $(a_1,\ldots,a_D\mid b_1,\ldots,b_D)$, where $a_i=\lambda_i-i$ and $b_i=\lambda'_i-i$.

## Zero-valuation block

Bernstein straightening gives the following set transformation whenever it is nonzero:

$$
S_{B_0\lambda}=(S_\lambda-1)\cup\{-1\}.
\tag{1}
$$

The transformation vanishes precisely when $0\in S_\lambda$, because the inserted particle then collides with a shifted occupied particle. Equivalently, it is nonzero precisely when the smallest Frobenius arm $a_D$ is positive. In that case its Frobenius-coordinate action is

$$
(a_i\mid b_i)_{i=1}^D
\longmapsto
(a_i-1\mid b_i+1)_{i=1}^D.
\tag{2}
$$

Thus the Durfee size remains constant, including when the final smallest arm reaches zero. Iterating (1), a block of $j$ nonzero $B_0$ transitions exists if and only if

$$
S_\lambda\cap\{0,1,\ldots,j-1\}=\varnothing,
\qquad\text{equivalently}\qquad j\leq a_D.
\tag{3}
$$

Its final Maya set is $(S_\lambda-j)\cup\{-1,\ldots,-j\}$. Put $q=D(\lambda)$. In ordinary row coordinates the final shape is

$$
\beta_i=
\begin{cases}
\lambda_i-j,&i\leq q,\\
q,&q<i\leq q+j,\\
\lambda_{i-j},&i>q+j.
\end{cases}
\tag{4}
$$

Only the first $q$ rows lose boxes. Every later row weakly gains. Hence the block has exact endpoint intersection deficit

$$
|\lambda|-|\lambda\cap\beta|=qj.
\tag{5}
$$

The signs of the $B_0$ contributions multiply to $(-1)^{qj}$. The complete transition polynomials, including their positive powers of $u$, also have an explicit product. At the $t$th step, the two Bernstein exponents are $0$ and $a_q-t+1$. Therefore

$$
\prod_{t=1}^j[s_{\lambda^{(t)}}]T_us_{\lambda^{(t-1)}}
=(-1)^{qj}\prod_{t=0}^{j-1}(1-u^{a_q-t}).
\tag{6}
$$

All displayed exponents are distinct positive integers. In the coefficient norm at $0\leq U<1$, the entire block consequently costs at most the single factor

$$
\left\|\prod_{t=1}^j[s_{\lambda^{(t)}}]T_us_{\lambda^{(t-1)}}\right\|_U
\leq\prod_{t=0}^{j-1}(1+U^{a_q-t})
\leq(-U;U)_\infty.
\tag{7}
$$

## Block after a positive-valuation transition

Consider a nonzero transition $\alpha\to\beta$ and let $q\geq1$ be its exact coordinate-loss prefix: precisely rows $1,\ldots,q$ lose boxes. The two possible Bernstein insertion rows are $q$ and $q+1$. Both occur, since their exponents are distinct and $T_1=0$. Thus its complete coefficient has the form

$$
[s_\beta]T_us_\alpha
=(-1)^q u^r(1-u^h),
\qquad
r=\beta_{q+1}-q\geq0,
\qquad
h=\beta_q-\beta_{q+1}+1\geq1.
\tag{8}
$$

Suppose $r\geq1$. Then $\beta_{q+1}=q+r\geq q+1$, so $D=D(\beta)\geq q+1$. The smallest arm of $\beta$ obeys

$$
a_D(\beta)=\beta_D-D
\leq\beta_{q+1}-D
=q+r-D
\leq r-1.
\tag{9}
$$

Equation (3) now proves the unrestricted block-length bound

$$
\boxed{\text{The consecutive valuation-zero block following this transition has length at most }r-1.}
\tag{10}
$$

This uses the least exponent of the complete transition polynomial. It does not apply to an arbitrarily selected higher Bernstein exponent.

## Total suffix length

Decompose any Schur path into its initial valuation-zero block, followed by positive-valuation transitions with valuations $r_1,\ldots,r_e\geq1$. Let $\ell_i$ be the number of consecutive valuation-zero transitions immediately after the $i$th positive transition. The final such block may be empty. By (10), $0\leq\ell_i\leq r_i-1$, and therefore

$$
\boxed{
j-j_0=e+\sum_{i=1}^e\ell_i
\leq\sum_{i=1}^e r_i=:V.
}
\tag{11}
$$

Here $j$ is total path length and $j_0$ is the length of its initial valuation-zero block. The number $V$ is also the valuation of the complete product of transition polynomials, because their least coefficients are nonzero and valuations add under multiplication.

If the entire path has endpoint intersection deficit $\delta$, prefix monotonicity from [the fixed-tail argument](ward-hall-finite-tail.md#prefix-defect) gives

$$
q_0j_0\leq\delta,
\tag{12}
$$

where $q_0$ is the Durfee size of the initial shape. Indeed, the initial block has prefix loss $q_0j_0$ at row $q_0$, and this prefix loss cannot decrease later. Thus only the initial deterministic block can be long without paying positive valuation.

## Scope

Equations (10) and (11) remove the freedom to place finitely many positive-valuation events arbitrarily far apart after the first such event. They do not control the horizontal-strip choices at positive-valuation transitions or the contracted character multiplicities. Nor can the block norm (7) simply be paid independently for every block: that would introduce a radius-dependent exponential base.

A complete unrestricted estimate still requires control of the positive-valuation transitions using additional endpoint, representation-dimension, or signed-recombination information. The deterministic-block statement alone supplies no universal generating-function bound for those transitions. No normalized counterexample or universal unrestricted path bound is proved here.
