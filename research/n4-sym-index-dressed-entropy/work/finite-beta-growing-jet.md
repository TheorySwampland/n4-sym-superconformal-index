# Growing root derivative order for the full index

Date: 2026-10-20. Every sublinear-order root Taylor truncation of the complete physical index has nonpositive quadratic upper rate on the balanced fifth-root approach, in every rank residue class. This statement retains all regular modes, including the resonant modes at positive regulator. It strengthens the fixed-order scalar result in [finite-beta-conditional-jet.md](finite-beta-conditional-jet.md): the number of retained regulator derivatives may tend to infinity, provided it is $o(N)$.

The proof combines an exact polynomial dependence of each root derivative on the rank with a bound on a common original contour. A direct Cauchy sum also gives an exponentially small absolute remainder at a sufficient cutoff of order $N^2/\log N$. The estimates do not control the remainder usefully at a cutoff of order $N$, and do not assert that the full index has zero pressure. If the proposed positive quadratic pressure occurs, its contribution lies beyond every sublinear regulator truncation. The new derivation has not received an independent review.

## Physical normalization

Use the full benchmark source of [finite-beta-stable-remainder.md](finite-beta-stable-remainder.md):

$$
\beta=\frac\pi{\sqrt{15}},\qquad
\zeta=e^{2\pi i/5},\qquad
p=e^{-\beta-i\pi/5},\qquad
t_\delta=\zeta e^{-\delta},\qquad
v_\delta=p\zeta^2e^{\delta/2},
\tag{1}
$$
$$
g_m(\delta)=(1-t_\delta^m)h_m(\delta),\qquad
h_m(\delta)=1-\frac{(1-v_\delta^m)^2}{(1-p^m)^2}.
\tag{2}
$$

The scalar-normalized unitary index is

$$
\mathcal E_N(\delta):=(t_\delta;t_\delta)_N I_N^U(\delta),
\qquad
\mathcal E_0=1.
\tag{3}
$$

For $\operatorname{Re}\delta>0$ in the initial physical domain, the exact oriented identity gives

$$
\mathcal E_N(\delta)=
\oint\mathcal A_{t_\delta}(u)
e^{R_N(\delta,u)}\prod_i\frac{du_i}{2\pi i u_i},
\tag{4}
$$
$$
\mathcal A_t(u)=\prod_{i<k}\frac{1-u_i/u_k}{1-tu_i/u_k},
\qquad
R_N(\delta,u)=\sum_{m\ge1}\frac{g_m(\delta)}mP_m(u)P_{-m}(u).
\tag{5}
$$

The contours and holomorphic extension used below are specified explicitly. No mode is removed from (5).

Write $N=5K+r$, $0\le r\le4$, and define the root derivative

$$
\mathcal J_j^{(r)}(K):=\mathcal E_{5K+r}^{(j)}(0),\qquad j\ge1.
\tag{6}
$$

The balanced regulator is $\delta_N=\beta/N^2$.

## Exact rank polynomial with the complete source

For every fixed $j,r$, $\mathcal J_j^{(r)}(K)$ is a polynomial in $K$ of degree at most $j$, with value $\mathcal J_j^{(r)}(0)=\mathcal E_r^{(j)}(0)$ at $K=0$. In particular, the rank interpolation formula is

$$
\boxed{
\mathcal J_j^{(r)}(K)=\sum_{\ell=0}^j\binom K\ell
\sum_{s=0}^\ell(-1)^{\ell-s}\binom\ell s\mathcal J_j^{(r)}(s).}
\tag{7}
$$

The full source requires a convergence argument beyond the one-mode proof. First truncate (5) to $m\le M$, and write the resulting normalized function as $\mathcal E_N^{(M)}$.

For a resonant mode $5\mid m$, put $P=p^m$ and $s=\delta m/2$. A direct cancellation gives

