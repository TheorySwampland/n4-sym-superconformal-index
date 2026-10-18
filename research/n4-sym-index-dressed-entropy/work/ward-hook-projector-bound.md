# All-character bound for a hook spectral projector

Every hook-shaped Macdonald spectral projector satisfies an all-character estimate with a universal exponential tail base and a fixed polynomial in the total degree. The proof uses the exact hook formulas of [ward-hook-projector.md](ward-hook-projector.md), but applies the inverse hook functional only after a Bernstein decomposition of the character. A supersymmetric evaluation identity then restricts every intermediate spectral hook to within the character-tail degree of the target. This removes the exponentially long inverse-Pieri sum. The derivation is new exploration and awaits independent review.

## Statement

Fix auxiliary radii $1/2\leq Q,U<1$ whose logarithmic ratio is a positive quadratic irrational. For $\lambda,\mu\vdash d$, put

$$
Y_{\mu,\lambda}(q,u)
=\operatorname{Tr}_{\Lambda_d}(\mathsf K_\mu\Pi_\lambda),
\qquad
b=d-\mu_1.
$$

There is a constant $C(Q,U)$, independent of $d,\lambda,\mu$, such that, on $|q|=Q$, $|u|=U$,

$$
\boxed{
|Y_{\mu,(R,1^s)}(q,u)|
\leq C(Q,U)(d+1)^{16}\,8^b f^\mu,
\qquad R+s=d.
}
\tag{1}
$$

A more explicit intermediate bound is

$$
C(Q,U)(d+1)^6(b+1)^3\binom{b+5}{5}\,8^b f^\tau,
\qquad \mu=(d-b,\tau),
\tag{2}
$$

with an absolute enlargement of the prefactor. The simpler polynomial in (1) is deliberately loose. The base $8$ is independent of the closing parameter radii.

This is a pointwise estimate on the auxiliary torus. Individual spectral projectors are meromorphic inside it. Parameter coefficient extraction remains restricted to a recombined holomorphic trace.

## Hook interface

Use $t=u^{-1}$, $a=qu$, and the plethystic alphabets

$$
A=\frac{1-t}{1-q},\qquad B=A^{-1}.
$$

Define

$$
c_m=\frac{(q;q)_m}{(t;q)_m},\qquad
v_m=h_m[B]=\frac{(q;t)_m}{(t;t)_m},
\qquad
a_m=(-1)^mv_m,
$$

$$
W_k^{(D)}=1-q^{D-k}t^k=1-q^Da^{-k}.
$$

The notation $a_m$ denotes the signed column coefficient; $a=qu$ is the scalar parameter. For a degree-$D$ spectral hook with leg $k$, write

$$
F_k^{(D)}(v)
=a_kv^k\left(1-c_k^{(D)}v\right),
\qquad
c_k^{(D)}=\frac{W_k^{(D)}}{W_{k+1}^{(D)}}.
\tag{3}
$$

These are the exact images of $P_{(D-k,1^k)}$ under
$p_m\mapsto1-p_m[B]v^m$. Its ordinary Macdonald norm is

$$
n_k^{(D)}
=c_{D-k-1}v_k\,c_k^{(D)}.
\tag{4}
$$

The inverse coefficient functional is

$$
\mathcal L_s^{(d)}H
=\frac1{a_sW_s^{(d)}}
\sum_{j=0}^sW_j^{(d)}[v^j]H(v).
\tag{5}
$$

The exact contracted projector identity is

$$
Y_{\mu,(d-s,1^s)}
=n_s^{(d)}
(\mathcal L_s^{(d)}\otimes\mathcal L_s^{(d)})
s_\mu[\mathcal B(v,w)],
\qquad
\mathcal B(v,w)=A-v-w+Bvw.
\tag{6}
$$

Equations (3)–(6), including all normalizations, are proved by the elementary hook Pieri telescope in the linked identity note.

## Cancellation of the distant prefix

A homogeneous symmetric function of degree $n$ evaluated at
$1-Bv$ satisfies

$$
H(1)=q^nH(a^{-1}).
\tag{7}
$$

Indeed, mode by mode,

$$
1-p_m[B]
=q^m\left(1-p_m[B]a^{-m}\right).
$$

