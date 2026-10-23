# Positive first thermal coefficient

Date: 2026-10-23. An exact Whittaker boundary commutator proves coefficientwise positivity of the complete first thermal coefficient of the normalized native packet, for every rank and every source degree, at all geometric and remaining thermal degrees. The argument closes the extra geometric-factor gap in the first-thermal reduction identified by the replica-window route. It complements [positivity at first geometric order](ward-native-first-normalized-deformation-31.md); neither result proves the full generic three-variable conjecture. The boundary algebra and normalization have been independently checked within the research team.

## First thermal reduction

Use the complete packet and source normalization

$$
\begin{aligned}
\mathcal S_{N,r}(q,h,u)
&=\frac1{(h;h)_\infty}\int_{U(N)}X_1^r
\exp\!\left[\sum_{m\ge1}\frac1m
\left(1-\frac{(1-q^m)(1-u^m)}{1-h^m}\right)X_m\right]dU,\\
\mathcal F_{N,r}(q,h,u)&=\frac{\mathcal S_{N,r}(q,h,u)}{(1-h)^{2r}},
\qquad X_m=p_m(U)p_m(U^{-1}).
\end{aligned}
\tag{1}
$$

At order $q^1$, only the $m=1$ exponent varies. The replica-window reduction is therefore the exact identity

$$
[q]\mathcal F_{N,r}(q,h,u)
=(1-u)(1-h)\,\mathcal H_{N,r+1}(u,h),
\tag{2}
$$

where the normalized Whittaker thermal face is

$$
\mathcal H_{N,s}(t,h)
:=\frac{\mathcal S_{N,s}(t,h,0)}{(1-h)^{2s}}
=\frac{\mathcal S_{N,s}(0,h,t)}{(1-h)^{2s}}.
\tag{3}
$$

The second equality uses the exact $q\leftrightarrow u$ symmetry of (1). The result proved below is

$$
\boxed{(1-t)(1-h)\mathcal H_{N,s}(t,h)
\in\mathbb Z_{\ge0}[[t,h]],
\qquad N\ge1,\quad s\ge1.}
\tag{4}
$$

Combining (2) with (4) gives

$$
\boxed{[q]\mathcal F_{N,r}\in\mathbb Z_{\ge0}[[h,u]],
\qquad N\ge1,\quad r\ge0.}
\tag{5}
$$

The symmetric statement for $[u]\mathcal F_{N,r}$ follows as well. A factor $1-t$ alone can be explained by shifting the top row of the Whittaker bath; the boundary commutator below retains the complete source word and supplies the additional factor $1-h$ in (4).

## Gap representation

Assume $N\ge2$. Pad a bath partition $\nu$ by zeros and use its gap coordinates

$$
n_i=\nu_i-\nu_{i+1}\quad(1\le i<N),
\qquad n_N=\nu_N,
\qquad |\nu|=\sum_{i=1}^N i n_i.
\tag{6}
$$

For $1\le i<N$, define local operators on the gap basis by

$$
b_i|n\rangle=(1-h^{n_i})|n-e_i\rangle,
\qquad
b_i^\dagger|n\rangle=|n+e_i\rangle,
\tag{7}
$$

with the first expression zero when $n_i=0$. At the last site, use the phase shift

$$
c|n\rangle=\begin{cases}|n-e_N\rangle,&n_N>0,\\0,&n_N=0,\end{cases}
\qquad c^\dagger|n\rangle=|n+e_N\rangle.
\tag{8}
$$

The dagger symbols in (7)–(8) name local operators. The complete multiplication and its finite Whittaker adjoint are exactly

$$
\begin{aligned}
M&=b_1^\dagger+\sum_{i=1}^{N-2}b_i b_{i+1}^\dagger+b_{N-1}c^\dagger,\\
A&=b_1+\sum_{i=1}^{N-2}b_i^\dagger b_{i+1}+b_{N-1}^\dagger c.
\end{aligned}
\tag{9}
$$

These are precisely [the finite Whittaker Pieri coefficients](ward-native-whittaker-thermal-axis-30.md): a top-row addition has coefficient $1$, every other addition has coefficient $1-h^{n_{i-1}}$, every nonbottom removal has coefficient $1-h^{n_i}$, and a bottom removal has coefficient $1$. In particular,

$$
\overline M:=\frac{M}{1-h},
\qquad \overline A:=\frac{A}{1-h}
\tag{10}
$$

