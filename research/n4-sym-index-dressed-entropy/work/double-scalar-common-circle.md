# Double scalar common circle

Date: 2026-10-18. The double scalar functional has an exact exterior expansion whose free centers all lie on the unit circle. The expansion is grouped at fixed center count, hence at fixed deficit. Its proof crosses the two scalar walls successively: the first wall produces horizontal rows, and a symmetric sum over row lengths makes the second wall an ordinary one-color Cauchy determinant problem. The surviving strings of rows are exactly Young diagrams.

The grouping is essential. An individual Young-list kernel can have a pole when two centers coincide, even at generic scalar parameters. The finite shape sum is taken **inside** the center integral; the proof establishes its holomorphy there. This note supplies an algebraic continuation formula, not a signed-pressure estimate. The new argument awaits independent review.

The source and physical normalization agree with [double-scalar-grouping.md](double-scalar-grouping.md). The one-color edge argument is included below, in the convention of [scalar-chain-continuation.md](scalar-chain-continuation.md).

## Functional and statement

Put

$$
W_{t,u}(x)=\frac{(1-x)(1-tu x)}{(1-tx)(1-ux)},
\qquad
Q_{t,u}(x)=W_{t,u}(x)W_{t,u}(x^{-1}),
\qquad
c(t,u)=\frac{1-tu}{(1-t)(1-u)}.
\tag{1}
$$

For a symmetric function $F$ holomorphic on a gauge annulus, initially define

$$
\mathcal Z_N[F]
=\frac{c(t,u)^N}{N!}
\oint_{\mathbb T^N}
\prod_{i<j}Q_{t,u}(z_i/z_j)F(z)
\prod_i\frac{dz_i}{2\pi iz_i},
\qquad |t|,|u|<1.
\tag{2}
$$

Common-scale invariance is useful for the physical application, but the local proof also works for arbitrary symmetric holomorphic $F$ on a product annulus containing the configurations used below. Joint scalar dependence of $F$ is allowed and is retained.

Write a nonempty Young diagram as $\lambda=(a_0\ge\cdots\ge a_{h-1}>0)$, with contents $\chi_{ij}=t^iu^j$ for $0\le i<a_j$. Put

$$
\mathcal E_\lambda
=\prod_{s\in\lambda}
(1-t^{a_\lambda(s)+1}u^{-l_\lambda(s)})
(1-t^{-a_\lambda(s)}u^{l_\lambda(s)+1}),
$$

$$
A_\lambda=c^{|\lambda|}C_\lambda
=\frac{(1-tu)\displaystyle\prod_{s\ne(0,0)}
(1-\chi_s^{-1})(1-tu\chi_s)}{\mathcal E_\lambda}.
\tag{3}
$$

Thus $A_{(1)}=c$. For an ordered list $\boldsymbol\lambda=(\lambda_1,\ldots,\lambda_r)$ and centers $v$, let

$$
V_{\boldsymbol\lambda}(v)
=\bigcup_{\alpha=1}^r\{v_\alpha\chi_s:s\in\lambda_\alpha\},
$$

$$
\mathcal K_{\boldsymbol\lambda}(v)
=\prod_{\alpha<\beta}
\prod_{s\in\lambda_\alpha,\,b\in\lambda_\beta}
Q_{t,u}\!\left(\frac{v_\alpha\chi_s}{v_\beta\chi_b}\right).
\tag{4}
$$

All rational products in this note are canceled algebraically before evaluation. In particular, the displayed box product is not a prescription for multiplying separate zero and infinite values.

Define the finite, grouped integrand

$$
\mathcal G_{N,r}(v;t,u;F)
=\sum_{\substack{\lambda_1,\ldots,\lambda_r\ne\varnothing\\
\sum_\alpha|\lambda_\alpha|=N}}
\left(\prod_\alpha A_{\lambda_\alpha}\right)
\mathcal K_{\boldsymbol\lambda}(v)
F(V_{\boldsymbol\lambda}(v)).
\tag{5}
$$

The sum is initially a meromorphic function of the centers. In the sufficient exterior cone specified below, its center singularities on $\mathbb T^r$ are removable, and the continued interior functional satisfies