$$
\frac{g_m(\delta)}{(1-t_\delta^m)^2}
=\frac{h_m(\delta)}{1-t_\delta^m}
=\frac{e^{2s}}{(1-P)^2}
\left(\frac{2P}{e^s+1}-P^2\right).
\tag{8}
$$

This is holomorphic near $\delta=0$ and equals $P/(1-P)$ there. Thus $g_m$ has a double zero at the root and is exactly $(1-t_\delta^m)^2$ times a regular function. For nonresonant modes, $1-t_0^m\ne0$ and $g_m(0)\ne0$. The latter follows from

$$
h_m(0)=\frac{(p^m\zeta^{2m}-p^m)
(2-p^m\zeta^{2m}-p^m)}{(1-p^m)^2}:
$$

the first factor is nonzero and the second cannot vanish since $|p|<1$.

For each finite $M$, Gaussian linearization uses

$$
a_m(\delta)=\sqrt{g_m(\delta)/m}\,\xi_m,
\qquad
b_m(\delta)=\sqrt{g_m(\delta)/m}\,\overline{\xi_m},
\qquad m\le M.
\tag{9}
$$

Local square-root branches can be chosen analytically: at a resonant mode use the factor $1-t_\delta^m$ in (8). Consequently the Hall--Littlewood Cauchy specializations

$$
p_m(\rho_a)=\frac{ma_m}{1-t_\delta^m},
\qquad
p_m(\rho_b)=\frac{mb_m}{1-t_\delta^m}
\tag{10}
$$

are holomorphic at $\delta=0$ for this finite mode set. The corresponding conditional normalized integral has the expansion

$$
\sum_{\ell(\lambda)\le N}
\left[\prod_{r=N-\ell(\lambda)+1}^N(1-t_\delta^r)\right]
b_\lambda(t_\delta)
P_\lambda(\rho_a;t_\delta)P_\lambda(\rho_b;t_\delta).
\tag{11}
$$

All dependence on $N$ is in the displayed finite product. At $N=5K+r$, a length greater than $5j+r$ has at least $j+1$ root zeros and cannot contribute to the $j$-th derivative. For lengths at most $5j+r$, the coefficient of regulator order $a$ in that product is polynomial in $K$ of degree at most $a$. An artificially included length greater than $N$ contributes zero identically because the product contains $1-t^0$.

This proves the rank-polynomial identity first coefficientwise in the finite collection of Gaussian fields. The conditional ordered contour is entire in those fields, and differentiation is dominated by a polynomial times $e^{C\sum_{m\le M}|\xi_m|}$. Gaussian integration therefore preserves the identity and proves (7) for $\mathcal E^{(M)}$.

There is deliberately no assertion of an infinite-mode Hall--Littlewood neighborhood uniform in $M$. For example, the denominator $e^{\delta m/2}+1$ in (8) has singularities whose distance to the origin decreases with $m$. Instead, the contour bound in the next section proves normal convergence of the original oriented integrals $\mathcal E_n^{(M)}$ and of their root derivatives as $M\to\infty$, at every rank involved in (7). Passing to that limit in the finite interpolation identity proves (7) for the complete physical source.

The same argument at derivative order zero also gives

$$
\mathcal E_{5K+r}(0)=\mathcal E_r(0),\qquad
\mathcal E_{5K}(0)=1.
\tag{12}
$$

For $K\ge j$, the useful Lagrange form of (7) is

$$
\mathcal J_j^{(r)}(K)=\binom Kj\left[
\mathcal J_j^{(r)}(j)+
\sum_{s=0}^{j-1}(-1)^{j-s}\binom js
\frac{K-j}{K-s}\mathcal J_j^{(r)}(s)\right].
\tag{13}
$$

In particular,

$$
|\mathcal J_j^{(r)}(K)|
\le2^j\binom Kj\max_{0\le s\le j}|\mathcal J_j^{(r)}(s)|.
\tag{14}
$$

All dependence on a growing derivative order will now be kept explicit.

## Common contour and all-mode bound