have nonnegative Taylor coefficients entrywise. Their nonconstant polynomial entries are $[n]_h=1+h+\cdots+h^{n-1}$; their boundary entries are $(1-h)^{-1}$.

## Exact commutator

At a bosonic site,

$$
b_i^\dagger b_i=1-h^{\mathsf n_i},
\qquad b_i b_i^\dagger=1-h^{\mathsf n_i+1},
$$

where $\mathsf n_i$ is the diagonal occupation operator. At the last site, $cc^\dagger=1$ and $c^\dagger c=1-\Pi_0$, where $\Pi_0=\mathbf1_{\mathsf n_N=0}$. Different sites commute. In the commutator of the two sums (9), only matching bonds contribute. The left boundary contributes $(1-h)h^{\mathsf n_1}$, an interior bond contributes

$$
(1-h)\bigl(h^{\mathsf n_{i+1}}-h^{\mathsf n_i}\bigr),
$$

and the right boundary contributes

$$
-(1-h)h^{\mathsf n_{N-1}}
+(1-h^{\mathsf n_{N-1}+1})\Pi_0.
$$

All bulk terms telescope, leaving

$$
\boxed{[A,M]=B:=(1-h^{\mathsf n_{N-1}+1})\Pi_0,
\qquad
\overline B:=\frac{B}{1-h}=[\mathsf n_{N-1}+1]_h\Pi_0.}
\tag{11}
$$

Thus the normalized complete commutator, including the finite determinant boundary, is coefficientwise nonnegative.

## Thermal boundary identity

The exact bath operator on this face is

$$
T|n\rangle=\frac{t^{\sum_{i=1}^N i n_i}}{(h;h)_{n_N}}|n\rangle,
\qquad
\mathcal S_{N,s}(t,h,0)=\operatorname{Tr}(TA^sM^s).
\tag{12}
$$

Every term in $M$ raises the thermal degree by one. Only its last term changes $n_N$. Define

$$
M_{\mathrm{last}}=b_{N-1}c^\dagger,
\qquad
R=\frac{h^{\mathsf n_N+1}}{1-h^{\mathsf n_N+1}},
\qquad K=M_{\mathrm{last}}R.
\tag{13}
$$

The diagonal $R$ is evaluated before the bottom-row addition. The ratio of destination and source bath weights is $t$ on every other addition and $t/(1-h^{n_N+1})$ on the last one. Therefore

$$
\boxed{TM=t(M+K)T.}
\tag{14}
$$

