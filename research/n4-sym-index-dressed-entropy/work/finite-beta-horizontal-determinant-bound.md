# A uniform bound for the horizontal determinant coefficient

Date: 2026-10-20. For the actual horizontal three-packet family at rank \(N=3k\), every nonzero Fourier determinant coefficient is nonzero for all sufficiently large \(k\). The product of those coefficients has logarithm of order \(k\log k\), including the subsequence \(5\mid k\). Thus this transverse determinant contributes no quadratic exponential rate.

The proof uses two different uniform approximations. The rational approximation controls the middle modes. A Kronecker sum retains the exponentially decaying nome term in the first and last \(O(\log k)\) modes. In the transition between the two approximations, the actual phase of \(p^s\) prevents the cancellation that an estimate using only its modulus would leave unresolved.

This is a new deduction awaiting independent review. It bounds the determinant coefficient, not the full signed continuous trace. In particular, a normal derivative of the determinant is not obtained by differentiating its restriction to the continuous curve.

## Statement

Use the actual physical parameters and the Fourier blocks of [the normal-source reduction](finite-beta-packet-normal-trace.md). It is useful to write

$$
\begin{gathered}
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\beta}{18},\qquad
p=e^{-\beta-i\pi/5},\qquad
\zeta=e^{-4\pi i/5},\\
a=\zeta e^{-\gamma/k^2},\qquad
A=a^k,\qquad P=p^k,\qquad
b_s=a^s,\qquad t_s=p^s.
\end{gathered}
\tag{1}
$$

Here \(a=p/v\), and the physical flavor \(t\) of the original integral is \(a^2\). The symbol \(t_s\) in this note is the spectral quantity \(p^s\), not that flavor.

The exact whole-curve factorization in [the determinant-factorization note](finite-beta-packet-determinant-factorization.md) has the form

$$
\det M_s(\lambda)=c_{k,s}\frac{(\lambda+1)^2}{\lambda},
\qquad
c_{k,s}=\frac14\det M_s(1),
\qquad 1\leq s<k.
\tag{2}
$$

Also \(c_{k,s}=c_{k,k-s}\), by the transpose symmetry of the Fourier blocks. This note estimates these actual coefficients.

There are constants \(C,c>0\) and \(k_0\), independent of the residue of \(k\) modulo five, such that

$$
\boxed{
c\,k^{-10}\leq |c_{k,s}|\leq Ck^6
\qquad(k\geq k_0,\ 1\leq s<k).
}
\tag{3}
$$

The exponents in this coarse bound are not optimized. The sharper product statement is

$$
\boxed{
\log\left|\prod_{s=1}^{k-1}c_{k,s}\right|
=
\begin{cases}
\dfrac35\,k\log k+O(k),&5\nmid k,\\[4pt]
\dfrac{18}{5}\,k\log k+O(k),&5\mid k.
\end{cases}
}
\tag{4}
$$

All constants are uniform over the indicated subsequences. Finite ranks below \(k_0\) are not certified by this asymptotic proof.

## Rational coefficient

With theta nome \(p\), the actual multiplier and logarithmic derivative can be written

$$
R(x)=
\frac{\theta(a^2x)\theta(x/a)^2}
{\theta(x/a^2)\theta(ax)^2},
\tag{5}
$$

$$
D(x)=1+\ell(a^2x)+\ell(a^2/x)-2\ell(ax)-2\ell(a/x),
\qquad
\ell(z)=z\partial_z\log\theta(z;p).
\tag{6}
$$

Retaining only the factors \(1-z\) in (6) gives the rational part. Its finite Fourier transform is explicit. For \(1\leq s<k\), \(b=a^s\), and \(X=x^k\),

$$
\frac{F_s^{(0)}(x)}{kx^s}
=H_b(X),
\tag{7}
$$

where

$$
H_b(X)=
-\frac{b^2}{1-A^2X}
-\frac{A^2}{b^2(X-A^2)}
+\frac{2b}{1-AX}
+\frac{2A}{b(X-A)}.
\tag{8}
$$

The zero transform is \(F_0^{(0)}(x)=kD_A^{(0)}(X)\), with

$$
D_A^{(0)}(X)
=1-\frac{A^2X}{1-A^2X}-\frac{A^2}{X-A^2}
+\frac{2AX}{1-AX}+\frac{2A}{X-A}.
\tag{9}
$$

