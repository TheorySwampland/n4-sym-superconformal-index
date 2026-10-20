# Full-index collapse at an exponentially fine scalar regulator

Date: 2026-10-20. The complete physical index has an actual scalar-vacuum regime on sufficiently fine exponential approaches to the fifth root. The normalized numerator converges to its bounded residual-rank root value, and, on ranks divisible by five, the unnormalized index has pressure exactly equal to one fifth of the regulator exponent. This is a theorem about a different regulator scale from the balanced approach. It does not determine a coefficient-window entropy or the pressure at the balanced regulator.

The argument combines the complete-source rank-polynomial identity and contour bound in [finite-beta-growing-jet.md](finite-beta-growing-jet.md) with the scalar normalization in [balanced-root-factorial.md](balanced-root-factorial.md). It also gives an exact finite difference summation before estimating. The derivation awaits independent review.

## Complete rank difference

Keep the full benchmark source and its normalization

$$
\mathcal E_N(\delta)=(t_\delta;t_\delta)_N I_N^U(\delta),
\qquad t_\delta=\zeta e^{-\delta},
\qquad \zeta=e^{2\pi i/5},
\qquad \beta=\frac\pi{\sqrt{15}}.
\tag{1}
$$

The regular source, including its dependence on the regulator, is exactly the one in finite-beta-growing-jet.md. In particular this argument does not discard the resonant regular modes. Write

$$
N=5K+r,\qquad 0\le r<5,
$$
$$
\mathcal D_m^{(r)}(\delta)
 :=\sum_{s=0}^m(-1)^{m-s}\binom ms
 \mathcal E_{5s+r}(\delta),\qquad m\ge0.
\tag{2}
$$

Finite Newton inversion gives, without approximation,

$$
\boxed{
\mathcal E_{5K+r}(\delta)
=\sum_{m=0}^K\binom Km\mathcal D_m^{(r)}(\delta).}
\tag{3}
$$

For each regulator order $j$, the established rank-polynomial theorem says that $\mathcal E_{5s+r}^{(j)}(0)$ is a polynomial in $s$ of degree at most $j$. Taking the $m$-th difference therefore proves

$$
\operatorname{ord}_{\delta=0}\mathcal D_m^{(r)}\ge m.
\tag{4}
$$

The vanishing statement concerns the complete physical source. Every term in (3) retains all of its regulator orders; this is not a Taylor truncation.

Fix an admissible contour width and its all-mode constant,

$$
0<h<\min\{1,4\beta/7\},\qquad D=D_\beta(h),
\tag{5}
$$

as defined in equations (17), (22), and (25) of finite-beta-growing-jet.md. At rank $n\ge1$ the proven bound is

$$
\sup_{|\delta|\le h/(2n)}|\mathcal E_n(\delta)|
\le e^{Dn^2}.
\tag{6}
$$

For $m\ge1$, put $n_m=5m+r$ and $R_m=h/(2n_m)$. Every rank in (2) has a holomorphic disk containing $|\delta|\le R_m$. The triangle inequality and (6) give

$$
\sup_{|\delta|\le R_m}|\mathcal D_m^{(r)}(\delta)|
\le2^m e^{Dn_m^2}.
$$

Divide by $\delta^m$ using (4), then use the maximum modulus principle. For $|\delta|\le R_m$,

$$
|\mathcal D_m^{(r)}(\delta)|
\le2^m e^{D(5m+r)^2}
\left(\frac{2(5m+r)|\delta|}{h}\right)^m.
\tag{7}
$$

Since $\binom Km\le(eK/m)^m$, $K\le N/5$, and $(1+r/(5m))^m\le e^{r/5}$, this yields the uniform complete-block estimate

$$
\boxed{
\binom Km|\mathcal D_m^{(r)}(\delta)|
\le e^{r/5}\left(\frac{4eN|\delta|}{h}\right)^m
e^{D(5m+r)^2},\qquad1\le m\le K.}
\tag{8}
$$

It suffices that $|\delta|\le h/(2N)$ for every block to obey this estimate.

