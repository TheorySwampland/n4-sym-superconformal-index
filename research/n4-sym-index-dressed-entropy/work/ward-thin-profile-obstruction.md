# Thin-tail profile obstruction and grouped hook trace

The quadratic source estimate in [ward-source-growth.md](ward-source-growth.md) cannot be made linear in the physical tail penalty merely by summing cycle profiles more carefully. For a row or column tail the corresponding positive sum is asymptotically supported on two profiles: all one-cycles and a single long cycle. Every hook tail retains the long-cycle contribution. This is an obstruction to this particular majorant, not a lower bound for the actual character trace. An exact grouped hook-tail identity at the end retains the cancellation which that majorant discards. These are new derivations awaiting independent review.

## Weighted profile

For a tail $\tau\vdash b$, let $r(\gamma)=\sum_m m\gamma_m$, $k(\gamma)=\sum_m\gamma_m$, and $S_2(\gamma)=\sum_m m^2\gamma_m$. The stable character coefficient from [ward-variable-tail.md](ward-variable-tail.md) is

$$
c_{\tau,\gamma}
=\frac{(-1)^{b-r(\gamma)}}{\gamma!}
\chi^{\tau/(1^{b-r(\gamma)})}(\nu_\gamma).
\tag{1}
$$

If a source cost $e^{CS_2(\gamma)}$ is combined with the oscillator scale $\gamma!y^{k(\gamma)}\prod_m m^{-\gamma_m}$ and absolute values are then taken, the resulting positive sum is

$$
W_\tau(C,y)
=\sum_{\substack{\gamma\\r(\gamma)\leq b}}
\left|\chi^{\tau/(1^{b-r(\gamma)})}(\nu_\gamma)\right|
\frac{e^{CS_2(\gamma)}y^{k(\gamma)}}{\prod_m m^{\gamma_m}},
\qquad C\geq0,\quad y\geq1.
\tag{2}
$$

No estimate below asserts that the actual marked trace has this size. Equation (2) isolates the expense introduced by the stated absolute source bound. A fixed per-mode prefactor can be incorporated into $y$.

Define

$$
V_r(C,y)=\sum_{\nu\vdash r}
\frac{e^{C\sum_i\nu_i^2}y^{\ell(\nu)}}{\prod_i\nu_i},
\qquad V_0=1,\qquad
T_b(C,y)=\sum_{r=0}^bV_r(C,y).
\tag{3}
$$

For the column and row, respectively,

$$
\boxed{
W_{(1^b)}=T_b,\qquad
W_{(b)}=V_b+V_{b-1}.
}
\tag{4}
$$

Indeed, every admissible skew column has a one-dimensional sign character. A row permits only the empty or one-cell inner column, and both remaining skew characters are trivial.

## Endpoint theorem

For $b\geq1$, put

$$
U_b=(e^Cy)^b,\qquad
L_b=\frac{e^{Cb^2}y}{b},\qquad
M_b=\max(U_b,L_b),\qquad
P_b=\sum_{r=0}^bp(r).
$$

Both sums in (4) satisfy

$$
\boxed{
M_b\leq W\leq P_bM_b,\qquad
P_b\leq\exp\!\left(\pi\sqrt{\frac{2b}{3}}\right).
}
\tag{5}
$$

For the proof, write a nonempty profile as $k$ positive parts of total size $r$, and set $m=r-k+1$. Replacing two parts $a,b>1$ by $a+b-1,1$ increases their sum of squares and decreases their product. Consequently

$$
\sum_i\nu_i^2\leq m^2+k-1,\qquad
\prod_i\nu_i\geq m.
$$

Its weight in (3) is at most

$$
\frac{e^{C(m^2+r-m)}y^{r-m+1}}m.
\tag{6}
$$

