# Uniform source action for a cyclic packet

Date: 2026-10-22. The complete gamma source of every cyclic subgroup

$$
H_{k,s}=\left\langle \frac{\tau+s}{k}\right\rangle
\subset E_\tau,
\qquad s\in\mathbb Z/k\mathbb Z,
\qquad N=3k,
$$

has an exact scalar normalization, including its complex phase, and a quadratic modulus estimate uniform in both labels. The correct asymptotic label is a shortest vector in the annihilator lattice, rather than the possibly growing representative \(s\). This detects the additional cusps at \(s\) proportional to \(k\).

The new deductions below await independent review. They concern the uncontracted physical source. The transverse determinant and the resolved physical trace remain separate factors.

## Statement

Keep the actual benchmark parameters

$$
\begin{gathered}
\beta=\frac{\pi}{\sqrt{15}},\qquad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
y=\operatorname{Im}\tau,\qquad
p=e^{2\pi i\tau},\\
\delta=\frac{\beta}{9k^2},\qquad
a=e^{-4\pi i/5-\delta/2},\qquad
t=a^2,\qquad v=p/a,\\
q_s=e^{2\pi i(\tau+s)/k},\qquad
q_s^{1/2}=e^{\pi i(\tau+s)/k}.
\end{gathered}
\tag{1}
$$

Define the lattice

$$
\mathscr L_{k,s}
=\{m\tau+r:m,r\in\mathbb Z,\ r\equiv ms\pmod k\}.
\tag{2}
$$

Its covolume is \(ky\). Choose a shortest nonzero vector

$$
w=m\tau+r,\qquad m>0,
\qquad R=|w|^2,\qquad x=\operatorname{Re}w=r-m/10.
\tag{3}
$$

The sign can always be chosen this way: a shortest vector has \(m\ne0\). It is primitive as an element of \(\mathscr L_{k,s}\), so

$$
\gcd\!\left(m,\frac{ms-r}{k}\right)=1.
\tag{4}
$$

Let \(K_{k,s}\) be the exact complete-source scalar in (10) below. Then

$$
\boxed{
\log|K_{k,s}|=(3k)^2\mathcal A_{m,r}+O(k\log k),
}
\tag{5}
$$

where the implicit constant is independent of \(s\), of the shortest-vector choice, and of \(k\). The explicit rate is

$$
\boxed{
\mathcal A_{m,r}=
\begin{cases}
-\dfrac{\beta(40R+x)}{1125R^2},&m\equiv1\pmod5,\\[6pt]
-\dfrac{7\beta(5R-x)}{1125R^2},&m\equiv2\pmod5,\\[6pt]
-\dfrac{7\beta(5R+x)}{1125R^2},&m\equiv3\pmod5,\\[6pt]
-\dfrac{\beta(40R-x)}{1125R^2},&m\equiv4\pmod5,\\[6pt]
0,&5\mid m.
\end{cases}
}
\tag{6}
$$

Every nonzero rate in (6) is strictly negative. Thus the uncontracted source satisfies the uniform upper bound

$$
\log|K_{k,s}|\le O(k\log k).
\tag{7}
$$

This includes the \(5\mid m\) cusp. It does not assert that a Jacobian inverse or a grouped trace has the same bound.

## Exact scalar and phase

Let \(W\) be the complete physical pair source

$$
W(z)=
\frac{\Gamma(tz;p,p)\Gamma(t/z;p,p)
\Gamma(vz;p,p)^2\Gamma(v/z;p,p)^2}
{\Gamma(z;p,p)\Gamma(1/z;p,p)}.
$$

Write \(W_q\) for the same expression with nomes \((q_s,q_s)\) and flavors \(t,q_s/a,q_s/a\), and put

$$
H_q(z)=\frac{\theta(z;q_s)\theta(z^{-1};q_s)}
{\theta(tz;q_s)\theta(t/z;q_s)},
\qquad
U_{k,s}=\prod_{j=1}^{k-1}W(q_s^j)^{k-j},
\tag{8}
$$
$$
\begin{aligned}
C_q&=\frac14W_q(-1)W_q(q_s^{1/2})W_q(-q_s^{1/2}),\\
D_q&=\frac14H_q(-1)H_q(q_s^{1/2})H_q(-q_s^{1/2}).
\end{aligned}
\tag{9}
$$

