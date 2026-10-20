# Compact twist averaging on the physical gauge torus

Date: 2026-10-20. Independent averaging of the Bethe twists on small circles about one gives an exact cutoff formula for the full compact current, and makes every weighted proper-face term vanish at fixed rank. The proof uses the complete physical elliptic-gamma source. Joint absolute integrability is established before interchanging the gauge and twist integrations.

This is a compact-cycle averaging prescription. It agrees with the original current germ near zero twist, but identifying it away from that germ with a single analytically transported branch requires additional residue transport. In particular, the result below does not assign the multiplicity of a localized Bethe component. These deductions await independent review.

## Physical compact representative

Use the physical parameters and notation of [the current-closure note](finite-beta-bethe-current-closure.md):

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
t=e^{2\pi i/5-\delta},\qquad
v=pe^{4\pi i/5+\delta/2},\qquad
\delta=\frac{\beta}{N^2},
$$

$$
W(x)=
\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)},
$$

$$
\mathcal R(x)=
-x\frac{\theta(tx;p)\theta(vx;p)^2}
{\theta(t/x;p)\theta(v/x;p)^2},\qquad
A_i(\mathbf z)=\prod_{j\ne i}\mathcal R(z_i/z_j).
\tag{1}
$$

Let \(d=N-1\), \(z_N=1\), \(\mathcal A=\mathbb T^d\), and

$$
\mathcal W(\mathbf z)=\prod_{i<j}W(z_i/z_j),\qquad
d\mu(\mathbf z)=\prod_{i=1}^d\frac{dz_i}{2\pi i z_i},\qquad
Z=\int_{\mathcal A}\mathcal W\,d\mu.
\tag{2}
$$

The index is \(\mathcal I_1^d Z/N!\). It is enough to work with \(Z\).

At each fixed \(N\ge2\), the original torus has a complex neighborhood on which \(\mathcal W\) is holomorphic and all \(A_i\) are holomorphic units. Indeed, for \(|x|=1\) the moduli of \(t x\), \(t/x\), \(v x\), and \(v/x\) lie strictly between adjacent theta-zero circles. The scalar and doubled-flavor gamma poles also avoid this torus; the vector factors only supply zeros there. Compactness then gives the neighborhood. Put

$$
a_i=A_i^{-1}.
$$

Each \(a_i-1\) is nonzero as a real-analytic function on \(\mathcal A\). For example, fixing every \(z_j=1\) for \(j\ne i\) gives \(A_i=\mathcal R(z_i)^{N-1}\), which is nonconstant.

For parameters where the direct compact integral is defined, write

$$
J_S^{\mathcal A}(\boldsymbol\kappa)=
\int_{\mathcal A}\mathcal W
\frac{\prod_{i\in S}(1-A_i)}
{\prod_{i=1}^d(1-\kappa_iA_i)}\,d\mu.
\tag{3}
$$

Near \(\boldsymbol\kappa=0\), this is precisely the analytic germ in equation (12) of the current-closure note. The superscript in (3) keeps the compact representative distinct from any later analytically transported branch.

## Twist circle and absolute integrability

Fix \(0<s<1\), and use the independent positively oriented twist circles

$$
\kappa_i=1+s e^{i\phi_i},\qquad
\frac{d\phi_i}{2\pi}
=\frac{d\kappa_i}{2\pi i(\kappa_i-1)}.
\tag{4}
$$

Define

$$
H_i=\frac{1-A_i}{1-\kappa_iA_i}
=\frac{a_i-1}{a_i-\kappa_i},
$$

$$
q_i=\kappa_iH_i,\qquad
r_i=\frac{1-\kappa_i}{1-\kappa_iA_i}
=\frac{a_i(1-\kappa_i)}{a_i-\kappa_i}.
\tag{5}
$$

Thus \(q_i+r_i=1\) pointwise off the auxiliary pole. The integrands needed below are \(\mathcal W\prod_i H_i\) and

$$
\mathcal W\prod_{i\in S}q_i\prod_{j\notin S}r_j.
\tag{6}
$$

All these functions are absolutely integrable on the joint compact space \(\mathcal A\times\mathbb T^d_\phi\). Here is a proof that also handles intersections with auxiliary divisors.

For fixed \(i\), put