The same relation holds in each variable of a homogeneous degree-$n$ symmetric function evaluated at $\mathcal B(v,w)$, because

$$
p_m[\mathcal B(v,w)]
=(p_m[A]-w^m)(1-p_m[B]v^m).
\tag{8}
$$

Let $N=d-n\geq1$. If a polynomial $H(v)$ has degree at most $n$ and satisfies (7), then

$$
\boxed{
\mathcal L_s^{(d)}
\left(F_\ell^{(N)}H\right)=0
\quad\text{unless}\quad
s-n\leq\ell\leq s.
}
\tag{9}
$$

For $\ell>s$ there is no coefficient in the allowed range. For $\ell<s-n$, all coefficients of the product are included. The interior coefficient difference is

$$
W_{\ell+i}^{(d)}
-c_\ell^{(N)}W_{\ell+i+1}^{(d)}
=(1-c_\ell^{(N)})(1-q^na^{-i}).
\tag{10}
$$

Consequently the full sum in (5) is proportional to
$H(1)-q^nH(a^{-1})$, and vanishes. This proves (9).

The condition in (9) is exactly containment of the intermediate hook
$(N-\ell,1^\ell)$ in the target $(d-s,1^s)$. Here it follows from the complete coefficient sum, before any absolute value.

## Local inverse estimate

For the allowed interval, put $r=s-\ell$, so $0\leq r\leq n$. Writing $H(v)=\sum_iH_iv^i$, equation (5) becomes

$$
\begin{aligned}
\mathcal L_s^{(d)}(F_\ell^{(N)}H)
=\frac{a_\ell}{a_s}\biggl[
H_r
+\sum_{i=0}^{r-1}
\frac{W_{\ell+i}^{(d)}
-c_\ell^{(N)}W_{\ell+i+1}^{(d)}}
{W_s^{(d)}}H_i
\biggr].
\end{aligned}
\tag{11}
$$

The fixed quadratic-irrational radial ratio gives the separation estimate

$$
|1-q^eu^{-f}|
\geq\frac{c_*}{d+1}\max(1,Q^eU^{-f})
\tag{12}
$$

for the nonzero exponent pairs occurring here, whose sizes are at most $d+1$. This is the radial Diophantine estimate used in [ward-fixed-mark.md](ward-fixed-mark.md). It is uniform in both phases.

If $j\leq s$, then
$|q^{d-j}t^j|=|q^{d-s}t^s||a|^{s-j}$ is no larger than the latter endpoint modulus. Equation (12) therefore gives

$$
\left|\frac{W_j^{(d)}}{W_s^{(d)}}\right|
\leq C_*(d+1),
\qquad
|c_\ell^{(N)}|+|c_\ell^{(N)}|^{-1}
\leq C_*(d+1).
\tag{13}
$$

For the inverse ratio, the possible extra factor $|a|^{-1}$ is at most four.

The row normalizations $c_m$ and the exchanged row normalizations

$$
\widetilde c_m=\frac{(u;u)_m}{(q^{-1};u)_m}
$$

are bounded above and away from zero on the fixed torus, uniformly in $m$. This follows from the convergent products in [ward-boundary-projector.md](ward-boundary-projector.md). Since $v_m=a^m/\widetilde c_m$, equations (4), (11), and (13) imply

$$
\left|\frac{a_\ell}{a_s}\right|\leq C_*|a|^{-r},
\qquad
\left|\frac{n_s^{(d)}}{n_\ell^{(N)}}\right|
\leq C_*|a|^r(d+1)^2.
\tag{14}
$$

Thus the coefficient-norm operator in (11) is at most
$C_*|a|^{-r}(d+1)^2$. Applying it in both variables and including the spectral norm ratio gives

$$
\boxed{
\left|\frac{n_s^{(d)}}{n_\ell^{(N)}}
(\mathcal L_s^{(d)}\otimes\mathcal L_s^{(d)})
\bigl(F_\ell^{(N)}(v)F_\ell^{(N)}(w)H(v,w)\bigr)\right|
\leq C_*(d+1)^6\,4^n\|H\|_1.
}
\tag{15}
$$

Here $\|\cdot\|_1$ is the sum of the absolute coefficients in $v,w$. The estimate uses $|a|^{-r}\leq4^n$. The constants in (13)–(15) occur a fixed number of times, independent of $n$; none is raised to the tail degree.