## Exponential approach

Let $\delta_N>0$ satisfy

$$
\frac{-\log\delta_N}{N}\longrightarrow\kappa,
\qquad \kappa>5D.
\tag{9}
$$

Then, for every fixed nonnegative integer $L$,

$$
\boxed{
\mathcal E_N(\delta_N)
=\sum_{j=0}^L\frac{\delta_N^j}{j!}
\mathcal E_N^{(j)}(0)
+O_{L,h,\kappa}\bigl((N\delta_N)^{L+1}\bigr).}
\tag{10}
$$

The estimate is uniform over all five residue classes. The constant and the sufficiently large starting rank may depend on the sequence through its eventual convergence in (9). In particular,

$$
\boxed{
\mathcal E_N(\delta_N)
=\mathcal E_{N\bmod5}(0)+O_{h,\kappa}(N\delta_N).}
\tag{11}
$$

Here is a tail estimate proving these assertions without interchanging a regulator series and a growing rank. For fixed $r$, absorb the linear and constant terms of $D(5m+r)^2$ into

$$
A_r=\frac{4e}{h}e^{10Dr},\qquad
C_r=e^{r/5+Dr^2}.
$$

The right side of (8) is then

$$
C_r e^{f_N(m)},\qquad
f_N(m)=25Dm^2+m\log(A_rN\delta_N).
\tag{12}
$$

Fix an integer $M\ge1$. For $K\ge M$, convexity gives, for every integer $M\le m\le K$,

$$
f_N(m)\le f_N(M)+(m-M)
\bigl[25D(K+M)+\log(A_rN\delta_N)\bigr].
\tag{13}
$$

The bracket is at most $-cN$ eventually for some fixed $c>0$, because $K\le N/5$ and $\kappa>5D$. Therefore

$$
\boxed{
\sum_{m=M}^K\binom Km
|\mathcal D_m^{(r)}(\delta_N)|
\le\frac{C_r e^{25DM^2}(A_rN\delta_N)^M}
{1-e^{-cN}}.}
\tag{14}
$$

For $M=1$, (3) and the fixed-rank analyticity of $\mathcal E_r$ immediately give (11). For general $L$, retain only $m\le L$ in (3) and expand each of these finitely many fixed-rank functions through regulator order $L$. Their Taylor remainders, multiplied by $\binom Km$, cost $O(N^L\delta_N^{L+1})$. Equation (14) with $M=L+1$ bounds the omitted blocks by $O((N\delta_N)^{L+1})$. The Taylor coefficient of every order $j\le L$ agrees with the full rank-$N$ derivative because all blocks with $m>j$ vanish to that order. This proves (10).

For example the complete first correction is explicit in terms of two bounded ranks:

$$
\mathcal E_N(\delta_N)
=\mathcal E_r(0)+\delta_N
\left[\mathcal E_r'(0)+K
\bigl(\mathcal E_{r+5}'(0)-\mathcal E_r'(0)\bigr)\right]
+O((N\delta_N)^2).
\tag{15}
$$

The sufficient threshold $5D$ is a bound from the available complex contour. No claim that it is a sharp transition value is made.

## Actual index pressure on the divisible-rank subsequence

For $5\mid N$, the exact root value is $\mathcal E_0=1$. Thus (11) gives a nonzero numerator and

$$
\mathcal E_N(\delta_N)=1+O(N\delta_N),
\qquad 5\mid N.
\tag{16}
$$

The uniform scalar-factor calculation gives, under (9),

$$
\frac1{N^2}\log|(t_{\delta_N};t_{\delta_N})_N|
\longrightarrow-\frac\kappa5.
\tag{17}
$$

The abelian factor is nonzero and bounded above and below near this root. Indeed,

$$
I_1^U(\delta)
=\frac1{1-t_\delta}
\exp\left(\sum_{m\ge1}\frac{g_m(\delta)}m\right),
$$

and the regular-mode sum converges normally in a fixed neighborhood of $\delta=0$. Since $I_N^{SU}=I_N^U/I_1^U$, equations (16)–(17) prove