For example, (7) follows by summing the geometric series for \(zx/(1-zx)\) in an initial convergence chamber and then continuing the finite rational identity.

At the exact \(\lambda=1\) packet, take

$$
(q_1,q_2,q_3)=(1,e^{\pi i/k},\sqrt p),
\qquad
(X_1,X_2,X_3)=(1,-1,\sqrt P).
\tag{10}
$$

Define

$$
\begin{aligned}
u&=\frac{(1-b)^2(1-A/b)^2}{1-A^2},\\
d&=\frac{(1-A)^3}{(1+A)(1+A^2)},\\
h&=\frac{A^2/b^2-b^2}{1+A^2}
+\frac{2(b-A/b)}{1+A}.
\end{aligned}
\tag{11}
$$

After an inconsequential diagonal phase conjugation, the middle-mode rational limit consists of a two-by-two block with diagonal \(u+d\) and off-diagonal \(-h\), together with the scalar block \(u\). Its determinant is \(u[(u+d)^2-h^2]\).

The two elementary factors are

$$
\begin{aligned}
u+d-h
&=\frac{2(b-A^2)^2(b-1)^2}
{b^2(1-A^2)(1+A^2)},\\
u+d+h
&=\frac{2(b-A)^2(Ab-1)^2}
{b^2(1-A^2)(1+A^2)}.
\end{aligned}
\tag{12}
$$

Consequently the rational coefficient is

$$
\boxed{
\kappa(A,b)
=
\frac{(b-1)^4(b-A)^4(b-A^2)^2(Ab-1)^2}
{b^6(1-A^2)^3(1+A^2)^2},
\qquad
\frac14u[(u+d)^2-h^2]=\kappa(A,b).
}
\tag{13}
$$

The physical coefficient is asymptotic to \(k^3\kappa(A,b_s)\) in the middle modes, but this approximation is not uniform down to fixed \(s\).

## Middle-mode error

Let

$$
m_s=\min(s,k-s),\qquad \sigma=\frac{\beta}{4}.
\tag{14}
$$

The theta-product remainder after removing \(1-z\) is analytic in a fixed annulus about \(|z|=1\), uniformly for the original \(a\) in (1). Its Fourier coefficients decay exponentially. The cross-packet circles through \(q_3=\sqrt p\) lie midway between the adjacent polar radii; the Fourier coefficients of \(D\) there have the same property. These circles can use the fixed exponent \(\sigma\) for all sufficiently large \(k\).

The cross-circle zero Fourier coefficient is zero before discrete aliasing. This is also immediate from

$$
D(x)=
-\sum_{n\geq1}
\frac{a^{2n}-2a^n+2a^{-n}-a^{-2n}}{1-p^n}
\left(x^n+\frac{p^n}{x^n}\right)
\tag{15}
$$

on a middle annulus. Thus the cross entries and their aliased zero mode are \(O(k e^{-\sigma m_s})\) and \(O(k e^{-\sigma k})\), respectively.

The rational normalized blocks have norm \(O(k)\). This permits \(A\to1\), since \(|1-A^2|^{-1}=O(k)\) when \(5\mid k\). Multilinearity of a three-by-three determinant gives the uniform estimate

$$
\boxed{
\left|\frac{c_{k,s}}{k^3}-\kappa(A,b_s)\right|
\leq Ck^2e^{-\sigma m_s}.
}
\tag{16}
$$

In particular, the estimate has a polynomial prefactor even in the \(5\mid k\) layer.

For later use, direct comparison of the factors in (13) gives

$$
c k^{-13}\leq |\kappa(A,b_s)|\leq Ck^3,
\qquad 1\leq s<k,
\tag{17}
$$

uniformly for large \(k\). When \(5\nmid k\), only one of the four numerator factors can be small in any residue class of \(s\), and the lower bound can be improved to \(ck^{-8}\). When \(5\mid k\), all four are small only for \(5\mid s\); then

$$
|\kappa(A,b_s)|
\asymp
\frac{s^4(k-s)^4(2k-s)^2(k+s)^2}{k^{21}}.
\tag{18}
$$

Since \(s(k-s)\geq c k\) in that residue class, (18) implies the lower bound in (17).