Fix

$$
0<h<\min\left\{1,\frac{4\beta}{7}\right\}.
\tag{15}
$$

At rank $n$, use the ordered circles

$$
|u_i|=\exp\!\left[\frac h n
\left(i-\frac{n+1}{2}\right)\right],
\qquad i=1,\ldots,n,
\tag{16}
$$

and the complex regulator disk $|\delta|\le h/(2n)$. Put

$$
C(h):=\frac34+\frac12\log\frac{4\cosh(h/2)}h.
\tag{17}
$$

Then the oriented scalar factor satisfies

$$
|\mathcal A_{t_\delta}(u)|\le e^{C(h)n^2}
\tag{18}
$$

uniformly on these circles and this disk. To see this, an edge of label distance $m=k-i$ has $|u_i/u_k|=e^{-x}$, $x=hm/n$. With $a=h/(2n)\le x/2$,

$$
\left|\frac{1-u_i/u_k}{1-t_\delta u_i/u_k}\right|
\le\frac{1+e^{-x}}{1-e^{-(x-a)}}
=e^{-a/2}\frac{\cosh(x/2)}{\sinh((x-a)/2)}
\le\frac{4n\cosh(h/2)}{hm}.
\tag{19}
$$

The remaining product is bounded using

$$
\sum_{m=1}^{n-1}(n-m)\log(n/m)
\le n^2\int_0^1(1-x)\log(1/x)\,dx
=\frac34n^2.
\tag{20}
$$

Here the right Riemann sum is below the integral because the integrand decreases on $(0,1)$.

For the regular source, set $a=h/(2n)$. The numerator in (2) gives

$$
|h_m(\delta)|
\le\frac{4e^{-(\beta-a/2)m}+2e^{-2(\beta-a/2)m}}
{(1-e^{-\beta m})^2},
$$
$$
|g_m(\delta)|
\le\frac{8e^{-(\beta-3a/2)m}+4e^{-(2\beta-2a)m}}
{(1-e^{-\beta m})^2}.
\tag{21}
$$

On the circles, $|P_mP_{-m}|\le n^2e^{hm}$. Since $a\le h/2$, define the finite all-mode constant

$$
R_\beta(h):=
\sum_{m\ge1}
\frac{8e^{-(\beta-7h/4)m}+4e^{-(2\beta-2h)m}}
{m(1-e^{-\beta m})^2}.
\tag{22}
$$

Both exponents are positive under (15), and therefore

$$
|R_n(\delta,u)|\le n^2R_\beta(h).
\tag{23}
$$

A finite closed-form upper bound, when preferred to the convergent sum, is

$$
R_\beta(h)\le
\frac{-8\log\bigl(1-e^{-(\beta-7h/4)}\bigr)
-4\log\bigl(1-e^{-(2\beta-2h)}\bigr)}
{(1-e^{-\beta})^2}.
\tag{24}
$$

The same summable majorant controls the tail after any cutoff $M$. Consequently the source and its exponential converge normally on the regulator disk and the original ordered circles. The scalar denominators remain strictly nonzero there. This proves the common-in-$M$ holomorphic domain and derivative convergence required after (11), using the original integrand rather than an infinite-mode Hall--Littlewood specialization.

With

$$
D_\beta(h):=C(h)+R_\beta(h),
\tag{25}
$$

the complete normalized integral obeys

$$
\boxed{
\sup_{|\delta|\le h/(2n)}|\mathcal E_n(\delta)|
\le e^{D_\beta(h)n^2}.}
\tag{26}
$$

Its Cauchy estimate is

$$
\frac{|\mathcal E_n^{(j)}(0)|}{j!}
\le\left(\frac{2n}{h}\right)^j
e^{D_\beta(h)n^2}.
\tag{27}
$$

All constants in these estimates are independent of $n,j,M$.

## Growing-order theorem

Let $N=5K+r$ and $1\le j\le K$. Combining (14) and (27), with $n=5s+r\le5j+r$, gives