$$
\boxed{
\mathcal Z_N^{\mathrm{ac}}[F]
=\sum_{r=1}^N\frac1{r!}
\oint_{\mathbb T^r}\mathcal G_{N,r}(v;t,u;F)
\prod_{\alpha=1}^r\frac{dv_\alpha}{2\pi iv_\alpha}.
}
\tag{6}
$$

Equivalently, factor $c^N$ out of (5) and replace every $A_\lambda$ by $C_\lambda$. There is no factor $1/|\lambda|$ attached to a cluster.

For a convenient explicit domain, assume the source is holomorphic whenever every logarithmic radial gauge ratio has absolute value less than $\eta>0$, with an open margin. For fixed $N$, a conservative sufficient choice is

$$
0<a:=\log|t|<\frac{\eta}{64N},
\qquad
0<b:=\log|u|<\frac{a}{64N^2}.
\tag{7}
$$

The source must also be jointly holomorphic along the scalar continuation used below. The phases can be generic; the modulus inequalities keep the relevant mixed monomials separated from one. This is a sufficient cone, not a claim that (6), interpreted as an ordinary grouped torus integral, holds throughout the whole exterior chamber. Interchanging $t$ and $u$ gives the transposed cone. Meromorphic continuation beyond these cones must retain its contour meaning.

## One-color wall lemma

For a scalar $q$, set

$$
Q_q(x)=\frac{(1-x)(1-x^{-1})}{(1-qx)(1-q/x)},
\qquad
I_m(q;H)=\frac1{m!}\oint_{\mathbb T^m}
\prod_{i<j}Q_q(z_i/z_j)H(z)\,d\mu(z).
\tag{8}
$$

Suppose $H$ is symmetric and holomorphic on an annulus containing every configuration
$\bigcup_\alpha\{v_\alpha,qv_\alpha,\ldots,q^{\ell_\alpha-1}v_\alpha\}$, $|v_\alpha|=1$, $\sum\ell_\alpha=m$, with an open margin. Its continuation from $|q|<1$ to $|q|>1$ is

$$
\begin{aligned}
I_m^{\mathrm{ac}}(q;H)
={}&\sum_{r=1}^m\frac1{r!}
\sum_{\substack{\ell_1+\cdots+\ell_r=m\\\ell_\alpha\ge1}}
\left(\prod_\alpha d_{\ell_\alpha}(q)\right)\\
&\quad\times\oint_{\mathbb T^r}
\prod_{\alpha<\beta}\prod_{i=0}^{\ell_\alpha-1}
\prod_{j=0}^{\ell_\beta-1}
Q_q(q^{i-j}v_\alpha/v_\beta)
H\!\left(\bigcup_\alpha\{q^iv_\alpha\}_{i=0}^{\ell_\alpha-1}\right)d\mu(v),
\end{aligned}
\tag{9}
$$

where

$$
d_\ell(q)=(-1)^{\ell-1}q^{-\ell(\ell-1)/2}
\frac{(1-q)^\ell}{1-q^\ell}.
\tag{10}
$$

Here $d_\ell$ is also the successive positive residue of the internal $Q_q$ string. The cross-string product has the canceled form

$$
\prod_{i=0}^{A-1}\prod_{j=0}^{B-1}Q_q(q^{i-j}x)
=q^{-AB}\frac{(1-x)(1-q^{A-B}x)}
{(1-q^Ax)(1-q^{-B}x)}.
\tag{11}
$$

In particular it has no pole at $x=1$, and its denominators are nonzero on $|x|=1$, $|q|>1$.

To prove the lemma, the ordinary Cauchy determinant gives

$$
\det\left[\frac1{1-qz_i/z_j}\right]
=q^{\binom m2}(1-q)^{-m}\prod_{i<j}Q_q(z_i/z_j).
\tag{12}
$$

Expand this determinant into permutation cycles and test one directed cycle of length $h$ against a Laurent monomial $z^n$. Unbalanced monomials integrate to zero. For a balanced monomial put $s_i=\sum_{j=1}^i n_j$ and $E=-\sum_i s_i$. Its interior geometric indices are $k_i=C-s_i\ge0$, so the continued cycle integral is

$$
\frac{q^{E+h\max_i s_i}}{1-q^h}.
\tag{13}
$$

