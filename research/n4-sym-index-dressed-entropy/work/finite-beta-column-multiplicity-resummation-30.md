# Column multiplicity resummation at full coupling

Date: 2026-10-23. Batch 30. The complete Gaussian contraction of every Hall–Littlewood column has an exact one-variable generating function with a uniform analytic radius. It shows directly that nonneutral source modes regenerate fivefold part-multiplicity blocks at positive regulator: the first Fourier mode alone produces a nonzero order-\(\delta\) contribution to the column \((1^5)\), and order \(\delta^k\) to \((1^{5k})\).

These regenerated terms can nevertheless be summed at the original physical coupling. Along \(5\mid N\), the entire column sector of the normalized canonical source is \(1+O(N^{-1})\). Its subfamily of columns with length divisible by five is \(1+O(N^{-3})\), with an explicit signed leading coefficient. A separate coefficient bound excludes positive quadratic pressure from the entire partition region of width \(o(N/\log N)\), even with unrestricted allowed height. The complementary growing-width sum remains uncontrolled. The new derivation awaits separate review.

## Exact column contraction

Keep the physical parameters and Gaussian source of [the thermal gauge](finite-beta-thermal-source-gauge-30.md):

\[
q=\zeta e^{-\delta},\qquad \zeta=e^{2\pi i/5},\qquad
p=e^{-\beta-i\pi/5},\qquad
v=p\zeta^2e^{\delta/2},\qquad
qv^2=p^2,\qquad \beta=\frac{\pi}{\sqrt{15}}.
\tag{1}
\]

To avoid confusion between a mode coefficient and a partition diagonal, write

\[
h_m=1-\frac{(1-v^m)^2}{(1-p^m)^2},\qquad
c_m=\frac{1-q^m}{m}h_m.
\tag{2}
\]

Thus \(h_m\) is the quantity called \(a_m\) in the thermal-gauge note. For independent standard circular complex Gaussians, use

\[
u_m=\sqrt{|c_m|}\,\xi_m,\qquad
w_m=\frac{c_m}{\sqrt{|c_m|}}\overline{\xi_m},
\tag{3}
\]

with the usual zero convention. Let \(\mathsf x,\mathsf y\) be the specializations

\[
p_m(\mathsf x)=\frac{mu_m}{1-q^m},\qquad
p_m(\mathsf y)=\frac{mw_m}{1-q^m}.
\tag{4}
\]

The normalized canonical Hall expansion is equation (7) of [the length-wall note](finite-beta-hall-length-wall-30.md). For a column \(\lambda=(1^L)\),

\[
P_{(1^L)}=e_L,\qquad
Q_{(1^L)}=(q;q)_L e_L.
\tag{5}
\]

Define its actual contracted diagonal by

\[
\mathfrak a_L(q)
:=\mathbb E\!\left[
P_{(1^L)}(\mathsf x;q)Q_{(1^L)}(\mathsf y;q)\right].
\tag{6}
\]

Then

\[
\boxed{
\mathfrak a_L(q)=(q;q)_L C_L(\delta),\qquad
\sum_{L\ge0}C_L(\delta)z^L
=H_\delta(z)
:=\exp\!\left(\sum_{m\ge1}
\frac{h_m}{1-q^m}\frac{z^m}{m}\right).
}
\tag{7}
\]

Indeed,

\[
\sum_{L\ge0}e_L(\mathsf x)z^L
=\exp\!\left[\sum_{m\ge1}
\frac{(-1)^{m-1}}m p_m(\mathsf x)z^m\right],
\]

while the Gaussian covariance is

\[
\mathbb E[p_m(\mathsf x)p_n(\mathsf y)]
=\mathbf1_{m=n}\frac{m h_m}{1-q^m}.
\tag{8}
\]

The two elementary-function signs cancel in the contraction, and the joint generating function is \(H_\delta(zw)\). Extracting \(z^Lw^L\) proves (7). Each coefficient uses only modes \(m\le L\), so this derivation requires no exchange of an unrestricted partition sum with Gaussian expectation.

For fixed physical \(N\), the full column sector contains only \(L=0,\ldots,N\). Consequently its contraction is an ordinary finite sum of Gaussian moments, at full coupling. It is a definite algebraic sector of the complete signed source, rather than a positive measure on columns.

## A removable denominator for every mode