$$
\frac{\delta_N^j}{j!}|\mathcal J_j^{(r)}(K)|
\le2^j\binom Kj
\left(\frac{2\beta(5j+r)}{hN^2}\right)^j
e^{D_\beta(h)(5j+r)^2}.
$$

The rank-zero term, if present, is identically zero for positive derivative order. Using $\binom Kj\le(eK/j)^j$, $K\le N/5$, and $(1+r/(5j))^j\le e^{r/5}$ proves the explicit uniform bound

$$
\boxed{
\frac{\delta_N^j}{j!}|\mathcal J_j^{(r)}(K)|
\le e^{r/5}\left(\frac{4e\beta}{hN}\right)^j
e^{D_\beta(h)(5j+r)^2},
\qquad 1\le j\le\lfloor N/5\rfloor.}
\tag{28}
$$

Define the actual root Taylor polynomial evaluated at the balanced regulator by

$$
\mathcal T_{N,J}:=
\mathcal E_r(0)+\sum_{j=1}^J\frac{\delta_N^j}{j!}\mathcal J_j^{(r)}(K),
\qquad 0\le J\le K,\quad N=5K+r.
\tag{29}
$$

For $N\ge4e\beta/h$, equations (28)--(29) imply

$$
|\mathcal T_{N,J}|
\le e^{r/5}(J+1)e^{D_\beta(h)(5J+r)^2}.
\tag{30}
$$

In particular, for every sequence of integers $J_N=o(N)$,

$$
\boxed{
\limsup_{N\to\infty}
\frac1{N^2}\log|\mathcal T_{N,J_N}|\le0.}
\tag{31}
$$

For a linear fraction $J_N/N\to\rho\in[0,1/5]$, the same proof gives

$$
\boxed{
\limsup_{N\to\infty}
\frac1{N^2}\log|\mathcal T_{N,J_N}|
\le25\rho^2D_\beta(h).}
\tag{32}
$$

One may take the infimum over the fixed admissible values of $h$ in (32). The bounded residue $r=N\bmod5$ disappears from both rates, so these statements apply to arbitrary rank sequences. They are upper bounds; cancellation could make a Taylor polynomial smaller.

There is also convergence of a logarithmically growing initial segment. If $0<\alpha<1/(25D_\beta(h))$ and $J_N\le\alpha\log N$, then (28) gives, uniformly in the residue class,

$$
\mathcal T_{N,J_N}-\mathcal E_{N\bmod5}(0)\longrightarrow0.
\tag{32a}
$$

Indeed, the exponent $D_\beta(h)(5j+r)^2$ is bounded by $25D_\beta(h)\alpha j\log N+O_h(j+1)$ in this range, so the sum of all positive-order terms is bounded by a geometric series with ratio $O_h(N^{-(1-25D_\beta(h)\alpha)})$. On $5\mid N$, the limit in (32a) is one, and hence these logarithmic truncations have an actual two-sided quadratic rate of zero. For other residues the same conclusion follows if their fixed-rank root value is nonzero.

The finite scalar product has $\log|(t_{\delta_N};t_{\delta_N})_N|=O(N\log N)$; see also [balanced-root-factorial.md](balanced-root-factorial.md). The rank-independent factor $I_1^U(\delta_N)$ relating $U(N)$ and $SU(N)$ is bounded above and below in modulus near the root. Therefore (31) and (32) also apply to the index approximations

$$
I_{N,J}^{U}:=
\frac{\mathcal T_{N,J}}{(t_{\delta_N};t_{\delta_N})_N},
\qquad
I_{N,J}^{SU}:=\frac{I_{N,J}^{U}}{I_1^U(\delta_N)}.
\tag{33}
$$

For any fixed admissible $h$ and any

$$
\rho<\sqrt{\frac{P_*}{25D_\beta(h)}},
\qquad P_*:=\frac{3\beta}{2},
\tag{34}
$$

