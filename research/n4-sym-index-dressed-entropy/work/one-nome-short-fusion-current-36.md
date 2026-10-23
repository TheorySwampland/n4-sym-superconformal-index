# A nonzero complete-color exceptional current

At \(N=4\), the complete \(50^3\)-color numerator on the actual common short-strip cycle has a nonzero three-string center-translation current. Each of the three complete projective direction families has a certified nonzero correction. Thus summing every color does not annihilate the exceptional current before a normal cycle is chosen, even when \(3\nmid N\) and no regular continuous Bethe family exists.

The result concerns an exact current, not merely a nonzero leading pole. It does not determine the physical incidence of the direction families or imply that the exceptional contribution to the complete index is nonzero. The total of the three family corrections vanishes, as required by the complete projective residue theorem. Their physical combination, together with the remaining boundary currents, still has to be determined.

## Physical short-strip representative

Keep

\[
L=50,\qquad
\omega=\frac{-5/4+3i\theta/(2\pi)}{51},\qquad
p=e^{2\pi i\omega},\quad q=p^{50},\quad
\zeta=e^{2\pi i/3},\quad \xi=\zeta^2p^{17}.
\tag{1}
\]

The additive chiral parameter is \(\Delta=2/3+17\omega\). Use three free particles and the rank-one Hong–Liu spectator at the anchor zero:

\[
(z_0,z_1,z_2,z_3)
=(s,\ s+2/3+a,\ s+4/3+a+b,\ 0),\qquad c=a+b.
\tag{2}
\]

These are short-strip representatives. Replacing their real shifts by \(\Delta,2\Delta\) changes the color ranges by 17 and 34; those carries cannot be omitted. The common-cycle numerator is exactly

\[
G(s,a,b)=\sum_{m_0,m_1,m_2=0}^{49}
\mathcal Z(z_0-m_0\omega,z_1-m_1\omega,z_2-m_2\omega,0).
\tag{3}
\]

There is no residual SU color constraint in this total anchored integral. Its equivalence to the complete SU integral and the common-cycle color factorization are proved in [the global wall note](one-nome-global-wall-pairing-35.md).

For the certified point, set

\[
\theta=2,\qquad s=\frac3{25}-\frac25\omega.
\tag{4}
\]

All three string centers have imaginary part \(-2\operatorname{Im}\omega/5\), strictly inside the common short strip. The anchor is a regular rank-one spectator. Its distances from the string are away from the additional chiral and Weyl collision divisors.

## Six leading coefficients with every carry retained

For \(k\in\{-49,\ldots,49\}\), define

\[
\nu_a(k)=\left\lfloor\frac{16-k}{50}\right\rfloor,
\qquad
\nu_c(k)=\left\lfloor\frac{16+k}{50}\right\rfloor.
\tag{5}
\]

The three internal pair orders of a color triple are

\[
3\nu_a(m_0-m_1),\qquad
3\nu_a(m_1-m_2),\qquad
3\nu_c(m_0-m_2).
\tag{6}
\]

Their sum is either \(-3\) or zero. The \(-3\) colors produce six cleared sextics, rather than the three sextics that suffice in the unshifted \(\Delta,2\Delta\) chart:

| Orders divided by three | Cleared sextic | Number of colors |
| --- | --- | --- |
| \((1,-1,-1)\) | \(a^6\) | 816 |
| \((-1,1,-1)\) | \(b^6\) | 816 |
| \((-1,-1,1)\) | \(c^6\) | 816 |
| \((0,0,-1)\) | \(a^3b^3\) | 20,434 |
| \((0,-1,0)\) | \(a^3c^3\) | 20,434 |
| \((-1,0,0)\) | \(b^3c^3\) | 20,434 |

These 63,750 colors are retained exactly. The other 61,250 have total order zero and do not contribute to the center-anomaly residue, which depends only on the radial double-pole coefficient.

Write the leading numerator as

\[
G_{-3}(s,a,b)=\mathcal A(s)
\frac{\widehat H(a^3,b^3,c^3)}{a^3b^3c^3},
\]

\[
\widehat H(X,Y,Z)=A X^2+B Y^2+C Z^2+DXY+EXZ+FYZ.
\tag{7}
\]

The six coefficients in (7) include all the colors in the corresponding row. The factor \(\mathcal A\) is explicit and nonzero; its definition below avoids evaluating any elliptic gamma function in the numerical certificate.

## Exact finite-theta coefficient formula

Use multiplicative notation

\[
\Gamma(z)=\Gamma_e(z;p,q),\qquad
W(z)=\frac{\Gamma(\xi z)^3\Gamma(\xi/z)^3}
{\Gamma(z)\Gamma(1/z)},
\]