Put

\[
\varrho=\frac pv=\zeta^{-2}e^{-\delta/2},
\qquad \varrho^2=q,\qquad
d_m(\delta)=\frac{h_m}{1-q^m}.
\tag{9}
\]

Balancing gives the exact simplification

\[
\boxed{
d_m(\delta)
=\frac{2v^m/(1+\varrho^m)-v^{2m}}
{(1-p^m)^2}.
}
\tag{10}
\]

To derive it, the numerator of \(h_m\) is
\(2v^m-2p^m+p^{2m}-v^{2m}\).
Since \(p^m=\varrho^mv^m\) and \(q^m=\varrho^{2m}\), division by \(1-q^m\) gives (10). In particular the apparent fifth-root denominator has disappeared before a modulus is taken.

For \(0\le\delta\le\beta/4\),

\[
|v|\le e^{-7\beta/8},\qquad
|1+\varrho^m|\ge\sin(\pi/5),\qquad
|1-p^m|\ge1-|p|.
\tag{11}
\]

The middle bound follows by minimizing \(|1+s\zeta^j|\) over \(0\le s\le1\) and the five possible phases. Thus

\[
|d_m(\delta)|\le C e^{-7\beta m/8}.
\tag{12}
\]

For every fixed

\[
1<R<e^{7\beta/8},
\]

the functions \(H_\delta\) are uniformly bounded on \(|z|\le R\). Hence there is \(M_R<\infty\) such that

\[
\boxed{|C_L(\delta)|\le M_RR^{-L}}
\quad
(L\ge0,\ 0\le\delta\le\beta/4).
\tag{13}
\]

This estimate retains all physical Fourier modes and their complex phases inside the coefficients. Only the final coefficient bound is absolute.

At zero regulator, the complete generating function also has a finite product expression. Write

\[
(x;p,p)_\infty=\prod_{j,k\ge0}(1-xp^{j+k}).
\tag{14}
\]

Since \(\varrho_0^5=1\),

\[
\frac2{1+\varrho_0^m}
=\sum_{a=0}^4(-1)^a\varrho_0^{am}.
\]

Substitution in (10) gives

\[
d_m(0)=
\frac{(p\zeta^2)^m+(p\zeta^3)^m+(p\zeta^4)^m
-p^m-(p\zeta)^m-(p^2\zeta^4)^m}
{(1-p^m)^2},
\tag{15}
\]

and therefore

\[
\boxed{
H_0(z)=
\frac{(pz;p,p)_\infty(p\zeta z;p,p)_\infty
(p^2\zeta^4z;p,p)_\infty}
{(p\zeta^2z;p,p)_\infty
(p\zeta^3z;p,p)_\infty
(p\zeta^4z;p,p)_\infty}.
}
\tag{16}
\]

In particular, on the neutral modes,
\(d_{5j}(0)=p^{5j}/(1-p^{5j})\).
Their finite value is compatible with \(c_{5j}=O(\delta^2)\): the two source specializations in (4) contain the corresponding thermal denominators.

## Nonneutral regeneration of the multiplicity block

Retain only the first Gaussian mode, with its physical \(h_1\), and set all other source coefficients to zero. Equation (7) becomes

\[
\boxed{
\mathfrak a_L^{[1]}(q)
=(q;q)_L\,
\frac{[h_1/(1-q)]^L}{L!}.
}
\tag{17}
\]

For each fixed \(k\ge1\), radial approach to the fifth root gives

\[
(q;q)_{5k}
=(25\delta)^k k!\,[1+O_k(\delta)].
\tag{18}
\]

Each complete block contributes its one resonant factor \(5j\delta\), multiplied by
\(\prod_{a=1}^4(1-\zeta^a)=5\).
Thus

\[
\boxed{
\mathfrak a_{5k}^{[1]}(q)
=(25\delta)^k k!\,
\frac{d_1(0)^{5k}}{(5k)!}
+O_k(\delta^{k+1}).
}
\tag{19}
\]

In particular,

\[
\boxed{
\mathfrak a_5^{[1]}(q)
=\frac5{24}\,\delta\,d_1(0)^5+O(\delta^2),
\qquad d_1(0)\ne0.
}
\tag{20}
\]