The plus sign in (14) differs from the Hall occupation identity used in [the first geometric coefficient proof](ward-native-first-normalized-deformation-31.md#thermal-commutation-identity). Here the complete determinant-layer denominator increases when the last gap increases.

Using $A^sM=MA^s+\sum_{j=0}^{s-1}A^{s-1-j}BA^j$, multiplying by $M^{s-1}$, and applying (14) inside the cyclic trace yields

$$
\begin{aligned}
(1-t)\mathcal S_{N,s}(t,h,0)
={}&\sum_{j=0}^{s-1}
\operatorname{Tr}\!\left(TA^{s-1-j}BA^jM^{s-1}\right)\\
&+t\operatorname{Tr}\!\left(KTA^sM^{s-1}\right).
\end{aligned}
\tag{15}
$$

No thermal partition or source endpoint has been omitted in (15).

## Positive trace formula

Set $\overline M_{\mathrm{last}}=M_{\mathrm{last}}/(1-h)$ and introduce the positive diagonal series

$$
\begin{aligned}
\Theta&=(1-h)RT,\\
\Theta|n\rangle
&=\frac{h^{n_N+1}t^{\sum_{i=1}^N i n_i}}
{\prod_{j=2}^{n_N+1}(1-h^j)}|n\rangle.
\end{aligned}
\tag{16}
$$

The empty denominator for $n_N=0$ equals one. Dividing (15) by $(1-h)^{2s-1}$ gives the exact formula

$$
\boxed{
\begin{aligned}
(1-t)(1-h)\mathcal H_{N,s}(t,h)
={}&\sum_{j=0}^{s-1}
\operatorname{Tr}\!\left(T\overline A^{s-1-j}\overline B
\overline A^j\overline M^{s-1}\right)\\
&+t\operatorname{Tr}\!\left(\overline M_{\mathrm{last}}\Theta
\overline A^s\overline M^{s-1}\right).
\end{aligned}}
\tag{17}
$$

Every entry of every factor on the right of (17) has nonnegative coefficients in $t,h$, by (10)–(12) and (16). Hence (17) proves (4) for $N\ge2$.

All identities hold degreewise as formal series. A prescribed thermal degree bounds $\sum_i i n_i$ and therefore leaves finitely many bath states. A source word has fixed finite length and finitely many legal row choices. Every remaining factor is a power series in $h$ with nonnegative exponents. Matrix multiplication, cyclic reindexing, and coefficient extraction thus involve finitely many terms at each specified pair of degrees.

At $N=1$, the trace insertion equals one and the $q$-binomial theorem gives $\mathcal S_{1,s}(t,h,0)=(t;h)_\infty^{-1}$ independently of $s$. For $s\ge1$,

$$
(1-t)(1-h)\mathcal H_{1,s}(t,h)
=\frac1{(1-h)^{2s-1}(th;h)_\infty},
\tag{18}
$$

which is positive and completes (4)–(5).

The theorem controls the entire $q^1$ coefficient at all $h,u$ degrees, rather than only a finite jet or a finite numerical box.

## Next boundary current

A local identity is available for the degree-two Whittaker row current, but it does not yet prove the second thermal coefficient. Let $E=M_{e_2}$ and

$$
C_2=M_{P_{(2)}(\,\cdot\,;h,0)}
=M^2-(1-h)E,
\qquad
M_{\mathrm{nonlast}}=M-M_{\mathrm{last}}.
$$

Then

$$
\boxed{
[A,C_2]
=\bigl((1+h)M_{\mathrm{nonlast}}+M_{\mathrm{last}}\bigr)B.
}
\tag{19}
$$

In particular, $[A,C_2]/(1-h)^2$ has nonnegative coefficients. Its finite adjoint gives the corresponding positive reversed boundary identity.

Here is a direct derivation. Write $M_i$ for the addition to row $i$ in (9), so $M_N=M_{\mathrm{last}}$, and retain $\Pi_0=\mathbf1_{n_N=0}$. The commutator $[A,E]$ only records an intermediate lowering step outside the polynomial chamber. Such a step removes the last row from a partition with $\nu_N=0$, and a returning vertical two-strip must add that last row and one other row. The Whittaker vertical-strip coefficient is the product of $1-h^{\nu_{i-1}-\nu_i}$ at the start of each block of added rows, with coefficient $1$ for a block beginning at row $1$. Thus

$$
[A,E]
=M_{\mathrm{nonlast}}B
+M_{N-1}h^{\mathsf n_{N-1}+1}\Pi_0.
\tag{20}
$$

For a nonadjacent returning row, the bottom block contributes $B$; for row $N-1$, the two added rows form one block and the extra term in (20) supplies the missing factor. Separately, the diagonal $B$ in (11) obeys

$$
BM-MB
=(1-h)M_{N-1}h^{\mathsf n_{N-1}+1}\Pi_0-M_{\mathrm{last}}B.
\tag{21}
$$

Substitute (20)–(21) into $[A,C_2]=BM+MB-(1-h)[A,E]$ to obtain (19). This additional local deduction has not had a separate independent check.

The complete second thermal kernel still combines the row and column currents. If $\mathcal V_{N,r}[F,G](t,h)$ denotes the full Whittaker thermal functional with paired insertions $p_1^rF$ and $p_1^rG$, then

$$
\begin{aligned}
[q^2]\mathcal F_{N,r}
=\frac1{(1-h)^{2r}}\Bigg\{
&(1-u^2)\left[
\frac{\mathcal V_{N,r}[P_{(2)},P_{(2)}](u,h)}{(h;h)_2}
+\frac{\mathcal V_{N,r}[e_2,e_2](u,h)}{1-h}
\right]\\
&-\frac{u(1-u)}{(1-h)^2}\mathcal S_{N,r+2}(0,h,u)
\Bigg\}.
\end{aligned}
\tag{22}
$$

Equation (22) follows by expanding the complete Whittaker Cauchy quotient through degree two; it is equivalent to the power-sum form containing $p_1^2$ and $p_2$. The final subtraction still requires a combined trace cancellation, and (19) alone does not establish its positivity. The full three-variable statement for thermal degree at least two, including this second coefficient, remains open.