The logarithm of (6) has second derivative $2C+m^{-2}>0$ as a function of $m\in[1,r]$. Its maximum is therefore the larger of $(e^Cy)^r$ and $e^{Cr^2}y/r$. The first endpoint increases with $r$. The logarithm of the second is again convex in $r\in[1,b]$, so its maximum occurs at $r=1$ or $r=b$. This bounds every profile, including the empty profile, by $M_b$. The two extremal profiles occur at size $b$, proving the lower bound. Finally, for every $\eta>0$,

$$
P_b\leq e^{\eta b}\mathcal Z(e^{-\eta})
\leq\exp\!\left(\eta b+\frac{\pi^2}{6\eta}\right),
$$

where $\log\mathcal Z(e^{-\eta})=\sum_{j\geq1}[j(e^{j\eta}-1)]^{-1}\leq\pi^2/(6\eta)$. Optimizing $\eta$ proves the estimate for $P_b$.

There is a sharper, uniform endpoint approximation. For $b\geq2$, either sum $W$ in (4) obeys

$$
0\leq W-U_b-L_b
\leq2P_b e^{-C(b-2)}M_b.
\tag{7}
$$

For a full-size interior profile, $2\leq m\leq b-1$. Convexity of $-\log m$ sharpens (6) to

$$
U_b^{(b-m)/(b-1)}
L_b^{(m-1)/(b-1)}
e^{-C(m-1)(b-m)}
\leq M_be^{-C(b-2)}.
$$

Any smaller profile containing a part at least two can be completed with one-cycles to such an interior profile; its weight increases because $e^Cy\geq1$. A smaller all-one profile has weight at most $U_{b-1}$, and

$$
\frac{U_{b-1}}{M_b}
\leq b^{1/(b-1)}e^{-C(b+1)}
\leq2e^{-C(b+1)}.
$$

This last bound follows by maximizing in $e^Cy$ at the crossing of $U_b$ and $L_b$. Counting all remaining profiles proves (7). In particular, for fixed $C>0$,

$$
W=(U_b+L_b)
\left[1+O_C\!\left(e^{-Cb+\pi\sqrt{2b/3}}\right)\right],
\tag{8}
$$

uniformly in $y\geq1$. The exact crossing for $b\geq2$ is

$$
\log y=Cb-\frac{\log b}{b-1}.
\tag{9}
$$

## Hook persistence

Let $\tau=(a,1^\ell)$, where $a\geq1$ and $b=a+\ell$. For $1\leq j\leq\ell+1$,

$$
\chi^{\tau/(1^j)}(\nu_\gamma)
=[t^{\ell-j+1}]
\prod_m(1-(-t)^m)^{\gamma_m}.
\tag{10}
$$

The skew diagram is the disjoint union of a row of length $a-1$ and a column of length $\ell-j+1$, so its Frobenius characteristic is $h_{a-1}e_{\ell-j+1}$. Selecting the cycles assigned to the column proves (10). At $j=0$ the ordinary hook character is

$$
\chi^\tau(\nu_\gamma)
=[t^\ell]\frac{\prod_m(1-(-t)^m)^{\gamma_m}}{1+t}.
$$

Thus, when $a\geq2$ and $1\leq j\leq\ell$, the intermediate skew term vanishes on a single cycle of size $b-j$. Nevertheless the undeleted term satisfies $\chi^\tau((b))=(-1)^\ell$. Hence

$$
\boxed{
\max\!\left\{f^\tau U_b,L_b\right\}
\leq W_\tau(C,y)\leq f^\tau T_b(C,y),
\qquad
f^\tau=\binom{b-1}{\ell}\leq2^{b-1}.
}
\tag{11}
$$

The upper bound uses $|\chi^{\tau/(1^j)}|\leq f^{\tau/(1^j)}\leq f^\tau$, as proved in the linked variable-tail note.

At $y=\sqrt d$ and fixed $C>0$, any sequence $\log d=o(b)$ has

$$
\log W_\tau(C,\sqrt d)=Cb^2+o(b^2)
\tag{12}
$$