The fusion identity in [the slope-one gamma-source calculation](finite-beta-slope-one-gamma-source.md) uses only \(q_s^k=p\). It therefore gives, for every actual \(s\),

$$
\boxed{
\mathcal W_{3k}|_C
=K_{k,s}\left[\frac{(\lambda+1)^2}{\lambda}\right]^k,
\qquad
K_{k,s}=U_{k,s}^{\,3}t^{-3k(k-1)}C_qD_q^{\,k-1}.
}
\tag{10}
$$

Equations (1), (8), and (9) fix the complex number, rather than just its modulus or a square root. The evaluation at \(\lambda=1\) uses the three packet centers

$$
(1,q_s^{1/2},-q_s^{1/2}),
\qquad
K_{k,s}=4^{-k}\mathcal W_{3k}(1).
\tag{11}
$$

Replacing \(s\) by \(s+k\) fixes \(q_s\) and interchanges the two square-root centers. Hence \(K_{k,s+k}=K_{k,s}\) exactly, including phase.

## Periodic completion of the physical kernel

For an additive variable \(u\), define

$$
f_\delta(u)=\log|W(e^{2\pi iu})|,
\qquad
g_\delta(u)=\log|R(e^{2\pi iu})|,
\qquad R(z)=W(pz)/W(z).
\tag{12}
$$

Balance gives an elliptic multiplier \(R\), with

$$
f_\delta(u+\tau)=f_\delta(u)+g_\delta(u),\qquad
g_\delta(-u)=-g_\delta(u).
$$

Consequently the real kernel

$$
\boxed{
\Phi_\delta(u)
=f_\delta(u)-\frac{\operatorname{Im}u}{y}\,g_\delta(u)
}
\tag{13}
$$

is even and doubly periodic. It is smooth away from the vector and chiral divisors and has logarithmic singularities with locally smooth coefficients there.

On the packet configuration (11), every individual Bethe multiplier is one. The internal inverse pairs cancel, and the center ratios belong to the three nonidentity half-periods of the quotient curve. Thus

$$
\sum_{j\ne i}g_\delta(u_i-u_j)=0.
$$

The completion leaves the total physical source unchanged:

$$
\begin{aligned}
\sum_{i<j}\frac{\operatorname{Im}(u_i-u_j)}y
g_\delta(u_i-u_j)
&=\sum_i\frac{\operatorname{Im}u_i}y
\sum_{j\ne i}g_\delta(u_i-u_j)=0,\\
\boxed{\log|\mathcal W_{3k}(1)|}
&=\boxed{\sum_{i<j}\Phi_\delta(u_i-u_j)}.
\end{aligned}
\tag{14}
$$

This step retains the full gamma source. It permits the choice of convenient torus representatives without changing its modulus on the actual configuration.

## Fourier coefficient at zero regulator

Write \(u=X+Y\tau\), with \(X,Y\in\mathbb R/\mathbb Z\), and let

$$
\widehat\Phi(n,b)
=\int_0^1\!\int_0^1
\Phi_0(X+Y\tau)e^{-2\pi i(nX+bY)}\,dX\,dY.
\tag{15}
$$

The mean and all \(n=0\) coefficients vanish. For every \((n,b)\ne(0,0)\), set

$$
w_{n,b}=n\tau-b,
\quad
D_n=2-2\cos(2\pi n/5),
\quad
C_n=2\bigl[\sin(2\pi n/5)+2\sin(4\pi n/5)\bigr].
\tag{16}
$$

Then the exact coefficient is

$$
\boxed{
\widehat\Phi(n,b)
=-\frac{y}{2\pi}
\left[
\frac{D_n}{|w_{n,b}|^2}
+\frac{C_n\operatorname{Re}w_{n,b}}
{\pi|w_{n,b}|^4}
\right].
}
\tag{17}
$$

In particular, \(|\widehat\Phi(n,b)|\le C(|w_{n,b}|^{-2}+|w_{n,b}|^{-3})\). Formula (17) includes both the gamma contribution and the theta contribution introduced when its shifted arguments are reduced.