Retain a nonempty set $S$ of cycle edges and contract every other edge by $z_{i+1}=qz_i$. Every retained exterior denominator has geometric indices $k_i\le-1$, and its contracted exterior integral is

$$
\frac{(-1)^{|S|+1}q^{E+h\min_{i\in S}s_i}}{1-q^h}.
\tag{14}
$$

The finite identity

$$
\sum_{\varnothing\ne S\subseteq\{1,\ldots,h\}}
(-1)^{|S|+1}x^{\min_{i\in S}s_i}
=x^{\max_i s_i}
\tag{15}
$$

proves the contraction rule. Sort the $s_i$, breaking ties by labels: the total coefficient for a fixed smallest selected label is $(1-1)^{h-j}$, so only the last label survives. This avoids any product of formal delta distributions.

Each original cycle retains at least one edge. The contracted edges are therefore disjoint directed paths. If their lengths are $\ell_1,\ldots,\ell_r$, the retained edge from path $\alpha$ to path $\beta$ contributes
$1/(1-q^{\ell_\alpha}v_\alpha/v_\beta)$. The original permutation sign is $(-1)^{m-r}$ times the sign of the permutation of paths. Summing the latter gives the weighted Cauchy determinant. For fixed ordered path lengths there are $m!$ assignments of labels to the oriented slots. This cancels the original $1/m!$; forgetting the order of the paths contributes exactly $1/r!$.

Finally, (11) and the Cauchy product identity give

$$
q^{-\binom m2}
\det\left[\frac1{1-q^{\ell_\alpha}v_\alpha/v_\beta}\right]
=\left[\prod_\alpha\frac{q^{-\binom{\ell_\alpha}2}}{1-q^{\ell_\alpha}}\right]
\prod_{\alpha<\beta}\prod_{i,j}Q_q(q^{i-j}v_\alpha/v_\beta).
\tag{16}
$$

Multiplication by $(1-q)^m(-1)^{m-r}$ gives (9)–(10), with no remaining global power of $q$. Normal Laurent approximation on a slightly larger source annulus extends the polynomial proof to holomorphic insertions, including jointly holomorphic parameter-dependent insertions. Equivalently, the balanced cycle exponent in (13) is between zero and $(h-1)\sum_i n_i^+$, so the Laurent coefficient decay controls precisely the required string displacement. The usual positive residue sign is fixed by the identity that an outer circle minus an inner circle around $z=qv$ integrates $h(z)/(1-qv/z)$ to $h(qv)$.

## First wall and row kernel

Keep $|u|<1$ initially separated from one and cross the $t$ wall in a sufficiently small neighborhood. Factor $Q_{t,u}$ as $Q_t$ times

$$
\frac{(1-tu x)(1-tu/x)}{(1-ux)(1-u/x)}.
\tag{17}
$$

This second factor and the source are holomorphic on the small annulus needed for the first wall. Applying (9) produces horizontal $t$ strings. Their activity is

$$
A_{(a)}(t,u)
=(-1)^{a-1}t^{-\binom a2}
\frac{\prod_{j=1}^a(1-u t^j)}
{(1-t^a)\prod_{j=0}^{a-1}(1-u t^{-j})},
\tag{18}
$$

which is exactly the one-row specialization of (3). Formula (18) follows by multiplying $c^a d_a(t)$ by the internal factors (17) and canceling the geometric products.

For row lengths $a,b$ and row-center ratio $w$, define

$$
K_{ab}(w)=\prod_{i=0}^{a-1}\prod_{j=0}^{b-1}Q_{t,u}(t^{i-j}w).
\tag{19}
$$

Cancellation in the $i$ index gives the useful explicit formula

$$
K_{ab}(w)
=\prod_{j=0}^{b-1}
\frac{(1-wt^{-j})(1-u w t^{a-j})}
{(1-wt^{a-j})(1-u w t^{-j})}
\frac{(1-t^{j-a+1}/w)(1-u t^{j+1}/w)}
{(1-t^{j+1}/w)(1-u t^{j-a+1}/w)}.
\tag{20}
$$

Consequently the first-wall formula is

