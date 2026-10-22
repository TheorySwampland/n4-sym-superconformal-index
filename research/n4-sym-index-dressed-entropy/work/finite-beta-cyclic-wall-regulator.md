# The physical regulator at a fixed cyclic wall cusp

Date: 2026-10-22. For every fixed cyclic cusp label \((m,r)\) with \(m>0\) divisible by five, the physical regulator changes the transverse determinant's quadratic rate from the negative zero-regulator rate to zero. Every nonzero character is eventually invertible. The complete product satisfies

$$
\boxed{
\log|C_{\perp,k}(\beta/(9k^2))|
=\frac35k\log k+O_{m,r}(k).
}
\tag{1}
$$

The proof includes all edge characters. A finite set of protected edge modes retains exponential decay, of third order in the reduced nome, but its cardinality is bounded for each fixed cusp. Its contribution to the logarithm of the product is only \(O_{m,r}(k)\).

These deductions await independent review. Constants in this note depend on the fixed pair \((m,r)\). No uniform estimate for growing reduced cusp labels is claimed. In particular, the result must not be substituted into a product over arbitrary growing \(m,r\) without a quantitative version of the phase separation below.

## Statement and actual sequence

Use

$$
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
y=\operatorname{Im}\tau,\qquad
\beta=2\pi y=\frac\pi{\sqrt{15}},
\qquad N=3k.
$$

Fix \(m>0\), \(5\mid m\), and \(r\in\mathbb Z\). Consider every sequence of integers \(k\to\infty\), \(s\in\mathbb Z/k\mathbb Z\), for which

$$
r\equiv ms\pmod k,\qquad
a_0=\frac{ms-r}{k},\qquad
\gcd(m,a_0)=1.
\tag{2}
$$

The relevant primitive condition is the last one in (2); \(m\) and \(r\) need not be coprime. Put

$$
w=m\tau+r,\qquad R=|w|^2,\qquad
\omega=\frac wk,\qquad
\delta=\frac{\beta}{9k^2},\qquad
a_{\rm phys}=e^{-4\pi i/5-\delta/2}.
\tag{3}
$$

Let \(c_{k,n}\), \(1\le n<k\), be the actual coefficient in

$$
\det L_n|_C=c_{k,n}\frac{(\lambda+1)^2}{\lambda},
\qquad C_{\perp,k}=\prod_{n=1}^{k-1}c_{k,n}.
\tag{4}
$$

There are constants \(c,C,k_0>0\), depending only on \(m,r\), such that all these coefficients are nonzero for \(k\ge k_0\). Except for the protected set in (19) below, they satisfy

$$
\boxed{c k^{-5}\le |c_{k,n}|\le Ck^3.}
\tag{5}
$$

The protected set has exactly \(\gcd(k,m/5)-1\) elements and obeys the explicit complex asymptotic (23). Together these statements imply (1).

The [uniform cyclic-source theorem](finite-beta-cyclic-source-height.md) gives zero quadratic source action for this fixed wall cusp. Consequently the actual restricted reduced coefficient also has zero quadratic rate:

$$
\boxed{
\frac1{9k^2}\log\left|\frac{kK_{k,s}}{C_{\perp,k}}\right|
\longrightarrow0.
}
\tag{6}
$$

This concerns the restricted coefficient, not the complete normal source class or its proper trace.

## Reduced cusp and character

Choose integers \(a,b\), with \(0\le a<m\), satisfying

$$
-aa_0-bm=1.
$$

Then \(a\) is prime to \(m\), and hence to five. For the quotient modulus \(\eta=(\tau+s)/k\), define

$$
\rho=\frac{a\eta+b}{m\eta-a_0}
=\frac am-\frac{k}{mw},
\qquad
P=e^{2\pi i\rho},\qquad
|P|=e^{-\beta k/R}.
\tag{7}
$$

The actual additive flavor transforms as

$$
\frac{-2/5+i\delta/(4\pi)}{\omega}
=-\frac{2a}{5}+\frac{2m}{5}\rho+\varepsilon,
\qquad
\varepsilon=\frac{i\delta k}{4\pi w}.
\tag{8}
$$