the part of the root expansion through order $\lfloor\rho N\rfloor$ has a certified upper rate strictly below $P_*$. Thus an actual index with upper rate $P_*$ would require its unretained tail to supply that rate. This implication is conditional on the actual pressure; the theorem does not prove that pressure or a lower bound on the tail.

The balanced point lies inside the Cauchy disk used for rank $N$ once $N>2\beta/h$. Its complete Taylor series is therefore convergent there. The next bound gives a sufficient cutoff for an exponentially small absolute tail, although that cutoff is larger than order $N$.

## Sufficient cutoff for an absolute remainder

For an arbitrary integer $J\ge0$, define the complete rank-$N$ Taylor polynomial

$$
\mathcal S_{N,J}:=
\sum_{j=0}^J\frac{\delta_N^j}{j!}\mathcal E_N^{(j)}(0).
\tag{34a}
$$

This agrees with $\mathcal T_{N,J}$ when $J\le\lfloor N/5\rfloor$, but has no restriction on its order. Put $a_N=2\beta/(hN)<1$. The rank-$N$ Cauchy estimate (27), summed geometrically, gives

$$
\boxed{
|\mathcal E_N(\delta_N)-\mathcal S_{N,J}|
\le e^{D_\beta(h)N^2}
\frac{a_N^{J+1}}{1-a_N}.}
\tag{34b}
$$

In particular, for any fixed $\epsilon>0$, the sufficient cutoff

$$
J_N=\left\lceil
\frac{(D_\beta(h)+\epsilon)N^2}{\log N}
\right\rceil
\tag{34c}
$$

satisfies

$$
\boxed{
|\mathcal E_N(\delta_N)-\mathcal S_{N,J_N}|
\le\exp[-\epsilon N^2+o(N^2)].}
\tag{34d}
$$

Indeed, $\log a_N=-\log N+\log(2\beta/h)$, so the logarithm of (34b) is at most $-\epsilon N^2+O(N^2/\log N)$. Division by the finite scalar factor and the abelian factor changes this error exponent by only $o(N^2)$, giving the same absolute-remainder rate for the corresponding $U(N)$ and $SU(N)$ index approximations. This is an absolute estimate, not a relative estimate near possible zeros.

The bound (34b) is valid at every cutoff. At $J=O(N)$ its exponent remains $D_\beta(h)N^2-O(N\log N)$, so it does not settle whether an extensive number of root derivatives already captures the physical pressure.

Combining (34) and (34d), if the actual index has upper rate $P_*$, then for any $0<\rho<\min\{1/5,\sqrt{P_*/(25D_\beta(h))}\}$ that rate must be supplied by the signed sum over the finite band

$$
\lfloor\rho N\rfloor<j\le
\left\lceil\frac{(D_\beta(h)+\epsilon)N^2}{\log N}\right\rceil.
\tag{34e}
$$

The number of terms in this band is subexponential on the $N^2$ scale. This conditional localization does not assert the actual pressure or the survival of an individual term after cancellation.

## Sharper scalar field consequence

For the scalar conditional function $F_N(w;q)$ alone, positive moment polynomials remove the $j^2$ contour cost from a bound that uses $|w|$. This gives a separate useful estimate on the macroscopic field scale. In this subsidiary section take $N=5K$.

The moment polynomial of [finite-beta-conditional-jet.md](finite-beta-conditional-jet.md) satisfies

$$
M_{n,k}(q)\in\mathbb N[q],\qquad
\deg M_{n,k}\le k(n-1).
\tag{35}
$$

For completeness, the degree bound follows from the Hall--Littlewood expansion $p_1^k=\sum_\lambda A_\lambda(q)P_\lambda$. The one-box Pieri rule gives $\deg A_\lambda\le n(\lambda):=\sum_i(i-1)\lambda_i$: the degree of a one-box coefficient is at most the row index of that box minus one. The degree of the finite norm is the number of unequal pairs of parts, padding $\lambda$ by zeros to length $n$. Finally,