Here is a derivation. Put \(\zeta=e^{2\pi i/5}\) and \(z=e^{2\pi iu}\). At \(\delta=0\), reflection and the gamma shift identity give, up to a unit-modulus constant,

$$
W(z)=
\frac{\Gamma(\zeta z)\Gamma(\zeta^2z)^2}
{\Gamma(\zeta^4z)\Gamma(\zeta^3z)^2}
\frac{\theta(z)^2\theta(\zeta^2z)^2}
{\theta(\zeta^4z)^2\theta(\zeta^3z)^2}.
\tag{18}
$$

All gamma nomes in (18) are \((p,p)\), and all theta nomes are \(p\). For \(0<Y<1\), their absolutely convergent expansions use

$$
c_n=\zeta^n+2\zeta^{2n}-2\zeta^{3n}-\zeta^{4n}=iC_n,
\qquad
d_n=2(1+\zeta^{2n}-\zeta^{4n}-\zeta^{3n}),
\tag{19}
$$

with \(d_n-c_n=D_n\). The multiplier has

$$
g_0(u)
=-\operatorname{Re}\sum_{n\ge1}
\frac{c_n(z^n-p^nz^{-n})}{n(1-p^n)}.
\tag{20}
$$

For \(n>0\), let \(Z=2\pi i(n\tau-b)\), \(\widetilde Z=2\pi i(n\bar\tau-b)\). Integrating the coefficient of \(e^{2\pi inX}\) in \(f_0-Yg_0\) over \(Y\) gives

$$
\widehat\Phi(n,b)
=\frac1{2n}
\left[
(d_n-c_n)\left(\frac1Z-\frac1{\widetilde Z}\right)
+c_n\left(\frac1{Z^2}-\frac1{\widetilde Z^2}\right)
\right].
\tag{21}
$$

The identities

$$
\frac1Z-\frac1{\widetilde Z}
=-\frac{ny}{\pi|w_{n,b}|^2},
\qquad
\frac1{Z^2}-\frac1{\widetilde Z^2}
=\frac{i\,ny\operatorname{Re}w_{n,b}}
{\pi^2|w_{n,b}|^4}
$$

prove (17). Evenness gives the negative-frequency coefficients. The horizontal mean vanishes directly in the same expansions; equivalently it follows from Jensen's formula for the paired gamma factors. The logarithmic boundary singularities are integrable, so these strip integrations also determine the torus Fourier coefficients.

## Packet character

At (11), the additive particle set is the union of three disjoint cosets

$$
P=H_{k,s}\ \cup\ \left(\frac{\tau+s}{2k}+H_{k,s}\right)
\ \cup\ \left(\frac12+\frac{\tau+s}{2k}+H_{k,s}\right).
\tag{22}
$$

Let \(\mu_P\) be its probability measure. The character \((n,b)\) has zero average unless

$$
ns+b=k\ell,\qquad \ell\in\mathbb Z.
$$

For such a character,

$$
\widehat\mu_P(n,b)
=\frac{1+(-1)^\ell+(-1)^{n+\ell}}3,
\qquad
|\widehat\mu_P(n,b)|^2
=\begin{cases}
1,&n,\ell\text{ both even},\\
1/9,&\text{otherwise}.
\end{cases}
\tag{23}
$$

These are precisely the frequencies corresponding to (2), with \((n,b)=(m,-r)\). Along any primitive lattice vector, (4) implies that at least one of \(m\) and \(\ell\) is odd. Consequently the squared character on its \(j\)-th multiple is exactly

$$
\omega_j=
\begin{cases}1/9,&j\text{ odd},\\1,&j\text{ even}.
\end{cases}
\tag{24}
$$

This parity statement covers all cusps; no parity choice of \(s\) or \(k\) has been suppressed.

## Uniform sampling estimate