\[
P=(p;p)_\infty,\qquad Q=(q;q)_\infty,
\qquad F_\ell(k)=\frac{\Gamma(\zeta^\ell p^k)}
{\Gamma(\zeta^\ell)},\quad \ell=1,2.
\tag{8}
\]

Every \(F_\ell(k)\) used here is a finite product or inverse product of \(\theta(\zeta^\ell p^j;q)\), by \(\Gamma(pz)=\theta(z;q)\Gamma(z)\).

For \(-32\le n\le66\), put \(\nu_n=\lfloor(n-1)/50\rfloor\). Define the finite theta product \(R_n\) by

\[
\Gamma(p^ne^\epsilon)
=P^{-1}Q^{2\nu_n+1}R_n\,
\epsilon^{\nu_n}(1+O(\epsilon)).
\tag{9}
\]

An explicit recurrence is

\[
R_0=-1,\quad R_1=1,\quad
R_n=R_{n-1}\theta(p^{n-1};q)\ (2\le n\le50),
\]

\[
R_{51}=R_{50},\quad
R_n=R_{n-1}\theta(p^{n-1};q)\ (52\le n\le66),\quad
R_n=R_{n+1}/\theta(p^n;q)\ (-32\le n<0).
\tag{10}
\]

The exceptional step at 51 removes the theta zero at \(p^{50}=q\). Equation (9) follows from the simple pole \(\Gamma(e^\epsilon)\sim-1/(PQ\epsilon)\), the gamma shift equation, and the two theta zeros at exponents 0 and 50. No limiting numerical subtraction is used.

The normalized internal pair coefficients are

\[
\alpha_k=(-1)^{\nu_a(k)}
\frac{F_1(17+k)^3R_{17-k}^3}{F_2(k)F_1(-k)},
\qquad
\gamma_k=\frac{F_1(17-k)^3R_{17+k}^3}{F_1(k)F_2(-k)}.
\tag{11}
\]

Set \(z_s=e^{2\pi is}\), and normalize the external factors by

\[
e_r(m)=\frac{W(z_s\zeta^{2r}p^{-m})}{W(z_s\zeta^{2r})},
\qquad r=0,1,2.
\tag{12}
\]

They also have a finite theta recurrence. Starting with \(e_r(0)=1\), each step \(z\mapsto z/p\) multiplies by

\[
\frac{\theta(\xi/z;q)^3\theta(z/p;q)}
{\theta(\xi z/p;q)^3\theta(1/z;q)}.
\tag{13}
\]

For a row \(\boldsymbol\nu=(\nu_a,\nu_b,\nu_c)\) of the table, its coefficient is exactly

\[
C_{\boldsymbol\nu}
=\sum_{m:\,\boldsymbol\nu(m)=\boldsymbol\nu}
e_0(m_0)e_1(m_1)e_2(m_2)
\alpha_{m_0-m_1}\alpha_{m_1-m_2}\gamma_{m_0-m_2}.
\tag{14}
\]

The common factor removed in (7) is

\[
\boxed{
\mathcal A(s)=
\left[\frac{\Gamma(\zeta)^2}{\Gamma(\zeta^2)}\right]^3
\left[\prod_{r=0}^2 W(z_s\zeta^{2r})\right]
P^{-9}Q^3(2\pi i)^{-3}.
}
\tag{15}
\]

It is nonzero at (4). The unit-modulus arguments \(\zeta,\zeta^2\) are neither gamma poles nor zeros. The external arguments have absolute values \(|p|^{-2/5}\) and their chiral arguments have exponents \(17\pm2/5\); these cannot lie on the integral nome-exponent pole or zero lattices. Also \(P,Q\ne0\) for \(|p|,|q|<1\). Thus a nonzero normalized current below is a nonzero actual current.

## The complete-family current

Retain all three free Bethe denominators in \(K=G/\prod_{r=0}^2(1-\chi_r)\). With the anchor at zero, define

\[
u=-S(s),\qquad v=-S(s+2/3),\qquad
U=\partial_s\log u,\quad V=\partial_s\log v,
\]

\[
R=(1+u+uv)^3-27u^2v.
\tag{16}
\]

The exact simultaneous shift of the three particles gives

\[
K(s-L\omega,a,b)=\Phi(s,a,b)K(s,a,b),
\qquad
\Phi=1-Ua-(U+V)b+O((a,b)^2).
\tag{17}
\]

This holds for the full color sum because every \(\chi_i\) is invariant under every integer nome color shift. It is the exact descent relation, not an assumed periodicity of the exceptional current.

Put \(y=a/c\). The leading normal denominator is