$$
k(n-1)-2n(\lambda)
=\sum_{i<r}(\lambda_i-\lambda_r)
\ge\#\{i<r:\lambda_i\ne\lambda_r\}.
\tag{36}
$$

The asserted degree follows term by term.

Let $J_j(K,w)$ denote the scalar conditional derivative from equation (17) of finite-beta-conditional-jet.md. Positivity and (35) show that, at rank $n=5s$,

$$
\frac{|J_j(s,w)|}{j!}
\le\frac{(n-1)^j}{j!}
\sum_{k\ge0}k^jM_{n,k}(1)\frac{|w|^k}{(k!)^2}.
\tag{37}
$$

For any $\eta>0$, the elementary inequality $k^j\le j!\eta^{-j}e^{\eta k}$ and $F_n(u;1)=I_0(2\sqrt u)^n$ imply

$$
\frac{|J_j(s,w)|}{j!}
\le\left(\frac{n-1}{\eta}\right)^j
I_0(2e^{\eta/2}\sqrt{|w|})^n
\le\left(\frac{n-1}{\eta}\right)^j
e^{2ne^{\eta/2}\sqrt{|w|}}.
\tag{38}
$$

Apply the exact scalar rank interpolation, choose $\eta=1/N$, and set $w=N^2W$. For every $1\le j\le N/5$,

$$
\boxed{
\frac{\delta_N^j}{j!}|J_j(N/5,N^2W)|
\le(2e\beta)^j
\exp\!\left[10jN e^{1/(2N)}\sqrt{|W|}\right].}
\tag{39}
$$

Thus all scalar field Taylor truncations through $J_N=o(N)$ have nonpositive quadratic upper rate, uniformly for $W$ in compact sets. If $J_N/N\to\rho\le1/5$, their upper rate is at most $10\rho\sqrt{|W|}$. Unlike (31), this bound concerns the scalar slice; it is included because it is sharper when a macroscopic linear field is retained explicitly.

There is also a scalar Gaussian-transform version. For fixed complex $g$, integrate the truncated scalar series against $e^{-x}$ with $w=gx$. At rank $n$, the positive moment bound gives

$$
\int_0^\infty e^{-x}\frac{|J_j(s,gx)|}{j!}\,dx
\le\left(\frac{n-1}{\eta}\right)^j
\sum_{k\ge0}M_{n,k}(1)\frac{(e^\eta|g|)^k}{k!}
\le\left(\frac{n-1}{\eta}\right)^j
e^{e^\eta|g|n^2}.
\tag{40}
$$

The last step uses the independent-circle interpretation at $q=1$ and $|\sum_i u_i|\le n$. Rank interpolation and $\eta=1/N$ then bound its balanced $j$-th term by

$$
(2e\beta)^j e^{25e^{1/N}|g|j^2}.
\tag{41}
$$

Consequently a scalar Gaussian-transformed truncation through $J_N/N\to\rho\le1/5$ has upper rate at most $25|g|\rho^2$, and a sublinear truncation again has upper rate at most zero. This subsidiary estimate does not replace the all-mode theorem (31).

## Remaining tail

The exact rank interpolation does not make a fixed collection of low ranks sufficient when the derivative order is proportional to $N$. At those orders, the rank on the right of (14) is itself proportional to $N$, and the bound (28) permits a nonzero quadratic exponent. Orders above $N/5$ are also outside the displayed interpolation estimate.

The present result therefore identifies a necessary collective scale and a sufficient absolute-approximation scale: a positive quadratic pressure cannot be generated by any $o(N)$ initial segment, while a cutoff of order $N^2/\log N$ suffices for an exponentially small absolute remainder. Controlling the signed contribution of orders proportional to $N$, and the remainder at such an extensive cutoff, is the remaining problem. The available absolute contour bound does not determine that cancellation.