$$
\mathcal Z_N^{\mathrm{ac}}[F]
=\sum_{k=1}^N\frac1{k!}
\oint_{\mathbb T^k}
\sum_{\substack{a_1+\cdots+a_k=N\\a_i\ge1}}
\left(\prod_i A_{(a_i)}\right)
\prod_{i<j}K_{a_i a_j}(v_i/v_j)
F\!\left(\bigcup_i\{v_i t^p\}_{p=0}^{a_i-1}\right)d\mu(v).
\tag{21}
$$

There is no hidden mixed wall between this initial application and $u=1$. To see this, first take $a\ge b$ in (20). Every $u$-dependent denominator has exponent $t^{-m}$ with $m\ge0$: the two exponents are $-j$ and $j-a+1\le b-a$. If $a<b$, interchange the rows and replace $w$ by $w^{-1}$. The pure $t$ part is the cross-string expression (11), with $q=t$. Thus the canceled row kernel has no pole on common row circles for $|t|>1$, $|u|<1$. The activity (18) has the same property. Subject to the source annulus, (21) therefore continues as an actual common-row-circle integral all the way to the inside of the $u$ wall.

## Row-length symmetrization

Keep $|t|>1$ fixed. In a small annulus about $|u|=1$ and about equal row-center radii, all factors in (20) with a nonzero $t$ exponent remain away from zero. Its singular factor is precisely

$$
K_{ab}(w)=L_{ab}(w;t,u)
\begin{cases}
\dfrac{1-w}{1-u w},&a>b,\\[6pt]
Q_u(w),&a=b,\\[4pt]
\dfrac{1-w^{-1}}{1-u/w},&a<b,
\end{cases}
\tag{22}
$$

where $L_{ab}$ is holomorphic on this annulus. At generic parameters it is nonzero at $w=1$ and at the relevant wall poles. For example, the factor $(1-w)/(1-uw)$ in (20) is supplied by $j=0$; if $b>a$, the $j=a$ factor cancels it, while the other orientation supplies $(1-w^{-1})/(1-u/w)$. This proves (22) without an assumption about colored particles.

Set

$$
B_a(t,u)=(1-u)A_{(a)}(t,u),
\tag{23}
$$

which is holomorphic across $u=1$. For fixed $N,k$, define

$$
\begin{aligned}
H_{N,k}(v;t,u)
={}&\sum_{\substack{a_1+\cdots+a_k=N\\a_i\ge1}}
\left(\prod_i B_{a_i}\right)
\prod_{i<j}\frac{K_{a_i a_j}(v_i/v_j)}{Q_u(v_i/v_j)}\\
&\qquad\times
F\!\left(\bigcup_i\{v_i t^p\}_{p=0}^{a_i-1}\right).
\end{aligned}
\tag{24}
$$

This finite sum is symmetric in its $k$ center variables. By (22), each summand has at most a simple pole on any diagonal $v_i=v_j$; it has no other pole in the small center annulus. Equal row lengths introduce no diagonal pole, and unequal lengths introduce at most one because $Q_u$ has a double zero there while $K_{ab}$ has a simple zero.

A symmetric meromorphic function cannot have a simple pole on $v_i=v_j$. Indeed, in the local normal coordinate $v_i-v_j$, the transposition $i\leftrightarrow j$ changes the sign of its possible simple-pole coefficient and fixes its tangential value. The coefficient is therefore zero. Apply this at the generic point of every diagonal. All divisorial poles are removable; the remaining intersections have complex codimension at least two, so the holomorphic extension theorem removes them as well. Thus $H_{N,k}$ is holomorphic on the full small product annulus, jointly with $u$ across the wall. This is why the row-length sum must precede the second application of the wall lemma.

Equation (21) becomes

$$
\mathcal Z_N^{\mathrm{ac}}[F]
=\sum_{k=1}^N(1-u)^{-k}I_k(u;H_{N,k}).
\tag{25}
$$

The second wall is now an ordinary one-color problem with a symmetric holomorphic insertion.

## Second wall and Young support

Apply (9) to each term of (25). A contracted $u$ string has row centers

$$
v,uv,\ldots,u^{h-1}v.
\tag{26}
$$

