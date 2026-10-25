# Interior covariance pole in the rank-dual bulk

Date: 2026-10-25. Batch 45, baseline `fd973bf`. The exploration entry was reread in full. The bath-integrated rank-$N$ bulk representation is useful, but its Gaussian contraction introduces a scalar covariance product with a pole strictly inside the physical disk. This note certifies that pole with exact rational inequalities and states the resulting limit on separate Taylor transfer. It does not identify a pole of the exact physical sector.

## Contracted covariance

Retain

$$
\begin{aligned}
p&=\frac9{10}-\frac i4,\qquad
\delta_k=(1-p^k)(B_k-1),\\
B_k(x)&=\frac{1-x^{3k}/p^k}{(1-x^k)^3},\qquad
\eta_k=2-p^k-p^{-k},\\
a_k&=p^k-\delta_k,
\qquad g_k=1-a_k=(1-p^k)B_k,\\
q_k&=\alpha_k\beta_k
=\delta_k(\delta_k+\eta_k).
\end{aligned}
\tag{1}
$$

The [signed Gaussian pairing](global-fredholm-bath-integrated-bulk-45.md) of the two heat-integrated bulk kernels has Schur-complement denominator

$$
\mathscr D_k=g_k^2-q_k.
\tag{2}
$$

Its scalar factor and new source coefficients are

$$
\mathcal Z_{\mathrm{bulk}}(x)=\prod_{k\ge1}\mathscr D_k(x)^{-1},
\qquad
b_k=1-\frac{g_k}{\mathscr D_k},
\qquad
c_k^+=\frac{\alpha_k}{\mathscr D_k},
\qquad
c_k^-=\frac{\beta_k}{\mathscr D_k}.
\tag{3}
$$

An auxiliary charge radius rescales $c_k^\pm$ by reciprocal factors and does not change $\mathscr D_k$. Thus the issue below cannot be removed by choosing a different scalar charge contour.

There is a useful exact simplification. Since

$$
\delta_k+\eta_k=(1-p^k)(B_k-p^{-k}),
$$

one obtains

$$
\boxed{
\mathscr D_k
=\frac{(1-p^k)^2}{p^k}
\left[(1+p^k)B_k-1\right].
}
\tag{4}
$$

For $k=1$, set

$$
P(x)=x^3+3px^2-3px-p^2.
\tag{5}
$$

Then

$$
\boxed{
\mathscr D_1(x)
=-\frac{(1-p)^2}{p^2(1-x)^3}P(x).
}
\tag{6}
$$

## Certified interior zero

The cubic (5) has exactly one zero, counted with multiplicity, in

$$
\boxed{
\left|x-\left(-\frac{2474235}{10^7}
+i\frac{573129}{10^7}\right)\right|<10^{-6}.
}
\tag{7}
$$

Write the center as $z_0$ and the radius as $\varepsilon$. Its Taylor expansion is exact:

$$
P(z_0+w)=P(z_0)+P'(z_0)w+3(z_0+p)w^2+w^3.
\tag{8}
$$

The [rational certificate](global_fredholm_bulk_pole_45.py) proves

$$
\begin{aligned}
|P(z_0)|+3|z_0+p|\varepsilon^2+\varepsilon^3
&<1.375800\times10^{-7},\\
|P'(z_0)|\varepsilon&>\frac{15}{4}\,10^{-6}.
\end{aligned}
\tag{9}
$$

Rouché's theorem compares (8) with $P'(z_0)w$ and proves (7). Counting multiplicity also proves that this zero is simple. Denote it by $x_0$. The same certificate gives

$$
\boxed{
|x_0|<0.253976<\frac{127}{500}
<\frac{99}{350}<\frac27.
}
\tag{10}
$$

Thus the covariance zero lies strictly inside the physical radius and strictly closer to zero than the actual evaluation point $x_*=99i/350$.

At $x_0$, equation (4) gives $B_1=1/(1+p)$ and
$g_1=(1-p)/(1+p)\ne0$. Hence $q_1=g_1^2\ne0$. The numerators of $b_1,c_1^+,c_1^-$ in (3) do not all vanish; in fact each displayed source coefficient has a nonremovable pole at $x_0$.

## Remaining modes cannot cancel the scalar pole

Let $R=51/200$ and $s_-=93/100$. For $|x|\le R$ and $k\ge2$, write

$$
\mathscr D_k=(1-p^k)^2(1+e_k),
\qquad
e_k=\frac{1+p^k}{p^k}(B_k-1).
\tag{11}
$$

The complete bound

$$
|e_k|
\le\frac{2}{(1-R^2)^3}
\left[3(R/s_-)^k+(R^3/s_-^2)^k\right]
\tag{12}
$$

follows from $|p|>s_-$ and
$|B_k-1|\le[3R^k+(R^3/s_-)^k]/(1-R^k)^3$.
The right side of (12) decreases with $k$, and its value at $k=2$ is below

$$
0.552807<\frac{14}{25}<1.
\tag{13}
$$

Its sum over all $k\ge2$ is finite, below $0.761322$. Therefore every $\mathscr D_k$ with $k\ge2$ is nonzero on this disk, and their infinite product converges locally uniformly to an analytic nonzero function. Since $|x_0|<127/500<R$, the scalar product in (3) has a genuine simple pole at $x_0$.

This conclusion retains every source mode. No finite-mode diagnostic is used to infer the pole of the infinite product.

## Consequence for a complete physical jet

The scalar product $\mathcal Z_{\mathrm{bulk}}$ is analytic near zero, but its Taylor radius is at most $|x_0|<|x_*|$. Its ordinary Taylor series therefore cannot be evaluated at $x_*$ by summing that series. A pointwise bound for an analytic continuation of the bulk expression near $x_*$ does not, by itself, bound its complete Taylor polynomial through degree $24N^2$.

In particular, the large-circle Cauchy argument used for the exact sectors in [batch 44](global-fredholm-charged-biprofile-44.md) cannot simply be applied to the separately factored bulk covariance: every circle enclosing the physical disk also encloses $x_0$.

The exact physical sector is analytic on the larger disk already used in that argument. Its representation contains the escaped-wall correction. Consequently any singular covariance factors must be handled through cancellation in the remaining integral or in the combined bulk and wall expression before such a transfer is justified.

The certificate does **not** prove that the full rank-$N$ bulk integral has a nonremovable singularity after all of its integrations. Such additional cancellation would itself need a proof. What is proved here is that its explicit scalar Gaussian product and source coefficients are singular, so their separate absolute-value estimates cannot supply the required analytic Taylor control across the physical disk.

The [escaped-count grading](global-fredholm-escaped-grading-45.md) keeps the full finite polynomial exact while retaining the necessary wall terms. It provides a suitable setting for a future estimate of those cancellations; it does not yet provide that estimate.

## Author certificate

Run

```sh
uv run python research/n4-sym-index-dressed-entropy/work/global_fredholm_bulk_pole_45.py
```

The [script](global_fredholm_bulk_pole_45.py) and [output](global-fredholm-bulk-pole-45.json) certify the Rouché inequality, the physical-radius comparison, and the complete higher-mode nonvanishing bound using exact integer and rational arithmetic with directed square-root bounds. The certificate passed. No additional independent review was performed.