Nonvanishing follows directly from
\[
h_1(0)=\frac{(v_0-p)(2-v_0-p)}{(1-p)^2}:
\]
\(v_0\ne p\), and \(|v_0+p|<2\). This is an explicit order-\(\delta\) contribution to a five-repeated-part column generated entirely by a nonneutral mode. No neutral Gaussian mode is present in (17)--(20).

The [existing root-factorization theorem](hl-root.md) gives the exact LLT diagonal factorization at \(\delta=0\), and the lower bound
\(\operatorname{ord}_\delta a_\lambda\ge B_5(\lambda)\) along the physical path. Equations (19)--(20) do not contradict it: they attain that order for \(\lambda=(1^{5k})\) without any neutral-mode source. Thus the repeated-part quotient cannot be identified, at positive regulator or in its derivatives, with a sector generated exclusively by neutral Fourier modes. This is a decomposition by part multiplicity, not the usual rim-hook core decomposition.

With all physical modes retained, (7) instead gives

\[
\mathfrak a_5(q)=25\delta\,C_5(0)+O(\delta^2),
\tag{21}
\]

where the exact coefficient is

\[
\begin{aligned}
C_5(0)={}&
\frac{d_1^5}{120}
+\frac{d_1^3d_2}{12}
+\frac{d_1d_2^2}{8}
+\frac{d_1^2d_3}{6}
+\frac{d_2d_3}{6}
+\frac{d_1d_4}{4}
+\frac{d_5}{5},
\qquad d_m=d_m(0).
\end{aligned}
\tag{22}
\]

The term \(d_5/5\) is the neutral contraction; every other displayed term is nonneutral. For numerical orientation, direct 70-digit evaluation gives
\[
C_5(0)\approx-0.08854043089445-1.22845279896750\,i,
\]
\[
C_5(0)-d_5(0)/5
\approx-0.08513502199895-1.22845279896750\,i.
\]
These numerical values are diagnostic; the nonneutral counterexample is the exact nonzero term (20).

## Full canonical column sum

Set \(N=5n\) and retain the original regulator \(\delta_N=\beta/N^2\). Define the finite, fully contracted column contribution

\[
\mathcal C_N
=\sum_{L=0}^N
D_N(L;q_N)(q_N;q_N)_L C_L(\delta_N),
\qquad
D_N(L;q)=\frac{(q;q)_N}{(q;q)_{N-L}}.
\tag{23}
\]

Then

\[
\boxed{
\mathcal C_N
=1+\frac{\beta}{N}
\sum_{L=1}^4
\left[\prod_{j=1}^L(1-\zeta^j)\right]
\left[\prod_{j=1}^{L-1}(1-\zeta^{-j})\right]
C_L(0)
+O(N^{-2}).
}
\tag{24}
\]

In particular \(\mathcal C_N=1+O(N^{-1})\), with zero quadratic pressure and a nonzero limit. The error estimate covers all column lengths up to \(N\), not only fixed lengths.

For the uniform tail, write \(L=5k+d\), with \(0\le d\le4\). There are \(k\) resonant factors in \((q;q)_L\), and \(k+\mathbf1_{d>0}\) in \(D_N(L;q)\). Using \(1-e^{-x}\le x\), the remaining factors bounded by two, and \(\delta=\beta/N^2\), gives for \(k\ge1\)

\[
\begin{aligned}
|(q;q)_{5k+d}|
&\le 2^d(80\delta)^k k!,\\
|D_N(5k+d;q)|
&\le 2^d\left(\frac{16\beta}{N}\right)^k
\left(\frac{\beta}{2N}\right)^{\mathbf1_{d>0}}.
\end{aligned}
\tag{25}
\]

The second estimate can also be obtained by assigning a factor \(\beta/N\) to each resonant entry and a factor two to every other entry. Combining (13) and (25) bounds the summand by

\[
M_R\left(\frac{1280\beta^2}{R^5N^3}\right)^k k!\,
\left(\frac4R\right)^d
\left(\frac{\beta}{2N}\right)^{\mathbf1_{d>0}}.
\tag{26}
\]

Since \(k\le N/5\), the sum with \(k\ge1\) is \(O(N^{-3})\), and the part with \(k\ge2\) is \(O(N^{-6})\). For example, for \(k\ge2\), use
\(k!\le2(N/5)^{k-2}\) and sum a geometric series. The four terms \(L=1,\ldots,4\) have the expansion displayed in (24), because