\[
d_0=y^3+u,\quad
d_1=(1-y)^3-vy^3,\quad
d_2=1+(uv)^{-1}(1-y)^3.
\tag{18}
\]

Let \(J_i(s)\) denote the normal residue of the full kernel over the complete three-root family of \(d_i\), with the radial residue taken first. Equations (7) and (17) give the exact correction

\[
\boxed{
\frac{J_i(s-L\omega)-J_i(s)}{\mathcal A(s)}
=\sum_{d_i(y)=0}\operatorname{Res}_y
\frac{\widehat H(y^3,(1-y)^3,1)
[-U+(y-1)V]}{d_0d_1d_2}\,dy.
}
\tag{19}
\]

Only the leading sextic is needed: the first-order term in \(\Phi-1\) turns the radial double pole into the residue. Thus (19) certifies an actual first-jet current without computing logarithmic gamma derivatives of the original first jet.

The rank-one spectator is a regular HL configuration, so the Hesse tangent relation applies. Write

\[
U=h(2uv-u-1),\qquad V=-h(u+uv-2),
\]

\[
\widehat Q=\widehat H(-u,-uv,1)
=u^2A+u^2v^2B+C+u^2vD-uE-uvF.
\tag{20}
\]

The general six-sextic reduction in [the spectator-pushforward note](one-nome-spectator-pushforward-36.md) reduces (19) to

\[
\boxed{
\frac{(\Delta J_0,\Delta J_1,\Delta J_2)}{\mathcal A}
=h\widehat Q\,\frac{9u}{R}
\bigl(v(u-1),\ v-1,\ -(uv-1)\bigr).
}
\tag{21}
\]

It includes all six sextics and therefore all short-strip carries. The three entries sum to zero; individual complete families need not vanish.

## Certified value

The [certificate](one-nome-short-fusion-current-36.py) uses Arb complex balls at 256-bit precision. Its [saved output](one-nome-short-fusion-current-36.json) includes every color count, all six coefficients, and the three residue-family balls. It was run with

```sh
uv run --with python-flint==0.9.0 python research/n4-sym-index-dressed-entropy/work/one-nome-short-fusion-current-36.py
```

Every theta product is evaluated with 40 terms at nome \(q=p^{50}\), including an explicit enclosure of the infinite tail. For \(\theta(z;q)\), let

\[
a_M=|z||q|^M,\quad b_M=|q|^{M+1}/|z|,\quad
E_M=\frac{a_M+b_M}{(1-|q|)(1-a_M-b_M)}.
\tag{22}
\]

All calls have \(a_M+b_M<1/2\). The omitted logarithm has modulus at most \(E_M\), hence the multiplicative error is enclosed by \(e^{E_M}-1\). The omitted logarithmic derivative has modulus at most \(E_M\) as well. The largest analytic tail bound is below \(2.2\times10^{-100}\); finite-arithmetic rounding is separately included by Arb. For the \(p\)-nome theta values in (16), the exact identity \(\theta(z;p)=\prod_{j=0}^{49}\theta(zp^j;q)\) is used, including its logarithmic derivative.

The normalized effective coefficient is

\[
\widehat Q\approx
-9.00817188068248\times10^{54}
-2.51334391575137\times10^{55}i,
\tag{23}
\]

and its ball excludes zero. The normalized family corrections are:

| Family | \(\Delta J_i/\mathcal A\), rounded |
| --- | --- |
| \(d_0\) | \(-1.51834155773065\times10^{34}-1.59057407865150\times10^{34}i\) |
| \(d_1\) | \(-2.23849708422406\times10^{39}-3.41070870596974\times10^{38}i\) |
| \(d_2\) | \(2.23851226763964\times10^{39}+3.41086776337760\times10^{38}i\) |

Each real and imaginary component in the full saved balls has radius less than \(10^{-8}\). Every family ball excludes zero. Their sum contains zero, and direct polynomial residue evaluation agrees with the universal expression (21) within the certified balls. The Hesse tangent relation and \(R\ne0\) are checked in the same certificate.

## Consequence and limit

Since \(\mathcal A\ne0\), each difference \(J_i(s-L\omega)-J_i(s)\) in (19) is nonzero. In particular, the complete-color exceptional current cannot vanish identically: for each family, at least one of the two translated values is nonzero. This rules out automatic color annihilation of the exceptional current as a general mechanism, including on the \(3\nmid N\) ranks. It also gives an explicit correction that must accompany a center-strip comparison.

The proof does not assign the physical short-strip cycle to one direction family. Its incidence-weighted combination could still cancel, and the complete three-family sum does cancel. A global exceptional contribution must still include that incidence, the collective anchor equation, and the remaining collision or boundary currents. No full-index pressure or nonzero exceptional contribution to the index is inferred from this certificate.