Every difference of points in (22) belongs to \(2^{-1}H_{k,s}\). In fundamental coordinates, its \(Y\) coordinate is an integer multiple of \(1/(2k)\). If that coordinate is zero, its horizontal coordinate is either \(0\) or \(1/2\). The zero-regulator chiral divisors are the four points \(j/5\), \(1\le j\le4\). Therefore every sampled difference is at distance at least \(c/k\) from each chiral divisor, uniformly in \(s\). Every nonzero difference is also at distance at least \(c/k\) from the vector divisor.

The physical displacement of a chiral divisor is \(O(\delta)=O(k^{-2})\). Local logarithmic expansions thus give, on every sampled nonzero difference,

$$
|\Phi_\delta-\Phi_0|
\le C\delta\bigl(1+k+\log k\bigr)
\le C/k.
\tag{25}
$$

The total regulator correction in (14) is \(O(k)\). This is a uniform estimate; it also applies when \(5\mid m\) in the reduced cusp label.

Smooth \(\Phi_0\) by the flat-torus heat kernel with Fourier multiplier

$$
e^{-\epsilon^2|w_{n,b}|^2},\qquad \epsilon=k^{-3},
$$

and denote the result by \(\Phi_\epsilon\). At the sampled nonzero differences, local second-derivative bounds and the Gaussian tail give \(\Phi_\epsilon-\Phi_0=O(\epsilon^2k^2)\). At the omitted diagonal, \(\Phi_\epsilon(0)=O(\log k)\). Fourier inversion is now absolutely convergent, and (14) becomes

$$
\boxed{
\log|\mathcal W_{3k}(1)|
=\frac{(3k)^2}{2}
\sum_{\substack{(n,b)\ne(0,0)\\ns+b\equiv0\ ({\rm mod}\ k)}}
|\widehat\mu_P(n,b)|^2\widehat\Phi(n,b)
e^{-\epsilon^2|w_{n,b}|^2}
+O(k\log k).
}
\tag{26}
$$

The error is uniform. In particular, no exchange with an unsmoothed, divergent two-dimensional Fourier sum is being made.

To isolate a shortest lattice line, extend its primitive vector \(w\) to a lattice basis \(w,v\). Replace \(v\) by an integer translate along \(w\) so that its parallel component has modulus at most \(|w|/2\). The perpendicular separation is

$$
d=\frac{ky}{|w|}.
$$

Since \(|v|\ge|w|\), one has \(d\ge\sqrt3|w|/2\), and hence

$$
|w|^2\le\frac{2ky}{\sqrt3},\qquad d^2\ge c k.
\tag{27}
$$

This also proves \(m\ne0\): a nonzero vector with \(m=0\) has length at least \(k\), contradicting (27) at this fixed value of \(y\).

For a nonzero transverse row \(j\), summing the elementary reciprocal-square bound along its parallel lattice coordinate gives

$$
\sum_{i\in\mathbb Z}
\frac1{|iw+jv|^2}
\le C\left(\frac1{|w|d|j|}+\frac1{d^2j^2}\right).
\tag{28}
$$

After multiplication by the heat factor and summation over \(j\ne0\), equations (27)--(28) yield

$$
\sum_{\substack{z\in\mathscr L_{k,s}\\z\notin\mathbb Zw}}
\frac{e^{-\epsilon^2|z|^2}}{|z|^2}
\le C\frac{\log k}{k}.
\tag{29}
$$

The reciprocal-cube term in (17) obeys the same bound because every lattice vector lies in the fixed lattice \(\mathbb Z+\mathbb Z\tau\), whose shortest nonzero length is positive. The character weights are at most one. Thus every frequency outside the chosen shortest line contributes only \(O(k\log k)\) to (26).

On the remaining line, removing the heat multiplier changes the normalized sum by \(O(\epsilon/|w|)\). Equations (23)--(26) consequently prove the uniform reduction

$$
\frac1{(3k)^2}\log|\mathcal W_{3k}(1)|
=\sum_{j\ge1}\omega_j\widehat\Phi(jm,-jr)
+O\!\left(\frac{\log k}{k}\right).
\tag{30}
$$

This is the source of the uniformity in (5).

## Closed cusp action

Let \(u=\{m/5\}\), \(v_0=\{2m/5\}\), and let \(B_3(z)=z^3-3z^2/2+z/2\). The standard Fourier sums give