$$
h_i(\mathbf z)=|a_i(\mathbf z)-1|^2-s^2.
\tag{7}
$$

This real-analytic function is not identically zero. At the configuration \(z_1=\cdots=z_N=1\), equation (1) gives

$$
a_i=(-1)^{N-1},
$$

so \(h_i\) equals either \(-s^2\) or \(4-s^2\), both nonzero for \(0<s<1\). Consequently \(\{h_i=0\}\) has gauge measure zero.

The elementary circular potential estimate gives, for \(\mathbf z\) outside that null set,

$$
\int_0^{2\pi}
\left(1+|H_i|+|q_i|+|r_i|\right)\frac{d\phi_i}{2\pi}
\le C_{N,s}\left(1+\log^-\!|h_i(\mathbf z)|\right).
\tag{8}
$$

Here \(\log^-x=\max(0,-\log x)\). To see the only possible singularity, rotate \(a_i-1\) to the positive real axis and compare

$$
\int_0^{2\pi}\frac{d\phi}
{|a_i-1-se^{i\phi}|}
$$

near \(|a_i-1|=s\) with the integral of
\(\bigl((|a_i-1|-s)^2+c_s\phi^2\bigr)^{-1/2}\).
This has logarithmic growth. Away from that circle the denominator is bounded away from zero. The numerators in (5), the values of \(a_i\), and \(1/|\kappa_i|\) are bounded on the compact domain.

Every finite power of the right-hand logarithm in (8) is integrable on \(\mathcal A\). One elementary justification is the local finite-order property of a nonzero real-analytic function: near each point some directional derivative has finite order and is nonzero. On a sufficiently small chart that derivative stays bounded away from zero. The one-dimensional sublevel estimate on parallel lines, followed by integration in the other coordinates and a finite covering, gives

$$
\mu\{|h_i|<u\}\le C_{N,s}u^{\alpha_{N,s}}
\qquad(0<u<u_{N,s})
\tag{9}
$$

for some \(\alpha_{N,s}>0\). Layer-cake integration then gives
\(\log^-\!|h_i|\in L^k(\mathcal A)\) for every finite \(k\).

The twist variables in (6) are independent. Tonelli first bounds the integral of the absolute product by a product of the one-variable bounds (8); Hölder and (9) make its gauge integral finite. The same argument applies to \(\prod_iH_i\), and \(\mathcal W\) is bounded. This proves joint absolute integrability and therefore Fubini. In particular, the compact gauge integrals exist absolutely for almost every twist phase tuple.

This argument does not assume \(|A_i|=1\), and does not ignore the auxiliary divisors that meet the joint integration domain.

## Exact full-current cutoff

Set

$$
B_i(s)=\{\mathbf z\in\mathcal A:|a_i(\mathbf z)-1|<s\},
\qquad
\chi_i=\mathbf1_{B_i(s)},\qquad
B(s)=\bigcup_{i=1}^d B_i(s).
\tag{10}
$$

For a fixed gauge point with \(|a_i-1|\ne s\), the one-variable residue calculation on the twist circle gives

$$
\boxed{
\langle H_i\rangle_s=1-\chi_i,\qquad
\langle q_i\rangle_s=1-a_i\chi_i,\qquad
\langle r_i\rangle_s=a_i\chi_i.
}
\tag{11}
$$

The brackets mean the normalized average in (4). For \(H_i\), the residue at the center \(\kappa_i=1\) is \(1\), and the residue at \(\kappa_i=a_i\), when enclosed, is \(-1\). For \(q_i\), the corresponding two residues are \(1\) and \(-a_i\). The formula for \(r_i\) follows from \(q_i+r_i=1\). When \(a_i=1\), the same formulas follow directly from (5). Boundary points can be omitted because (7) has a null zero set.

Independence of the circles and Fubini now prove the exact identity

$$
\boxed{
\left\langle J_{[d]}^{\mathcal A}(\boldsymbol\kappa)\right\rangle_s
=\int_{\mathcal A\setminus B(s)}\mathcal W\,d\mu.
}
\tag{12}
$$

Thus the average of the unweighted full current is exactly the original gauge integral with a small Bethe-near set deleted. In particular,