Choose a fixed \(L>18/\sigma\). For \(m_s\geq L\log k\), (16) is a relative \(O(k^{-3})\) error, after increasing \(k_0\). These middle coefficients are therefore nonzero.

## Exact Kronecker transform

The edge modes require an additional term. Define

$$
\mathcal K_P(Z,t)
=\frac{(P;P)_\infty^2\theta(Zt;P)}
{\theta(Z;P)\theta(t;P)}.
\tag{19}
$$

The identity

$$
\mathcal K_P(Z,t)=
\sum_{n\in\mathbb Z}\frac{t^n}{1-ZP^n},
\qquad |P|<|t|<1,
\tag{20}
$$

is the specialization \(b=aP\) of Ramanujan's bilateral summation. Its convergence condition and product formula are recorded in [DLMF 17.8.2](https://dlmf.nist.gov/17.8.E2). Grouping the theta logarithmic-derivative series by its Fourier residue gives the exact identity

$$
\boxed{
\begin{aligned}
\frac{F_s(x)}{kx^s}
={}&-b_s^2\mathcal K_P(A^2X,t_s)
+b_s^{-2}\mathcal K_P(X/A^2,t_s)\\
&+2b_s\mathcal K_P(AX,t_s)
-2b_s^{-1}\mathcal K_P(X/A,t_s).
\end{aligned}
}
\tag{21}
$$

For example,

$$
\sum_{\ell=0}^{k-1}
\ell(z\omega^\ell)\omega^{-s\ell}
=-kz^s\mathcal K_P(z^k,p^s)
\tag{22}
$$

follows directly from the theta product. The opposite Fourier direction uses
\(\mathcal K_P(Z,P/t)=-Z^{-1}\mathcal K_P(Z^{-1},t)\).

The product estimate at small \(P\) is

$$
\mathcal K_P(Z,t)
=\frac{1-Zt}{(1-Z)(1-t)}+\text{controlled error}.
\tag{23}
$$

At fixed \(Z\), its leading term is \(1/(1-Z)+t/(1-t)\). At \(Z\) proportional to \(\sqrt P\) or \(1/\sqrt P\), it tends instead to \(1/(1-t)\) or \(t/(1-t)\), with the same interpretation of that rational expression.

For \(1\leq s\leq L\log k\), the theta products give a uniform absolute error bounded by

$$
Ck^6\frac{|P|^{1/2}}{|t_s|}
\tag{24}
$$

after forming the normalized three-by-three determinant. To see that the bound remains polynomial in the \(5\mid k\) layer, the only small fixed-center theta denominators are \(\theta(A;P)\) and \(\theta(A^2;P)\), whose magnitudes are bounded below by \(c/k\). The factors \(\theta(t_s;P)\) are bounded below by a positive constant, because \(|t_s|\leq |p|<1\) and \(|P|/|t_s|\to0\) uniformly in this edge range. The other arguments are at fixed distance from a theta divisor or have size comparable to \(\sqrt P\) or \(1/\sqrt P\). Expanding the products in these four regions bounds each matrix-entry error by a polynomial in \(k\) times \(|P|^{1/2}/|t_s|\); the exponent six in (24) is a harmless common upper bound after determinant expansion.

## Edge coefficient

Put

$$
E(b)=-b^2+b^{-2}+2b-2b^{-1}
=-\frac{(b-1)^3(b+1)}{b^2},
\qquad z=\frac{tE(b)}{1-t}.
\tag{25}
$$

The small-\(P\) limit of the normalized matrix at (10), after its diagonal conjugation, is

$$
\begin{pmatrix}
u+d-z&-h-z&-z\\
-h-z&u+d-z&-z\\
-E-z&-E-z&u-z
\end{pmatrix}.
\tag{26}
$$

Its antisymmetric eigenvalue is \(u+d+h\). The remaining determinant is

$$
(u+d+h)
\left[u(u+d-h)-\frac{tE}{1-t}(3u+d-h+2E)\right].
\tag{27}
$$

Factoring (27) gives the edge coefficient

$$
\boxed{
\begin{aligned}
\kappa_{\mathrm e}(A,b,t)
={}&
\frac{(b-A)^2(b-1)^4(Ab-1)^2}
{b^6(1-A^2)^3(1+A^2)^2}\\
&\times
\frac{(b-A)^2(b-A^2)^2
-t(Ab-1)^2(A^2b-1)^2}{1-t}.
\end{aligned}
}
\tag{28}
$$