Expand the finite row-length sum in $H_{N,k}$ after making these substitutions. At generic parameters, individual color summands are regular at the distinct internal centers in (26). For two adjacent rows of lengths $a,b$, the lower row has center $v$ and the next row has center $uv$, hence $w=1/u$. Formula (22) shows that $K_{ab}$ has the required pole if and only if $a\ge b$. If $a<b$, the quotient $K_{ab}/Q_u$ has a zero there. Such a summand vanishes. Nonadjacent internal pairs introduce no additional pole at generic parameters.

The surviving row lengths are therefore

$$
a_0\ge a_1\ge\cdots\ge a_{h-1}>0,
\tag{27}
$$

which are exactly the rows of a positive Young diagram. Branches and closed cycles are absent already in the one-color edge proof. The second wall therefore produces neither reverse clusters nor non-Young clusters.

For completeness, the internal weight can be identified without interchanging singular box-residue orders. For a Laurent polynomial $P=\sum_\gamma n_\gamma\gamma$ with zero constant coefficient, write

$$
\Lambda[P]=\prod_\gamma(1-\gamma)^{n_\gamma}.
$$

Let $\mathscr B_\lambda=\sum_{s\in\lambda}\chi_s$ and $\mathscr B_\lambda^*=\sum_s\chi_s^{-1}$. Summing the geometric series along rows and canceling successive column endpoints gives the elementary arm-leg identity

$$
\sum_{s\in\lambda}
\left(t^{a_\lambda(s)+1}u^{-l_\lambda(s)}
+t^{-a_\lambda(s)}u^{l_\lambda(s)+1}\right)
=\mathscr B_\lambda^*+tu\mathscr B_\lambda
-(1-t)(1-u)\mathscr B_\lambda\mathscr B_\lambda^*.
\tag{28}
$$

The numerator of (3) has character $\mathscr B_\lambda^*+tu\mathscr B_\lambda-1$. Thus

$$
A_\lambda
=\Lambda\!\left[(1-t)(1-u)\mathscr B_\lambda\mathscr B_\lambda^*-1\right].
\tag{29}
$$

Before stacking $h$ rows, the product of their activities and all their cross-row kernels has character

$$
(1-t)(1-u)\mathscr B\mathscr B^*-h,
\qquad
\mathscr B=\sum_{j=0}^{h-1}v_j\sum_{i=0}^{a_j-1}t^i.
\tag{30}
$$

For decreasing lengths, the canceled row telescope has exactly the $h-1$ simple internal poles
$1-u v_{j-1}/v_j$, and no other internal pole or zero at generic parameters. Multiply by these factors and substitute $v_j=u^jv_0$. Their characters contribute $h-1$ copies of the constant monomial, changing $-h$ in (30) to $-1$. Equations (29)–(30) prove the exact residue identity

$$
\left(\prod_{j=0}^{h-1}A_{(a_j)}\right)
\left.
\left[
\prod_{j=1}^{h-1}(1-u v_{j-1}/v_j)
\prod_{i<j}K_{a_i a_j}(v_i/v_j)
\right]\right|_{v_j=u^jv_0}
=A_\lambda.
\tag{31}
$$

The logarithmic residue has positive sign with precisely this factor. The powers $(1-u)^{-k}$ in (25) cancel the factors $(1-u)^k$ in the row activities of (24). The one-color coefficients (10) then supply exactly the internal residues in (31). All factors between different strings remain the full kernel (4), and the source is evaluated on their full box alphabet.

At fixed row count $k$, the second wall gives $1/r!$ times a sum over ordered chain lengths $h_1+\cdots+h_r=k$. The expansion of (24) assigns one positive row length to every ordered chain slot. Each surviving ordered Young list has a unique chain-height list and a unique decreasing row-length sequence in each chain. Hence it occurs once, with coefficient $1/r!$. Summing $k$ proves the algebraic expression (5)–(6).

## Grouped center regularity

The proof also gives a regular representation of the entire fixed-$r$ integrand. If $\mathcal O_{\mathbf h}(u,v)=\bigcup_\alpha\{u^jv_\alpha\}_{j=0}^{h_\alpha-1}$ and $\mathcal Q_{\mathbf h}$ denotes the cross-string product of $Q_u$, then