$$
\boxed{
\lim_{\substack{N\to\infty\\5\mid N}}
\frac1{N^2}\log|I_N^{SU}(\delta_N)|
=\frac\kappa5,\qquad\kappa>5D.}
\tag{18}
$$

The same conclusion holds on any fixed residue class $r$ for which $\mathcal E_r(0)\ne0$. No nonvanishing statement for the other residual ranks is needed for (18).

This supplies a genuine full-index example in which the regulator changes the pressure. The hypothesis $\log(1/\delta_N)=o(N)$ in the balanced-scale modulus estimate is therefore substantive. Equation (18) is compatible with that estimate because it lies outside its regulator range.

The logarithmic derivative also identifies a charge scale. On $5\mid N$, the proof of (11) holds uniformly on $|\delta|\le2\delta_N$. Cauchy's estimate on a disk of radius $\delta_N$ centered at $\delta_N$ therefore gives $\mathcal E_N'(\delta_N)=O(N)$. For the scalar product,

$$
\partial_\delta\log(t_\delta;t_\delta)_N
=\sum_{j=1}^N\frac{j\zeta^j e^{-j\delta}}
{1-\zeta^j e^{-j\delta}}
=\frac K\delta+O(N^2).
$$

The resonant summands are $j/(e^{j\delta}-1)=\delta^{-1}-j/2+O(\delta j^2)$, and the remaining denominators stay bounded away from zero. The abelian logarithmic derivative is bounded. Consequently

$$
\boxed{
-\partial_\delta\log I_N^{SU}(\delta_N)
=\frac{N}{5\delta_N}+O(N^2),\qquad5\mid N.}
\tag{18a}
$$

Along the physical path, $x_1=t_\delta$, $x_2=x_3=v_\delta$ with $v_\delta\propto e^{\delta/2}$, and $y=p$ is fixed. Thus the charge paired with $\delta$ is $a_1-(a_2+a_3)/2$. Equation (18a) is an exact signed canonical logarithmic derivative, not an expectation under a positive measure. Its leading scale is nevertheless exponentially larger than $N^2$.

## Why this is not a coefficient-window rate

The task fixes charges of order $N^2$ before shrinking their local window. A canonical value at an exponentially close scalar pole also receives charges much larger than $N^2$. Its pressure need not describe a window in the task.

The scalar vacuum alone demonstrates this mechanism exactly. Put

$$
V_N(t)=\prod_{j=1}^N(1-t^j)^{-1}
=\sum_{k\ge0}p_N(k)t^k.
\tag{19}
$$

For every fixed $C>0$, its coefficient mass through $k\le CN^2$ has zero quadratic rate. To see this without a partition asymptotic, take $a=1/N$. Positivity gives

$$
\sum_{k\le CN^2}p_N(k)
\le e^{CN}V_N(e^{-1/N})
\le e^{CN}\prod_{j\ge1}(1-e^{-j/N})^{-1}.
$$

Expanding the logarithm and using $e^x-1\ge x$ gives

$$
\log\prod_{j\ge1}(1-e^{-j/N})^{-1}
=\sum_{m\ge1}\frac1{m(e^{m/N}-1)}
\le\frac{\pi^2}6N.
\tag{20}
$$

Thus the cumulative mass is at most $\exp[(C+\pi^2/6)N]$. Nevertheless (17) gives

$$
\frac1{N^2}\log|V_N(\zeta e^{-\delta_N})|
\longrightarrow\frac\kappa5.
\tag{21}
$$

Subtracting any $CN^2$ truncation changes this last rate by zero: the truncated value is bounded by (20), while the full value has strictly positive quadratic rate. The scalar vacuum pressure in (21) must therefore come from the tail beyond every fixed quadratic charge cutoff.

The full-index theorem (18) proves the boundary spike, while (19)–(21) display why such a spike is not an entropy counterexample. They do not identify the full index's tail coefficient distribution. The balanced problem still requires the surviving signed sum of macroscopic rank-difference blocks at $\delta_N=\beta/N^2$.