The coefficient \(2m/5\) is an integer. It may be removed as a period of the quotient curve, but its character phase must be retained. Put

$$
A_0=e^{-4\pi ia/5},\qquad
\nu=2\pi i\varepsilon=-\frac{\beta}{18kw},\qquad
A=A_0e^\nu.
\tag{9}
$$

Thus \(A_0\) belongs to the four primitive fifth roots, and \(|\nu|\asymp_{m,r}k^{-1}\).

For a nonzero mode define

$$
\ell=\left\lfloor\frac{mn}{k}\right\rfloor,
\qquad J=mn-k\ell,\qquad t=J/k,
$$
$$
\boxed{
Z=\exp\!\left[2\pi i\left(-\frac{an}{k}+t\rho\right)\right],
\qquad B=A_0^{-\ell}e^{t\nu}.
}
\tag{10}
$$

In particular,

$$
|Z|=e^{-\beta J/R},\qquad
0\le J<k.
\tag{11}
$$

If \(J=0\), then \(1\le\ell<m\) and
\(Z=e^{-2\pi ia\ell/m}\ne1\). If \(J>0\), then \(|Z|\le e^{-\beta/R}<1\). Thus \(|1-Z|\) has a fixed positive lower bound at the lower edge, including its exact \(J=0\) modes.

The formula for \(B\) is essential. Its root-of-unity part records the integer period in (8). Keeping only the reduced flavor \(A\) and writing \(B=A^t\) would discard this phase and give incorrect mode classes.

## Exact two-dimensional coefficient

The all-flavor base identity in [the cyclic torsion-spectrum calculation](finite-beta-cyclic-torsion-spectrum.md) is

$$
c_{k,n}=\frac{E_n^2-2U_n^2-U_nV_n}{c_{t,H}}.
\tag{12}
$$

Its three sums are the actual original-nome sums in that note, and no zero-regulator identity is used here. The following exact Kronecker form makes their cusp asymptotics explicit.

Let

$$
\mathcal L_P(X)=X\partial_X\log\theta(X;P)-\frac12,
\qquad
\Phi_P(X,Z)=
-\frac{(P;P)_\infty^2\theta(XZ;P)}
{\theta(X;P)\theta(Z;P)}.
\tag{13}
$$

For nonzero integers \(j\) with \(|j|\le4\), set

$$
f_j=\mathcal L_P(A^j)-B^j\Phi_P(A^j,Z).
$$

Set \(f_0=0\); its coefficient cancels in every sum below, so its finite-part convention does not affect them. With

$$
(d_{-2},d_{-1},d_1,d_2)=(-1,2,-2,1),
\qquad h_e=\sum_{j\in\{-2,-1,1,2\}}d_jf_{e+j},
$$

put

$$
U=h_0,\qquad E=h_1+h_{-1},\qquad V=h_2+h_{-2},
$$
$$
c_t(A,P)=
-\frac{\theta(A^4;P)\theta(A;P)^2}
{(P;P)_\infty^2\theta(A^3;P)^2}.
$$

Then exactly

$$
\boxed{
c_{k,n}=\omega^{-3}
\frac{E^2-2U^2-UV}{c_t(A,P)}.
}
\tag{14}
$$