\[
D_N(L;q_N)=
\frac{\beta}{N}\prod_{j=1}^{L-1}(1-\zeta^{-j})
[1+O(N^{-1})],
\tag{27}
\]

and \((q_N;q_N)_L C_L(\delta_N)\) differs from its zero-regulator value by \(O(N^{-2})\).

The repeated-part quotient subfamily itself has a sharper signed formula:

\[
\mathcal C_N^{(5)}
:=\sum_{k=0}^{n}
D_N(5k;q_N)(q_N;q_N)_{5k}C_{5k}(\delta_N).
\tag{28}
\]

The \(k=1\) term uses
\[
(q_N;q_N)_5=\frac{25\beta}{N^2}[1+O(N^{-2})],
\qquad
D_N(5;q_N)=\frac{5\beta}{N}[1+O(N^{-1})].
\]
Together with the \(k\ge2\) estimate above, this proves

\[
\boxed{
\mathcal C_N^{(5)}
=1+\frac{125\beta^2 C_5(0)}{N^3}+O(N^{-4}).
}
\tag{29}
\]

For first-mode source alone, replace \(C_5(0)\) by \(d_1(0)^5/120\). Its nonvacuum leading term is therefore the explicit nonzero complex number
\[
\frac{25\beta^2}{24N^3}\,d_1(0)^5.
\tag{30}
\]

The full family containing at least one fivefold multiplicity block consists of every column with \(L\ge5\), including lengths not divisible by five. The \(k=1,d\ge1\) terms in (26) cost \(O(N^{-4})\), so the same leading term survives after adding these remainders:

\[
\boxed{
\sum_{L=5}^{N}D_N(L;q_N)(q_N;q_N)_LC_L(\delta_N)
=\frac{125\beta^2C_5(0)}{N^3}+O(N^{-4}),
\qquad 5\mid N.
}
\tag{31}
\]

The column estimate also covers every rank residue. If \(N\equiv r\pmod5\), with \(0\le r\le4\), define
\[
B_j=\prod_{a=1}^j(1-\zeta^a),\qquad B_0=1.
\]
Then
\[
\boxed{
\mathcal C_N
=\sum_{L=0}^{r}\frac{B_rB_L}{B_{r-L}}C_L(0)
+O(N^{-1}).
}
\tag{32}
\]
Indeed \(D_N(L;q_N)\to B_r/B_{r-L}\) for \(L\le r\), while the other fixed lengths \(L\le4\) have at least one resonant wall factor and cost \(O(N^{-1})\). For \(L=5k+d\), the number of resonant wall factors is now \(k+\mathbf1_{d>r}\). Replacing the last indicator in (25)--(26) accordingly leaves the entire \(k\ge1\) tail \(O(N^{-3})\). Thus the full column sector is uniformly \(O(1)\) on all five rank classes. Formula (32) does not require its finite limiting constant to be nonzero.

## A growing-width exclusion

The same removable denominator in (10) yields a bound for more than columns. For an arbitrary partition, define the complete Gaussian contraction

\[
\mathfrak a_\lambda(q)
=\mathbb E\!\left[P_\lambda(\mathsf x;q)Q_\lambda(\mathsf y;q)\right],
\qquad
P_\lambda=\sum_{\sigma\vdash D}c_{\lambda\sigma}(q)p_\sigma,
\qquad D=|\lambda|.
\]

Independence of the Gaussian modes and (8) give the exact finite-degree identity

\[
\boxed{
\mathfrak a_\lambda(q)
=b_\lambda(q)\sum_{\sigma\vdash D}
z_\sigma c_{\lambda\sigma}(q)^2
\prod_{j=1}^{\ell(\sigma)}d_{\sigma_j}(\delta).
}
\tag{33}
\]

The square is algebraic, with no complex conjugation. Every physical mode that can contribute in degree \(D\) is retained.