uniformly among hook tails. For $b\leq d/2$ their near-row dimensions satisfy

$$
f^{(d-b,\tau)}
\leq\binom db f^\tau
\leq\exp\!\left[b\log\frac{ed}{b}+b\log2\right].
$$

Every hook also has $\kappa_*(\tau)=b$. Therefore, for every fixed $B\geq1$,

$$
\log\frac{W_\tau(C,\sqrt d)}
{B^{\kappa_*(\tau)}f^{(d-b,\tau)}}
\geq Cb^2-o(b^2)
\qquad(\log d=o(b)).
\tag{13}
$$

No degree-independent prefactor repairs (13). Thus the quadratic source majorant cannot establish the physical character bound by a termwise dimension comparison in any positive-power thin-hook window. This is a statement about that majorant only. A reduction of the source estimate itself, retained signed cancellation, or a sufficiently strong negative error exponent can change the conclusion.

For comparison, the source cost alone is $e^{o(\sqrt d)}$ throughout $b=o(d^{1/4})$. This fourth-root scale concerns only the source expense. It does not improve the complete $b<d^{1/6}$ theorem, whose other cutoff and branch costs remain present.

## Grouped hook trace

There is an exact alternative which combines the cycles before estimating. Fix $d\geq1$, and define the finite-degree traces

$$
Z_d(x,y)=\operatorname{Tr}_{\Lambda_d}
\left(\Psi_{A(x,y)}\mathsf R_\xi\right),
\qquad
A_m(x,y)=1+x^m-(-y)^m,
\qquad
T_d=\operatorname{Tr}_{\Lambda_d}\mathsf R_\xi.
$$

Then

$$
\boxed{
X_{(d-a-r,a,1^r)}
=[x^ay^r]\,
\frac{x}{x+y}
\left\{\frac{1-x}{1+y}Z_d(x,y)-T_d\right\},
}
\tag{14}
$$

whenever $a\geq1$, $r\geq0$, and $d-a-r\geq a$. Thus the target is a partition; the usual sufficient stable range is $d\geq2(a+r)$.

Here $(1+y)^{-1}$ is its formal series at the origin. The expression in braces vanishes after $x=-y$: the scalar prefactor becomes one, and every activity $A_m$ becomes one. It is therefore divisible by $x+y$ in the formal power-series ring. Equation (14) uses that quotient, with no expansion choice for $(x+y)^{-1}$.

To prove the formula, the hook generating identity is

$$
\sum_{a\geq1,r\geq0}s_{(a,1^r)}x^ay^r
=\frac{x}{x+y}\{H(x)E(y)-1\}.
$$

The stable Bernstein sum applies $\sum_{j\geq0}(-1)^je_j^\perp$ to the tail characteristic and induces each homogeneous remainder with a trivial representation. This adjoint sum makes the plethystic substitution $p_m\mapsto p_m-1$ and multiplies $H(x)E(y)$ by $(1-x)/(1+y)$. Inducing the remainder changes $H(x)E(y)$ into

$$
\prod_m\bigl(1+x^m-(-y)^m\bigr)^{N_m},
$$

since each permutation cycle is assigned to the unmarked, row, or column part. Taking the trace proves (14). For the indicated coefficient all tail degrees are at most $a+r\leq d$, so no induction with negative residual degree is used.

For column tails the exterior-power character gives the simpler exact identity

$$
\boxed{
\sum_{b=0}^{d-1}t^bX_{(d-b,1^b)}
=\frac1{1+t}
\operatorname{Tr}_{\Lambda_d}
\left(\Psi_{\,1-(-t)^m}\mathsf R_\xi\right).
}
\tag{15}
$$

Indeed, the numerator is the determinant $\det(1+t\sigma)$ in the permutation representation, while division by $1+t$ removes its trivial line. These grouped traces keep the cycle cancellation lost in (2). No uniform analytic estimate for them is established here.