$$
\boxed{
\mathcal G_{N,r}(v)
=\sum_{k=r}^N(1-u)^{-k}
\sum_{\substack{h_1+\cdots+h_r=k\\h_\alpha\ge1}}
\left(\prod_\alpha d_{h_\alpha}(u)\right)
\mathcal Q_{\mathbf h}(u,v)
H_{N,k}(\mathcal O_{\mathbf h}(u,v);t,u).
}
\tag{32}
$$

This identity first holds away from center collisions and then holds meromorphically. Each term on its right is holomorphic near the common center torus: (11) controls the cross-string factor, and (24) is holomorphic on the required row-center annulus. Equation (32), rather than a termwise assertion about (5), proves the removability claimed in the theorem.

The equivalent endpoint determinant form, with every scalar power explicit, is

$$
\boxed{
\mathcal G_{N,r}(v)
=\sum_{k=r}^N
\sum_{\substack{h_1+\cdots+h_r=k\\h_\alpha\ge1}}
(-1)^{k-r}u^{-\binom k2}
\det\left[\frac1{1-u^{h_\alpha}v_\alpha/v_\beta}\right]_{\alpha,\beta=1}^r
H_{N,k}(\mathcal O_{\mathbf h}(u,v);t,u).
}
\tag{32a}
$$

This follows from (16): all powers of $(1-u)$ in (32) cancel. In every color term, the first-wall deficit is $N-k=\sum_i(a_i-1)$ and the second-wall deficit is $k-r=\sum_\alpha(h_\alpha-1)$, whose sum is $N-r$. Thus at fixed total deficit the number of nontrivial row slots and nontrivial endpoint exponents is controlled by that deficit.

For an explicit failure of termwise regularity, take

$$
\lambda=(2,1),\qquad \mu=(3,2,1).
\tag{33}
$$

At generic $t,u$, the exponent of $1-w$ in their canceled cross-kernel $K_{\lambda,\mu}(w)$ is $-1$. Indeed the factor character is

$$
(1-t)(1-u)
\left(w\mathscr B_\lambda\mathscr B_\mu^*
+w^{-1}\mathscr B_\mu\mathscr B_\lambda^*\right),
$$

and its two constant-content coefficients have total $-1$. Equivalently, counting the seven offsets in $Q$ gives
$2\#(0,0)+\#(1,1)+\#(-1,-1)-\#(1,0)-\#(-1,0)-\#(0,1)-\#(0,-1)=-1$.
Thus this individual list has a genuine diagonal pole and no ordinary separate common-circle integral. Its cancellation can mix cluster sizes. The fixed-$r$ sum in (5) is the object integrated in (6).

## Domain and deficit

Here are sufficient margins for the successive uses of holomorphy. First apply the $t$ wall with $u$ strictly interior and with the $t$ string displacement smaller than the source margin. The row telescope then permits continuation in $u$ through the whole inside region $|u|<1$, as explained after (21). Near the second wall, divide out the exact factors in (22). Every remaining denominator involving row-center ratios has a nonzero $t$ exponent and is bounded away from zero whenever the center radial spread plus $|\log|u||$ is a sufficiently small fraction of $a=\log|t|$.

In the second-wall formula a row-center string has spread at most $(N-1)b$. Under (7), this is less than $a/(64N)$. One can therefore choose an open row-center annulus of width, for example, $a/8$ for (24), containing all these strings and a fixed margin around their final common centers. Multiplying the row centers by their horizontal contents adds at most $(N-1)a$ of gauge-ratio spread. The total remains strictly below $\eta$. These inequalities establish every source and kernel annulus used in (9), (24), and (32). A smaller neighborhood of the final common torus, if needed, keeps the nonzero $u$ powers in (11) away from their poles.

For the complete physical insertion

$$
F=e^{R_N},\qquad
R_N=\sum_{m\ge1}\frac{a_m}{m}(1-t^m)(1-u^m)p_m p_{-m},
\qquad
a_m=1-\frac{1-w^m}{(1-p^m)(1-(tuw/p)^m)},
\tag{34}
$$

a strict remaining-fugacity chamber gives the required normal convergence on a fixed gauge annulus, provided its balance dependence is retained. The $SU(N)$ functional is obtained by dividing by $c e^{R_1}$, exactly as in double-scalar-grouping.md. No part of the physical regular source is removed in (6).