Here is a uniform bound on the coefficient appearing in (33). Use the standard Hall–Littlewood tableau formula, as in [Macdonald, equation (1.2)](https://www.mat.univie.ac.at/~slc/s/s28macdonald.pdf). For a horizontal strip \(\nu/\mu\), its branching weight is
\[
\psi_{\nu/\mu}(q)
=\prod_{\substack{i\ge1:\ \nu'_i=\mu'_i\\
\nu'_{i+1}=\mu'_{i+1}+1}}
(1-q^{m_i(\mu)}).
\]
Each factor can be assigned to the distinct added box in column \(i+1\). Hence a tableau of \(D\) boxes has at most \(D\) factors, and its weight has modulus at most \(2^D\) when \(|q|\le1\). With entries in \(\{1,\ldots,D\}\), there are at most \(D^D\) fillings before imposing the tableau inequalities. Every degree-\(D\) monomial symmetric function occurs already in these \(D\) variables. It follows that the sum of the absolute monomial-basis coefficients of \(P_\lambda\) is at most \(2^D D^D\).

For a partition \(\mu\) of length \(l\), set-partition inclusion–exclusion expresses \(m_\mu\) in the power sums. Its coefficient sum is bounded by
\[
\frac{1}{\prod_jm_j(\mu)!}
\sum_{\pi\in\Pi_l}\prod_{B\in\pi}(|B|-1)!
\le l!\le D!.
\]
The sum is \(l!\), because a set partition equipped with one cyclic order on every block specifies a permutation. Therefore

\[
\sum_{\sigma\vdash D}|c_{\lambda\sigma}(q)|
\le 2^D D^D D!,
\qquad |q|\le1.
\tag{34}
\]

By (12), choose a fixed \(C_0\ge1\) such that \(|d_m(\delta)|\le C_0\) for every mode and every \(0\le\delta\le\beta/4\). Also \(|b_\lambda(q)|\le2^D\) and \(z_\sigma\le D!\). Equations (33)--(34) prove

\[
\boxed{
|\mathfrak a_\lambda(q)|
\le (8C_0)^D D^{2D}(D!)^3.
}
\tag{35}
\]

The Hall wall satisfies \(|D_N(\ell(\lambda);q)|\le2^{\ell(\lambda)}\le2^D\), and the number of partitions of \(D\ge1\) is at most \(2^{D-1}\). Summing (35) through a degree cutoff \(D_*\) consequently gives, with a fixed constant \(C_1\),

\[
\boxed{
\sum_{\substack{|\lambda|\le D_*\\\ell(\lambda)\le N}}
\left|D_N(\ell(\lambda);q_N)\mathfrak a_\lambda(q_N)\right|
\le
\exp\!\left[5D_*\log(D_*+1)+C_1D_*\right].
}
\tag{36}
\]

The bound is uniform in the physical rank and uses no phase positivity or root-jet truncation. It concerns a finite homogeneous sum, so it does not exchange Gaussian expectation with an unrestricted physical partition series.

If \(\lambda_1\le J_N\) and \(\ell(\lambda)\le N\), then \(|\lambda|\le NJ_N\). Thus (36) gives the immediate growing-width conclusion

\[
\boxed{
J_N=o\!\left(\frac{N}{\log N}\right)
\quad\Longrightarrow\quad
\limsup_{N\to\infty}\frac1{N^2}
\log\left|
\sum_{\substack{\lambda_1\le J_N\\\ell(\lambda)\le N}}
D_N(\ell(\lambda);q_N)\mathfrak a_\lambda(q_N)
\right|\le0.
}
\tag{37}
\]

This includes every fixed width and allows height proportional to \(N\), hence a macroscopic number of repeated-five blocks. More generally, the same conclusion holds for any partition region with total size at most \(D_N^*=o(N^2/\log N)\). These are bounds for the indicated complete contracted sectors; they do not estimate the unrestricted complement.

## Scope

The fivefold multiplicity block is regenerated by nonneutral contractions, so small neutral coefficients do not permit its deletion before resummation. Equations (23)--(32) perform that resummation for every column at the actual coupling and regulator, including lengths proportional to rank. The column sector has zero quadratic pressure along \(5\mid N\), and a nonpositive upper quadratic rate in every rank class. Its repeated-part subfamily has the stated signed polynomial correction. Equation (37) also excludes positive quadratic pressure throughout the whole growing-width region specified there.

The original scalar canonical coefficient and the original \(SU(N)\) prefactor remain outside this normalized source sector; they have not been recomputed at a reduced rank. Nothing here treats the column sum as a separate positive gauge current or bounds the complementary partitions. A pressure theorem still needs a signed estimate over partitions whose widths as well as lengths grow with rank, or another complete resummation that retains them.