One derivation starts from the additive Kronecker function with residue \(1/(2\pi i)\). The twisted sum of the original theta logarithmic derivative is that function at spectral argument \(-n/k\) on \(E_\eta\). Its modular transformation introduces the factor \(\omega^{-1}\) and the Gaussian character. Reducing the spectral argument to
\(-an/k+t\rho\) gives the factor \(e^{2\pi it u'}\). Removing the integer flavor period \((2m/5)\rho\) in (8) then gives exactly \(B\) in (10). The residue at the simple quotient pole changes by \(c_{t,H}=\omega c_t(A,P)\). Thus \(U_n,E_n,V_n\) are \(\omega^{-1}\) times the three sums above, proving (14).

This is the same Kronecker summation used in [the horizontal determinant estimate](finite-beta-horizontal-determinant-bound.md), with the modular character retained. All arguments \(A^j\), \(1\le|j|\le4\), remain in fixed neighborhoods disjoint from theta divisors. Also \(c_t(A,P)\) and its inverse remain bounded.

## Rational bulk and edge factor

For small \(P\), the rational part of (13) is

$$
\mathcal L_0(X)=\frac{X+1}{2(X-1)},\qquad
\Phi_0(X,Z)=\frac{XZ-1}{(X-1)(Z-1)}.
$$

Substitution into (14) and elementary factorization give

$$
\boxed{
\begin{aligned}
\kappa_{\mathrm e}(A,B,Z)
={}&\frac{(B-A)^2(B-1)^4(AB-1)^2}
{B^6(1-A^2)^3(1+A^2)^2}\\
&\times\frac{(B-A)^2(B-A^2)^2
-Z(AB-1)^2(A^2B-1)^2}{1-Z}.
\end{aligned}
}
\tag{15}
$$

In the bulk, \(Z\) and \(P/Z\) are small, and this reduces to

$$
\boxed{
\kappa(A,B)=
\frac{(B-1)^4(B-A)^4(B-A^2)^2(AB-1)^2}
{B^6(1-A^2)^3(1+A^2)^2}.
}
\tag{16}
$$

For completeness, before division by the rational pole coefficient, the bulk numerator factors as

$$
E^2-2U^2-UV
=-\frac{(A-B)^4(A^2-B)^2(B-1)^4(AB-1)^2}
{B^6(A-1)^2(A+1)^2(A^2+1)(A^2+A+1)^2}.
$$

The leading pole coefficient is
\(c_t(A,0)=-(1-A^4)(1-A)^2/(1-A^3)^2\), giving (16).

Fix a sufficiently large constant \(L=L(m,r)\). Theta products in (13) give

$$
\omega^3c_{k,n}
=\kappa(A,B)+O\!\left(e^{-\beta J/R}
+e^{-\beta(k-J)/R}\right)
\tag{17}
$$

when \(L\log k\le J\le k-L\log k\). At the lower edge \(0\le J\le L\log k\), the same products give

$$
\omega^3c_{k,n}
=\kappa_{\mathrm e}(A,B,Z)+O(k^C|P|).
\tag{18}
$$

Here and below the edge statement (18) is an absolute estimate; a separate argument is required if its rational term vanishes. A fixed power \(C\) suffices because \(|Z|^{-1}\) is polynomial in the edge range, \(|1-Z|\) is bounded below, and the finitely many flavor denominators are bounded away from zero. The transpose identity \(c_{k,n}=c_{k,k-n}\) handles the upper edge. It sends \(J>0\) to \(k-J\), while keeping \(J=0\) in that exact edge.

## Protected exact edge

The rational factor vanishes identically when \(J=0\) and \(5\mid\ell\): then \(B=1\) exactly, including the physical regulator. Define

$$
\boxed{
\mathscr P_k
=\{1\le n<k:k\mid (m/5)n\},
\qquad |\mathscr P_k|=\gcd(k,m/5)-1.
}
\tag{19}
$$

These are exactly those modes. Their number is bounded by \(m/5-1\).

For \(B=1\), the full Kronecker function, rather than (18), gives a normally convergent series. Put

$$
a_j=A^j+A^{-j},\qquad
L_j(A)=\frac{(A^j-1)^3(A^j+1)}{A^{2j}},
$$
$$
v_j=L_j(A)\,
\frac{P^j(Z-1)^2(1+P^j)}
{(1-P^j)(1-ZP^j)(Z-P^j)}.
\tag{20}
$$

Then the exact sums in (14) satisfy

$$
U=\sum_{j\ge1}v_j,\qquad
E=\sum_{j\ge1}a_jv_j,\qquad
V=\sum_{j\ge1}(a_j^2-2)v_j.
$$

For example, expansion of \(\mathcal L_P(X)-\Phi_P(X,Z)\), after its constant term, has coefficients

$$
X^j:\quad\frac{P^j(Z-1)}{(1-P^j)(1-ZP^j)},
\qquad
X^{-j}:\quad\frac{P^j(Z-1)}{(1-P^j)(Z-P^j)}.
$$

The four source multiplicities turn their difference into (20). It follows exactly that

$$
\boxed{
E^2-2U^2-UV
=-\sum_{1\le i<j}(a_i-a_j)^2v_iv_j.
}
\tag{21}
$$

The first term is \((i,j)=(1,2)\), of order \(P^3\). Define

$$
T(A,Z)=
-\frac{(A+A^{-1}-A^2-A^{-2})^2
L_1(A)L_2(A)(Z-1)^4}
{Z^2c_t(A,0)}.
\tag{22}
$$

At each primitive fifth root \(A_0\), all displayed flavor factors are nonzero. For protected modes, \(Z\) belongs to a fixed finite set of nonidentity roots of unity. Thus \(T\) and its inverse are uniformly bounded for this fixed cusp, and (14), (20), and (21) prove the complex asymptotic

$$
\boxed{
c_{k,n}=\omega^{-3}P^3T(A,Z)[1+O_{m,r}(P)],
\qquad n\in\mathscr P_k.
}
\tag{23}
$$

In particular these modes are nonzero. Their logarithmic sizes are

$$
\log|c_{k,n}|=-\frac{3\beta}{R}k+3\log k+O_{m,r}(1).
\tag{24}
$$

A first-order nome estimate for the entries would miss the cancellation of the order-\(P^2\) determinant. Equation (21) retains that cancellation and identifies the nonzero order-\(P^3\) term.

## Nonprotected bulk bound

In the five classes of \(\ell\bmod5\), the potentially small factors in (16) are respectively

| \(\ell\bmod5\) | Small factor | Leading magnitude |
| --- | --- | --- |
| \(0\) | \(B-1\) | \(t|\nu|\) |
| \(1\) | \(AB-1\) | \((1+t)|\nu|\) |
| \(2\) | none | a nonzero constant |
| \(3\) | \(B-A^2\) | \((2-t)|\nu|\) |
| \(4\) | \(B-A\) | \((1-t)|\nu|\) |

All other factors stay bounded above and away from zero. These estimates use the actual small complex \(\nu\); for bounded positive real \(q\), \(|e^{q\nu}-1|\asymp q|\nu|\).

In the bulk, \(t\) and \(1-t\) are at least \(1/k\). Therefore

$$
ck^{-8}\le |\kappa(A,B)|\le C.
\tag{25}
$$

Choose \(L\) so that \(\beta L/R>12\). Equation (17) is then a relative error tending to zero uniformly in the bulk. Since \(|\omega|^{-3}\asymp k^3\), (25) proves (5) there.

## Phase separation at the edge

Only one difference in (15) could produce an edge cancellation. Where its denominator is nonzero, write

$$
\mathcal R(A,B)
=\left[\frac{(B-A)(B-A^2)}{(AB-1)(A^2B-1)}\right]^2.
\tag{26}
$$

In the two potentially dangerous classes \(\ell\equiv3,4\pmod5\), the edge has \(t=O(\log k/k)\), and

$$
\mathcal R(A,B)=-\rho_{A_0,\ell}(t)\,\nu^2[1+O_{m,r}(k^{-1})],
\qquad 0<c\le\rho_{A_0,\ell}(t)\le C.
\tag{27}
$$

The coefficients are positive real. For \(B\to A_0\), the single small factor is \(B-A\); for \(B\to A_0^2\), it is \(B-A^2\). Writing the remaining unit-circle differences as \(2ie^{i\theta/2}\sin(\theta/2)\) shows that their squared ratio is negative real. This proves the sign in (27), including the factors \((1-t)^2\) or \((2-t)^2\).

Since \(\nu=-\beta/(18kw)\), the limiting phase of (27) is

$$
\chi_w=-\frac{\bar w}{w}.
\tag{28}
$$

There is a fixed angular separation between this phase and the actual phases of \(Z\) in the two dangerous classes.

To prove it, note first that

$$
D=75R=75r^2-15mr+2m^2\in\mathbb Z_{>0}.
$$

The unreduced spectral coordinate is \(-n/w\), and reducing it subtracts \(\ell\rho\). Since \(w\rho=a\tau+q\) for an integer \(q\), direct use of \(\operatorname{Re}\tau=-1/10\), \(|\tau|^2=2/75\), shows

$$
\operatorname{Re}\left(-\frac n w-\ell\rho\right)
\in\frac1{2D}\mathbb Z.
\tag{29}
$$

Thus the phase of \(Z\) belongs to a fixed finite group of roots of unity.

If \(\operatorname{Re}w\ne0\), then \(\chi_w\in\mathbb Q(\sqrt{-15})\) is not a root of unity. Indeed that quadratic field contains only \(\pm1\); \(\chi_w=1\) would require \(\operatorname{Re}w=0\), and \(\chi_w=-1\) would require \(\operatorname{Im}w=0\). Consequently the finite phase group in (29) stays a positive distance from (28).

If \(\operatorname{Re}w=0\), then \(\chi_w=1\), but (7) and (10) give the more precise phase

$$
Z/|Z|=e^{-2\pi ia\ell/m}.
$$

Since \(a\) is prime to \(m\), this is one only for \(\ell=0\) in the range \(0\le\ell<m\). Neither dangerous class has that value. Hence a positive separation exists in this case too.

The phase error in (27) is \(O(k^{-1})\), so it cannot remove this fixed separation. We obtain

$$
\boxed{
|\mathcal R(A,B)-Z|
\ge c_{m,r}\bigl(|\mathcal R(A,B)|+|Z|\bigr)
}
\tag{30}
$$

through the transition \(|Z|\asymp k^{-2}\).

The other classes are direct. In class \(0\), \(\mathcal R\to1\). If \(J>0\), \(|Z|\le e^{-\beta/R}<1\); the \(J=0\) case is exactly the protected set already treated. In classes \(1,2\), one of the factors in the second term of the bracket in (15) is small, while its first term stays away from zero. Therefore (15), (27), and (30) give, for every nonprotected lower-edge mode,

$$
ck^{-8}\le |\kappa_{\mathrm e}(A,B,Z)|\le C.
\tag{31}
$$

For example, in class \(0\) with \(J>0\), the smallest factor is \(|B-1|\asymp J/k^2\), accounting for the power eight in this coarse bound. The exponentially small error in (18) is a vanishing relative error in (31). Transpose symmetry covers the other edge. This proves (5) for all nonprotected characters and completes the nonvanishing proof.

## Product and scope

Each class \(\ell\bmod5\) contains \(k/5+O_m(1)\) modes. The powers of the small factors in (16) are \(4,2,0,2,4\). Since \(\log|\nu|=-\log k+O_{m,r}(1)\), their total contribution is

$$
-\frac{12}{5}k\log k+O_{m,r}(k).
$$

The additional sums of \(\log t\) and \(\log(1-t)\), omitting their exact protected zeros, are \(O_{m,r}(k)\): within each interval of constant \(\ell\), they are factorial products on an arithmetic progression. The factors \(1+t\), \(2-t\), and all nonresonant flavor factors contribute only \(O_{m,r}(k)\).

There are only \(O_{m,r}(\log k)\) edge modes. For nonprotected modes, the polynomial upper and lower bounds permit replacement of their actual logarithm by the bulk-factor logarithm at cost \(O_{m,r}((\log k)^2)\). The protected modes contribute \(O_{m,r}(k)\) by (24). Finally, the coordinate factor contributes

$$
-3(k-1)\log|\omega|=3k\log k+O_{m,r}(k).
$$

Adding these terms proves (1).

At zero regulator, the [exact cyclic theta product](finite-beta-cyclic-torsion-spectrum.md) instead gives the wall rate
\(-\beta/(9R)\) after division by \(N^2\). Equation (1) proves that this rate does not persist on the physical approach. The regulator lifts the bulk soft modes, while (23) retains the exceptional nome-dependent modes rather than deleting them.

The proof covers every fixed wall cusp and every admissible congruence subsequence in (2), including slopes growing proportionally to \(k\). Its phase margin in (30) is cusp dependent. Extending the result uniformly to growing \(m,r\) requires a quantitative treatment of that moving phase margin and the corresponding transition. No such extension, first-normal-jet estimate, or complete compact trace bound is asserted here.