The number of clusters is $r$, so the deficit is

$$
D=N-r=\sum_\alpha(|\lambda_\alpha|-1).
\tag{35}
$$

All shape cancellations establishing common-center regularity occur within a fixed $r$ in (32), and therefore preserve $D$. The edge-contraction construction only joins components; every nontrivial contraction lowers their number. This is the required triangularity in deficit. Every resulting box configuration has positive Young support and real unit-modulus centers after removing the small scalar radial displacement. The geometric support estimates for Young diagrams therefore apply without the packed-center radial spread from double-scalar-grouping.md.

The global theorem uses a cone that narrows with $N$. Its bounded-deficit part has the larger domain proved next. Neither statement supplies a bound on the absolute sum of individual singular shape terms or a sharp signed singleton-core estimate.

## Fixed-deficit exterior domain

Fix an integer $H\ge1$ and retain only $D<H$. Every diagram in such a term has size at most $H$. Consequently every content difference and scalar shift in a cross-kernel has integer exponents bounded by $2H$ in absolute value. After canceling common factors, its possible center divisors have the form

$$
v_\alpha/v_\beta=t^a u^b,
\qquad |a|,|b|\le2H.
\tag{36}
$$

The bound is deliberately conservative. The same bound contains every scalar hook exponent in (3).

The divisor with $(a,b)=(0,0)$ has already been removed in the grouped fixed-$r$ expression. For a Laurent polynomial $F$, this is a rational identity of the coefficients of the possible finite principal part, first proved on the nonempty cone (7), so those coefficients vanish identically. For analytic $F$, use normal Laurent approximation on a slightly larger annulus containing all size-at-most-$H$ configurations. Cauchy estimates also give convergence of every finite derivative needed in the possible principal parts, so the same cancellation and holomorphic extension follow on a smaller annulus. Thus it is not necessary to extend the auxiliary function $H_{N,k}$ or repeat the original $N$-dependent row construction at the larger radii below. The remaining center divisors have $(a,b)\ne(0,0)$.

Write

$$
\delta_t=\log|t|,\qquad \delta_u=\log|u|.
$$

Choose a fixed open radial domain satisfying

$$
\boxed{
\delta_t>8H\delta_u>0,
\qquad
2H\delta_t<\frac{\eta}{4}.
}
\tag{37}
$$

These inequalities do not depend on $N$. If $a=0$, $b\ne0$, the modulus gap in (36) is at least $\delta_u$. If $a\ne0$, it is at least

$$
|a\delta_t+b\delta_u|
\ge\delta_t-2H\delta_u
>\frac34\delta_t>\delta_u.
\tag{38}
$$

Thus all remaining center divisors stay off a common product annulus such as

$$
|\log|v_\alpha||<\frac{\delta_u}{16}.
\tag{39}
$$

Its pairwise radial spread is less than $\delta_u/8$, leaving a strict gap in (38). Every box in a bounded-deficit diagram has horizontal and vertical displacement at most $H-1$, so all box ratios on this center annulus lie inside the source annulus under (37), with ample margin. On compact subsets of (37), normal convergence and local dominated convergence make the grouped integrand and its common-center integral holomorphic. Therefore each fixed-deficit term, and the finite sum $D<H$, admits a rank-independent exterior continuation domain.

Scalar hook factors introduce no hidden pole in this domain. For a hook monomial $t^{a+1}u^{-l}$ its radial logarithm is at least $\delta_t-H\delta_u>0$. For $t^{-a}u^{l+1}$ it is positive when $a=0$ and negative, with nonzero margin, when $a\ge1$. The same separation controls other bounded mixed monomials. The factors $1-t^m$ and $1-u^m$ also do not vanish at these strictly exterior radii. At scalar collisions outside this cone, including $t=u$ or roots of unity, the prescribed meromorphic grouping must still be performed before taking limits; no uniform termwise hook bound is claimed.

For a physical source, choose the fixed radii in (37) inside its transverse and balance holomorphy chamber. This gives a fixed exterior coefficient contour for the bounded-deficit sum, subject to holomorphy of the other factors in the coefficient integral. It does not itself estimate that sum's signed pressure.