It equals \(\kappa(A,b)\) at \(t=0\). Equations (21)–(27) prove

$$
\boxed{
\left|\frac{c_{k,s}}{k^3}
-\kappa_{\mathrm e}(A,b_s,t_s)\right|
\leq Ck^6\frac{|P|^{1/2}}{|t_s|}
\qquad(1\leq s\leq L\log k).
}
\tag{29}
$$

The right side is exponentially small in \(k\), times a fixed power of \(k\).

The algebraic identities (12), (13), and (27)–(28) are reproduced by the exact symbolic helper [finite_beta_horizontal_coefficient_identity.py](finite_beta_horizontal_coefficient_identity.py).

## No edge cancellation when \(5\nmid k\)

Write \(r=k\bmod5\ne0\), and retain \(A=\zeta^r e^{-\gamma/k}\) exactly. In the edge range \(s\leq L\log k\), the phase of \(b_s\) belongs to one of the five classes

$$
1,\quad \zeta^r,\quad \zeta^{2r},\quad
\zeta^{3r},\quad \zeta^{-r}.
\tag{30}
$$

The only possible two-term cancellation in (28) lies in

$$
Q=(b-A)^2(b-A^2)^2
-t(Ab-1)^2(A^2b-1)^2.
\tag{31}
$$

For the classes \(s\equiv r\) and \(s\equiv2r\pmod5\), set

$$
\mathcal R=
\left[\frac{(b-A)(b-A^2)}
{(Ab-1)(A^2b-1)}\right]^2.
\tag{32}
$$

In either class,

$$
\mathcal R=-\frac{\rho_r}{k^2}
\left(1+O\!\left(\frac{\log k}{k}\right)\right),
\qquad \rho_r>0,
\tag{33}
$$

with a possibly different positive constant in the two classes. This sign follows by putting the limiting phase of \(b\) equal to \(A\) or \(A^2\) in the nonsmall factors; for a unit complex number \(u\), \((u-1)^2/u\) is nonpositive real. The small radial difference supplies a positive square.

On the other hand,

$$
\arg t_s=-\frac{\pi s}{5}\pmod{2\pi}.
\tag{34}
$$

In these two classes, \(5\nmid s\). Its angular distance from either real ray is at least \(\pi/5\). Hence, uniformly through the transition \(|t_s|\asymp k^{-2}\),

$$
|\mathcal R-t_s|\geq c\left(|\mathcal R|+|t_s|\right).
\tag{35}
$$

This is the needed exclusion of cancellation.

The other three classes are direct. For \(s\equiv0\), the ratio in (32) tends to one, while \(|t_s|\leq |p|^5<1\). For \(s\equiv3r\), the factor \(A^2b-1\) is small and the first term in (31) stays nonzero. For \(s\equiv-r\), the factor \(Ab-1\) is small and the same conclusion holds.

Combining these facts with the prefactor in (28) gives

$$
ck^{-8}\leq
|\kappa_{\mathrm e}(A,b_s,t_s)|\leq C
\qquad(5\nmid k,\ 1\leq s\leq L\log k).
\tag{36}
$$

Thus (29) proves nonvanishing throughout this edge. Transpose symmetry gives the other edge.

## The layer \(5\mid k\)

Here

$$
A=e^{-\varepsilon},\qquad
\varepsilon=\frac{\gamma}{k}.
\tag{37}
$$

If \(5\nmid s\), the phase of \(b_s\) stays separated from one. The ratio in (32) tends to one, and \(|t_s|\leq |p|<1\). The numerator factors away from \(1-A^2\) stay nonzero, so

$$
|\kappa_{\mathrm e}|\asymp k^3.
\tag{38}
$$

If \(5\mid s\), write \(b_s=e^{-\eta}\), where
\(\eta=\gamma s/k^2=o(\varepsilon)\) uniformly in the edge range. All factors in (32) are then real, and

$$
\mathcal R=
\left[
\frac{(\varepsilon-\eta)(2\varepsilon-\eta)}
{(\varepsilon+\eta)(2\varepsilon+\eta)}
\right]^2(1+O(\varepsilon))
=1+O\!\left(\frac{\log k}{k}\right).
\tag{39}
$$

