# Finite winding transform for unequal flavor

Date: 2026-10-28. Seventh analytic batch. Status: exact uniform winding truncation and an evaluated obstruction to a fixed-jet asymptotic, awaiting independent review. The entry and current report were reread in full. No new signed multiplicity lower bound, equality region, or counterexample is established. No numerical study, report edit, or commit was performed.

For a flavor partition with an arbitrarily long first row, the complete physical multiplicity has an exact finite Toeplitz-minor representation whose winding range depends only on the effective determinant depth and second Dynkin label once the first Dynkin label is sufficiently large. All physical derivative modes and signs remain in its entries.

The symbol itself has a nonuniform large-rank limit. At the strict physical radii \(p=q=1/4\), an explicitly evaluated Fourier entry differs exponentially from every fixed-order pole-jet approximation. This identifies a real obstruction to importing a fixed-symbol or fixed-jet large-first-row estimate. The example is at the central gauge point and is not a gauge-integrated multiplicity estimate.

## Complete physical symbol

Let

\[
\chi_m(U)=\operatorname{Tr}U^m\operatorname{Tr}U^{-m}-1,
\qquad U\in SU(N),\qquad pq=x_1x_2x_3.
\tag{1}
\]

The original complete letter decomposes exactly as

\[
f_m=-\frac{p^m}{1-p^m}-\frac{q^m}{1-q^m}
+\frac{\sum_i x_i^m-(pq)^m\sum_i x_i^{-m}}
{(1-p^m)(1-q^m)}.
\tag{2}
\]

Define

\[
V_U(p,q)=\exp\left[-\sum_{m\ge1}\frac{\chi_m(U)}m
\left(\frac{p^m}{1-p^m}+\frac{q^m}{1-q^m}\right)\right],
\]

\[
\Phi_U(z;p,q)=\exp\left[
\sum_{m\ge1}\frac{\chi_m(U)}{m(1-p^m)(1-q^m)}
\left(z^m-(pq)^mz^{-m}\right)\right]
=\sum_{j\in\mathbb Z}f_{U,j}(p,q)z^j.
\tag{3}
\]

Then the exact original index is

\[
\mathcal I_N(x_1,x_2,x_3,p)
=\int_{SU(N)}V_U(p,q)\prod_{i=1}^3\Phi_U(x_i;p,q)\,dU.
\tag{4}
\]

The scalar Laurent expansion in (3) is valid on \(|pq|<|z|<1\). It also defines a coefficientwise formal expansion in \(p,q\). The \(-1\) in (1) is retained in both factors, so (4) has the complete SU subtraction.

For a useful coefficient formula, introduce the virtual alphabet \(\mathcal A_U\) by

\[
p_m[\mathcal A_U]=\frac{\chi_m(U)}{(1-p^m)(1-q^m)}.
\]

The complete and elementary symmetric-function generating identities give

\[
\boxed{
f_{U,j}
=\sum_{h\ge\max(0,-j)}
(-pq)^h e_h[\mathcal A_U]h_{j+h}[\mathcal A_U],
\qquad
f_{U,j}\in(pq)^{[-j]_+}\mathbb C[[p,q]].
}
\tag{5}
\]

The signed factor \((-pq)^h\), both angular denominator series, and every adjoint mode are present. Formula (5) is used for valuation, not as an unsigned lower estimate.

## Exact physical multiplicity

Write

\[
\tau=(r+s,s,0),\qquad
\lambda=\tau+c(1,1,1),\qquad r,s,c\ge0,
\]

and let \(m_N(\lambda,v)\) be the original signed flavor multiplicity at spin difference \(v\). Define the gauge-averaged minor

\[
A_{N;\tau,k}(p,q)
=\int_{SU(N)}V_U(p,q)
\det\left[f_{U,\,\tau_i-i+j+k}(p,q)\right]_{i,j=1}^3\,dU.
\tag{6}
\]

The Laurent version of the character-integral identity for Toeplitz minors gives

\[
\boxed{
\sum_{c,v}m_N(\tau+c\mathbf1,v)p^{c+v}q^c
=\sum_{k\in\mathbb Z}(pq)^k A_{N;\tau,k}(p,q).
}
\tag{7}
\]