$$
\begin{aligned}
\sum_{j\ge1}\frac{D_{jm}}{j^2}
&=2\pi^2u(1-u),\\
\sum_{j\ge1}\frac{C_{jm}}{j^3}
&=\frac{4\pi^3}{3}\bigl[B_3(u)+2B_3(v_0)\bigr].
\end{aligned}
\tag{31}
$$

Without the packet weights, the corresponding line energy is

$$
\mathcal S^{\rm raw}_{m,r}
=-\pi y\left[
\frac{u(1-u)}R
+\frac{2x\,[B_3(u)+2B_3(v_0)]}{3R^2}
\right].
\tag{32}
$$

For \(5\nmid m\), this is exactly \(\operatorname{Re}\mathcal S_{m,r}\) in [the fixed standard-sector cubic formula](finite-beta-basic-bethe-sector.md). Here (32) was obtained from the source itself and does not require an isolated residue or a nonvanishing standard-sector Jacobian. It also defines the zero value when \(5\mid m\).

Separating the even multiples in (24) gives

$$
\boxed{
\sum_{j\ge1}\omega_j\widehat\Phi(jm,-jr)
=\frac19\mathcal S^{\rm raw}_{m,r}
+\frac89\mathcal S^{\rm raw}_{2m,2r}
=\mathcal A_{m,r}.
}
\tag{33}
$$

Substitution of the five fractions into (31) gives precisely (6). Finally, (11) changes the logarithm by only \(-k\log4\), proving (5).

The negativity in (6) is elementary. For classes \(1,4\),

$$
40R\pm x\ge40m^2y^2-1/160>0.
$$

For classes \(2,3\), where \(m\ge2\),

$$
5R\pm x\ge5m^2y^2-1/20>0.
$$

No claim about the sign of the complex scalar follows from these modulus rates.

## Height and growing slope

The reduced modular height of the quotient lattice is

$$
\mathfrak h_{k,s}=\frac{ky}{|w|^2}.
\tag{34}
$$

Indeed, writing \(a_0=(ms-r)/k\), the primitive lower row \((m,-a_0)\) of a modular transformation sends the quotient modulus \((\tau+s)/k\) to a modulus with imaginary part (34). Reducing the other basis vector changes its real part by an integer and does not alter this height.

The uniform consequence of (5)--(6) is

$$
\left|\frac1{(3k)^2}\log|K_{k,s}|\right|
\le\frac{C}{|w|^2}+C\frac{\log k}{k}
=\frac{C\mathfrak h_{k,s}}k+C\frac{\log k}{k}.
\tag{35}
$$

Thus every sequence whose shortest-vector length tends to infinity, equivalently \(\mathfrak h_{k,s}=o(k)\), has zero quadratic source rate. A nonzero limiting source action can persist only near a cusp with bounded \((m,r)\). Formula (6) identifies its rate, including the zero source action of the five-torsion wall.

For fixed \(s\), the shortest vector is eventually \(\tau+s\), giving

$$
\mathcal A_{1,s}
=-\beta\left[
\frac8{225|\tau+s|^2}
+\frac{s-1/10}{1125|\tau+s|^4}
\right].
\tag{36}
$$

At \(s=1\), this is \(-1019\beta/23064\), reproducing the earlier source calculation. The fixed-\(s\) expression (36) alone is not uniform for arbitrary representatives of \(s\).

For example, along even \(k\) with \(s=k/2\), the shortest vector is eventually \(2\tau\), and (6) gives

$$
\mathcal A_{2,0}=-\frac{77}{192}\beta.
\tag{37}
$$

Substituting \(s=k/2\) into the fixed-label expression (36) would instead tend to zero. Along \(5\mid k\), \(s=k/5\), the shortest vector is eventually \(5\tau\), and (6) gives zero quadratic source action. These are actual cyclic subgroups with growing representatives; the source estimate has not replaced them by a fixed direction.

The exact formula (10) retains the phase needed by any subsequent signed grouping. Equations (5)--(7) and (35) control its modulus uniformly, but they do not replace the transverse determinant, the target-change unit, the source jets, or the physical period descent needed for the complete Bethe current.