Also \(t_s=(-1)^{s/5}e^{-\beta s}\), with
\(|t_s|\leq e^{-5\beta}<1\). Therefore (31) has no cancellation. Substitution into (28) yields

$$
|\kappa_{\mathrm e}(A,b_s,t_s)|
\asymp \varepsilon^5\eta^4
\asymp \frac{s^4}{k^{13}}.
\tag{40}
$$

Equations (38)–(40) give the uniform edge bound
\(ck^{-13}\leq|\kappa_{\mathrm e}|\leq Ck^3\).
The exponentially small error in (29) cannot destroy it. Together with (16)–(18) and the transpose symmetry, this proves (3) for all sufficiently large \(k\), including \(5\mid k\).

## Product asymptotic

Only \(O(\log k)\) modes lie in the two edge regions. The bounds already proved for both \(\kappa\) and the actual coefficients imply

$$
\log\left|\prod_{s=1}^{k-1}c_{k,s}\right|
=3(k-1)\log k
+\sum_{s=1}^{k-1}\log|\kappa(A,b_s)|
+O((\log k)^2).
\tag{41}
$$

For the middle modes, this uses the relative error following (17). For the edges, polynomial upper and lower bounds suffice; no uniform relative limit at fixed \(s\) is claimed.

Expand the logarithm of (13). In each of the sums

$$
\begin{gathered}
\sum_s\log|1-a^s|,\qquad
\sum_s\log|a^s-a^k|,\\
\sum_s\log|a^s-a^{2k}|,\qquad
\sum_s\log|1-a^{k+s}|,
\end{gathered}
\tag{42}
$$

exactly one residue class modulo five supplies a small radial difference. Each sum is

$$
-\frac{k}{5}\log k+O(k).
\tag{43}
$$

For the first two sums, this follows from
\(1-e^{-\gamma j/k^2}\asymp j/k^2\)
and the factorial product over one arithmetic progression. For the last two, the relevant integer lies between \(k\) and \(2k\), so each small factor is comparable to \(1/k\). Every nonresonant class contributes \(O(k)\).

The multiplicities in (13) are \(4,4,2,2\). Thus these four numerator terms contribute
\(-\frac{12}{5}k\log k+O(k)\).
The factor \(b_s^{-6}\) contributes only \(O(1)\). When \(5\nmid k\), both remaining denominator factors stay away from zero, giving the first line of (4).

When \(5\mid k\),

$$
|1-A^2|=\frac{2\gamma}{k}(1+O(k^{-1})),
\qquad |1+A^2|\asymp1.
\tag{44}
$$

The denominator \((1-A^2)^3\) therefore adds \(3k\log k+O(k)\). This gives the second line of (4).

## Scope

Combining (2) and (4) controls the determinant on the whole ordinary continuous curve:

$$
\Delta_k(\lambda)=
\left[\frac{(\lambda+1)^2}{\lambda}\right]^{k-1}
\prod_{s=1}^{k-1}c_{k,s}.
\tag{45}
$$

The zeros at \(\lambda=-1\) and the polar base groups at \(0,\infty\) remain part of the proper trace. The theorem does not delete them. For sufficiently large \(k\), it does exclude an additional identically vanishing Fourier block in this horizontal family.

Together with the exact packet source norm, (45) cancels \(k-1\) powers of \((\lambda+1)^2/\lambda\) in the restricted reduced source. This is an identity of restrictions. The normal-source formula still contains
\(\sum_s\operatorname{tr}(M_s^{-1}\partial_hM_s)\), and the compact trace still contains its physical period pairing. Neither quantity is bounded by (4) alone.

The original whole-curve degeneration also has a shrinking region near \(\lambda=1\): the effective multiplier tends away from the node to

$$
R_{0,A}(x)=
-\frac{(1-A^2x)(x-A)^2}{(x-A^2)(1-Ax)^2},
\tag{46}
$$

while at \(x=\sqrt P\,y\),

$$
R_{P,A}(\sqrt P\,y)
=1-\frac{(A-1)^3(A+1)}{A^2}\sqrt P\,(y-y^{-1})
+O(P)
\tag{47}
$$

for \(5\nmid k\), uniformly on compact \(y\)-annuli. Thus two branch values approach \(\lambda=1\) on the \(\sqrt P\) scale. The exact factorization (45) bypasses that shrinking region for the determinant coefficient. It does not by itself bypass it for a period or a normal-source estimate.