Here the left sum has \(c\ge0\), \(c+v\ge0\). A direct proof is to expand \(\prod_i\Phi_U(x_i)\) in Laurent \(U(3)\) characters. Its coefficient at the dominant integer weight \(\tau+k\mathbf1\) is the determinant in (6), by the Weyl alternant and Andréief identity. On imposing \(x_1x_2x_3=pq\), this character becomes \((pq)^k s_\tau(x)\). Gauge integration then gives (7). The underlying character-integral identity is [Bump–Diaconis, *Toeplitz Minors*, Theorem 2](https://sites.math.washington.edu/~billey/classes/symmetric.functions/bump.diaconis.pdf#page=10); its finite determinant identity is the only input used here.

The remaining coefficient extraction is essential:

\[
m_N(\lambda,v)
=\sum_k[p^{c+v-k}q^{c-k}]A_{N;\tau,k}(p,q).
\tag{8}
\]

Thus the determinant power and both angular directions have not been replaced by an SU(3) character label alone.

## Uniform finite winding range

Set

\[
d_{\rm fl}=\min(c,c+v).
\tag{9}
\]

If \(d_{\rm fl}<0\), the multiplicity vanishes. Otherwise the complete sum in (8) has the exact range

\[
\boxed{
-s-\min\left(d_{\rm fl},
\left\lfloor\frac{r+d_{\rm fl}}2\right\rfloor\right)
\ \le k\le d_{\rm fl}.
}
\tag{10}
\]

In particular, for \(r\ge d_{\rm fl}\),

\[
\boxed{
-s-d_{\rm fl}\le k\le d_{\rm fl}.
}
\tag{11}
\]

The number of admissible windings is then \(2d_{\rm fl}+s+1\), independent of the first-row length. For \(s=0\), a long-row partition \((r+c,c,c)\) uses only \(-d_{\rm fl}\le k\le d_{\rm fl}\). These are upper bounds on the contributing range; nonzero contributions are not asserted at every allowed winding.

To prove the cutoff, (5) gives a lower \(pq\)-valuation for each determinant term. The rearrangement inequality for the convex function \(u\mapsto[-u]_+\) implies

\[
\min_{\sigma\in S_3}
\sum_{i=1}^3[-(\tau_i-i+\sigma(i)+k)]_+
=\sum_{i=1}^3[-(\tau_i+k)]_+.
\tag{12}
\]

One may verify the rearrangement step by uncrossing two matched ordered rows and columns; convexity makes the uncrossed cost no larger. Denote the right side by \(b_\tau(k)\). Since \(V_U\) has nonnegative \(p,q\) exponents,

\[
(pq)^kA_{N;\tau,k}
\in(pq)^{k+b_\tau(k)}\mathbb C[[p,q]].
\tag{13}
\]

For \(\tau=(r+s,s,0)\), the exponent in (13) is

\[
k+b_\tau(k)=
\begin{cases}
k,&k\ge0,\\
0,&-s\le k\le0,\\
-s-k,&-r-s\le k\le-s,\\
-r-2s-2k,&k\le-r-s.
\end{cases}
\tag{14}
\]

A coefficient at \(p^{c+v}q^c\) therefore requires \(k+b_\tau(k)\le d_{\rm fl}\). Solving the four elementary inequalities yields (10).

This is an exact truncation after the complete physical symbol has been formed. No derivative mode is set to zero. At determinant depth of order \(N^2\), the winding packet can still have order \(N^2\) terms, with signs. A long first row does not turn it into a single winding. For example, near \(\lambda/N^2=(5,3,3)\), \(v=0\), the allowed range is asymptotically \([-5N^2/2,3N^2]\).

## Strict physical symbol-entry asymptotic

The entries in (6) are themselves a growing-rank problem. This can be evaluated explicitly at one gauge point, while retaining all angular modes.

Take

\[
U=I_N,\qquad d=N^2-1,\qquad p=q=t=\frac14.
\tag{15}
\]

Then \(\chi_m=d\) for every \(m\), and

\[
\Phi_{I_N}(z;t,t)=\Gamma(z;t,t)^d,
\]

\[
\log\Gamma(z;p,q)
=\sum_{m\ge1}
\frac{z^m-(pq)^mz^{-m}}{m(1-p^m)(1-q^m)}.
\tag{16}
\]

Define the complete vector-normalized entry

\[
J_{N,L}=V_{I_N}(t,t)[z^L]\Gamma(z;t,t)^d.
\tag{17}
\]

There is a unique \(\rho\in(1/4,2/3)\) solving

\[
2=a(\rho),\qquad
a(\rho)=\sum_{m\ge1}
\frac{\rho^m+t^{2m}\rho^{-m}}{(1-t^m)^2}.
\tag{18}
\]

Indeed, \(a\) strictly increases for \(\rho>t\), and

\[
a(t)=2\sum_{m\ge1}\frac{t^m}{(1-t^m)^2}
\le\frac{2t}{(1-t)^3}=\frac{32}{27}<2.
\]

At \(\rho_0=2/3\), the factor \((1-z)^{-1}\) alone contributes two to \(a\), and the other factors contribute positively, so \(a(\rho_0)>2\).

Put

\[
\mathcal B=\sum_{m\ge1}
\frac{m(\rho^m-t^{2m}\rho^{-m})}{(1-t^m)^2}>0,
\qquad H(z)=(1-z)\Gamma(z;t,t).
\tag{19}
\]

The complete vector factor is \(V_{I_N}=H(1)^{-d}\), because cancellation of the double products gives

\[
H(1)=\frac1{(t;t)_\infty^2}.
\tag{20}
\]

At \(L=2d\), direct one-dimensional steepest descent proves the actual signed asymptotic

\[
\boxed{
J_{N,2d}
=\frac{\exp(d\mathcal P_*)}{\sqrt{2\pi d\mathcal B}}
\left(1+O(d^{-1})\right),
\qquad
\mathcal P_*=
\log\Gamma(\rho;t,t)-2\log\rho-\log H(1).
}
\tag{21}
\]

In particular, this entry is positive for every sufficiently large integer rank. To verify that the expansion has a unique contributing saddle, on \(z=\rho e^{i\theta}\) its real logarithmic difference is

\[
\operatorname{Re}\log\Gamma(\rho e^{i\theta};t,t)
-\log\Gamma(\rho;t,t)
=\sum_{m\ge1}
\frac{\rho^m-t^{2m}\rho^{-m}}{m(1-t^m)^2}
(\cos m\theta-1).
\tag{22}
\]

Every coefficient is positive, and the \(m=1\) term gives a strict gap away from \(\theta=0\). Equation (18) cancels the linear phase at \(L=2d\), and (19) is the positive Gaussian curvature. The absolutely convergent series on a common annulus supplies the Taylor remainder. This proves (21) without replacing the signed coefficient by its modulus.

## Failure of a fixed normal jet

Freezing the analytic pole factor at \(z=1\) would replace the full symbol by \(H(1)^d(1-z)^{-d}\). After the vector factor (20), its coefficient is

\[
\binom{3d-1}{2d},\qquad
\lim_{d\to\infty}\frac1d\log\binom{3d-1}{2d}
=\mathcal P_0:=3\log3-2\log2.
\tag{23}
\]

The actual rate is separated from this value by a fixed positive amount:

\[
\boxed{\mathcal P_*\le\mathcal P_0-2\log(10/9).}
\tag{24}
\]

For the proof, the real saddle value in (21) is at most the Cauchy value at \(\rho_0=2/3\), giving

\[
\mathcal P_*\le\mathcal P_0+
\log H(2/3)-\log H(1).
\]

All factors of \(H(z)\) increase on \(t<z<1\). Keeping only the two denominator factors \((1-tz)^{-1}\), one from each angular direction, therefore gives

\[
\frac{H(1)}{H(2/3)}
\ge\left(\frac{1-(1/4)(2/3)}{1-1/4}\right)^2
=\left(\frac{10}{9}\right)^2,
\]

which proves (24).

Keeping any fixed number of normal jets does not repair the exponent. For fixed \(J\ge0\), expand

\[
H(1-u)^d=H(1)^d\sum_{j\ge0}a_{j,d}u^j.
\]

For each fixed \(j\),

\[
a_{j,d}=\frac{(-\gamma)^j}{j!}d^j+O_j(d^{j-1}),
\qquad \gamma=\frac{H'(1)}{H(1)}>0.
\tag{25}
\]

The vector-normalized coefficient of the truncation through \(u^J\) is

\[
\sum_{j=0}^J a_{j,d}\binom{3d-j-1}{2d}.
\tag{26}
\]

The ratio of the \(j\)-th binomial to the one in (23) tends to \(3^{-j}\). Thus the largest fixed \(j=J\) supplies a nonzero polynomial factor of degree \(J\), and the absolute value of (26) still has rate \(\mathcal P_0\). Equations (21) and (24) show an exponential discrepancy for every fixed \(J\).

This does not rule out retaining the complete growing pole order or a rank-dependent resummation. It rules out a uniform approximation obtained by freezing a fixed number of normal jets while the first row and logarithm of the symbol both grow like \(N^2\). Likewise, the fixed-partition, growing-Toeplitz-size asymptotic in [Bump–Diaconis, introduction and Theorem 6](https://sites.math.washington.edu/~billey/classes/symmetric.functions/bump.diaconis.pdf) does not apply to a fixed \(3\times3\) minor with order-\(N^2\) row shifts and a gauge-dependent growing symbol.

## Scope

The point \(U=I_N\) has Haar measure zero. The entry in (21) is part of the exact symbol underlying (6), but it is neither the gauge-averaged minor nor the completed winding sum. Its positive amplitude therefore gives no lower bound for an original index coefficient or flavor multiplicity. The discrepancy in (24) also gives no upper bound for the full index.

The new uniform statement about the actual multiplicity is the exact cutoff (10), which retains the complete source and the independent fourth-charge extraction. Its surviving finite packet remains a signed sum. At positive macroscopic determinant depth, neither a long first row nor a fixed-jet Toeplitz approximation evaluates that packet. No actual multiplicity asymptotic at a previously uncontrolled unequal or dressed density was obtained in this note.