## Tail kernel estimate

For $\theta=\tau/(1^j)$ of size $n=b-j$, put

$$
H_\theta(v,w)=s_\theta[\mathcal B(v,w)].
$$

It has degree at most $n$ in each variable and obeys (7) in each variable separately. The superalphabet estimate of [ward-superalphabet-character.md](ward-superalphabet-character.md), at rank $1|1$, gives

$$
\boxed{
\|H_\theta\|_1
\leq C_*(n+1)^2\,2^n f^\theta\binom{n+5}{5}.
}
\tag{16}
$$

For completeness, center the variables by writing

$$
\widehat{\mathcal B}(V,W)
=A-a^{-1/2}(V+W)+(B/a)VW.
$$

The linked estimate bounds every coefficient of $s_\nu[\widehat{\mathcal B}]$ by
$C_*2^{n-\nu_1}f^\nu\binom{n+5}{5}$. There are at most $(n+1)^2$ coefficients. The Littlewood–Richardson expansion of $s_\theta$ and
$\sum_\nu c^\tau_{(1^j),\nu}f^\nu=f^\theta$ give the same bound with $2^n f^\theta$. Finally,

$$
H_\theta(v,w)=s_\theta[\widehat{\mathcal B}(\sqrt a\,v,\sqrt a\,w)],
$$

so returning to the uncentered variables only decreases its coefficient norm. This proves (16).

## Bernstein assembly

The complete scalar kernel of degree $N$ has the spectral expansion

$$
h_N[\mathcal B(v,w)]
=\sum_{\ell=0}^{N-1}
\frac{F_\ell^{(N)}(v)F_\ell^{(N)}(w)}{n_\ell^{(N)}}.
\tag{17}
$$

This is the homogeneous Macdonald Cauchy identity after the two super specializations. Only hooks survive. One can see that vanishing without using an external super-inner-product theorem: before the first specialization, the Cauchy kernel is $H_A(x;X)E(-y;X)$, whose coefficient products $g_{N-k}e_k$ have only the two hook Pieri endpoints. Orthogonality then forces the image of every nonhook Macdonald polynomial to vanish.

Now use

$$
s_{(d-b,\tau)}
=\sum_{j\geq0}(-1)^j
h_{d-b+j}s_{\tau/(1^j)}.
\tag{18}
$$

For a nonzero term, $n=b-j$ and $N=d-n\geq1$. Substitute (17) into (18), then apply (6). The cancellation lemma (9) restricts its intermediate legs to

$$
\max(0,s-n)\leq\ell\leq\min(s,N-1),
$$

at most $n+1$ hooks. The cancellation applies in each variable even when the tail kernel is not separable, because (8) is a polynomial identity and hence holds coefficient by coefficient in the other variable.

Combining (15) and (16) gives, for this Bernstein term,

$$
C_*(d+1)^6(n+1)^3\binom{n+5}{5}\,8^n f^{\tau/(1^j)}.
$$

Standard-tableau deletion gives $f^{\tau/(1^j)}\leq f^\tau$. Summing the geometric weights $8^{b-j}$, and increasing the polynomial to its value at $b$, proves (2).

Finally $f^\tau\leq f^{(d-b,\tau)}$: fill the first row with the smallest $d-b$ labels and place any standard tableau of $\tau$ below it. This is an injection for every admissible character shape. Bounding the polynomial in (2) by a fixed multiple of $(d+1)^{16}$ proves (1), including all tail sizes. At $b=0$ the contraction is exactly one.

## Use in the Ward trace

There are $d$ spectral hooks in degree $d$. The eigenvalues $R_\lambda$ have a uniform bound at every fixed strict parameter tuple. Thus (1) also bounds the absolute sum of the hook spectral contributions by

$$
C_*(d+1)^{17}8^b f^\mu.
$$

A fixed polynomial can be absorbed into a constant times $p(d)$. This controls the complete Durfee-one spectral sector on the auxiliary torus with a universal exponential character-tail base. It does not yet control spectral shapes of higher Durfee side, nor establish holomorphy of the partial hook sum. The argument introduces no super-Macdonald contour continuation: its ingredients are ordinary Pieri, Cauchy, the exact hook inverse, and the explicit cancellation (7).