$$
\left|
\left\langle J_{[d]}^{\mathcal A}\right\rangle_s-Z
\right|
\le\int_{B(s)}|\mathcal W|\,d\mu.
\tag{13}
$$

The sets \(B_i(s)\) shrink to \(\{a_i=1\}\), a null set because \(a_i-1\) is nonzero real analytic. Dominated convergence therefore gives

$$
\boxed{
\lim_{s\downarrow0}
\left\langle J_{[d]}^{\mathcal A}\right\rangle_s=Z.
}
\tag{14}
$$

## Exact averaged cap

For each \(S\subseteq[d]\), include its coefficient from the exact twist-and-cap identity:

$$
K_S^{\mathcal A}(\boldsymbol\kappa)=
\left(\prod_{i\in S}\kappa_i\right)
\left(\prod_{j\notin S}(1-\kappa_j)\right)
J_S^{\mathcal A}(\boldsymbol\kappa).
\tag{15}
$$

Its compact integrand is (6). Equation (11) gives

$$
\boxed{
\left\langle K_S^{\mathcal A}\right\rangle_s
=
\int_{\mathcal A}\mathcal W
\prod_{i\in S}(1-a_i\chi_i)
\prod_{j\notin S}a_j\chi_j\,d\mu.
}
\tag{16}
$$

For a proper subset \(S\), this is supported on
\(\bigcap_{j\notin S}B_j(s)\). Moreover, \(|a_j|\le1+s\) on \(B_j(s)\), while \(|1-a_i\chi_i|\le1\) everywhere. Hence

$$
\left|\left\langle K_S^{\mathcal A}\right\rangle_s\right|
\le
(1+s)^{d-|S|}
\int_{\cap_{j\notin S}B_j(s)}|\mathcal W|\,d\mu
\longrightarrow0.
\tag{17}
$$

The proper-face averages are not in general exactly zero at finite \(s\).

There is also a useful bound on their signed sum that avoids a factor \(2^d\). Since \(q_i+r_i=1\),

$$
\sum_{S\subseteq[d]}\left\langle K_S^{\mathcal A}\right\rangle_s=Z.
\tag{18}
$$

The full weighted term has integrand
\(\mathcal W\prod_i(1-a_i\chi_i)\). Outside \(B(s)\) the product is one; inside \(B(s)\) at least one factor has modulus at most \(s\), and every other factor has modulus at most one. Therefore

$$
\boxed{
\left|
\sum_{S\subsetneq[d]}
\left\langle K_S^{\mathcal A}\right\rangle_s
\right|
\le(1+s)\int_{B(s)}|\mathcal W|\,d\mu.
}
\tag{19}
$$

The same expression bounds the difference between the averaged full weighted term and \(Z\). All these results remain valid after multiplying by the physical prefactor \(\mathcal I_1^d/N!\).

[The quantitative extension](finite-beta-quantitative-twist-average.md) uses the actual degree-\(3(N-1)\) theta section in each gauge variable to prove

$$
\mu(B(s))\le C N^4s^{1/[3(N-1)]}.
\tag{20}
$$

Together with a bound on the complete physical pair weight, it makes the normalized errors in (13) and (19) at most \(\exp[-cN^2\log N]\) at \(s=\exp[-L N^3\log(N+1)]\), for fixed \(L>3\) and \(0<c<L/3-1\), once \(N\) is sufficiently large. Thus the compact average can be removed at an explicit balanced rank-dependent scale.

## Continuation boundary

Equations (12) and (16) are exact statements about the direct compact representative and its jointly integrable twist average. Their definition does not require choosing a value on the measure-zero set where a twist pole lies precisely on its integration circle.

They are not, by themselves, a proof that one analytic continuation of every \(J_S\) from \(\boldsymbol\kappa=0\) has the same twist-circle average. When an auxiliary divisor crosses the original gauge cycle, the continuation of that analytic germ carries the corresponding residue transport. Directly evaluating (3) on the fixed torus after the crossing does not automatically include that transported piece. Fubini establishes the compact prescription; it does not erase this distinction.

The result therefore closes the finite-rank cap limit for this specific averaged compact prescription and supplies an explicit target for comparison with the localized Bethe current. It does not yet prove a limit along a single generic twist direction, identify the multiplicity of a continuous branch, or control cancellation between the basic residue and the remaining physical current.
