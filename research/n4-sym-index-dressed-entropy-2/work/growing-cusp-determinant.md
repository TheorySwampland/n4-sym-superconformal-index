# Uniform determinant in a growing modular cusp

Date: 2026-10-28. Twelfth analytic batch. The exploration entry and eleventh continuation were reread in full. The fixed-cusp theorem, all-label numerator theorem, and finite-rank nonvanishing are inputs. No parameter scan or unchanged-proof rerun was used. New derivations await independent review.

The complete determinant now has a uniform subquadratic inverse cost on every sufficiently deep quotient cusp except the distinguished real wall at large transformed layer count. All cusp data may grow with rank. Off the wall there is an $O(N)$ logarithmic asymptotic; on every other exact wall a new arithmetic phase bound controls the full endpoint cancellation. A separate prime-selection argument controls a growing part of the distinguished wall. None of these results replaces the desired quadratic-scale bound with the earlier, much weaker generic arithmetic estimate.

## Physical determinant

Let $L=\log4$, and retain the rational supporting phase with

\[
\log^2N\le Q\le2\log^2N,\qquad Q>5\text{ prime},\qquad Q\nmid N,
\qquad \delta=\frac{2L}{2Q-1},
\]
\[
\tau=-\frac5{24}+iy,\qquad y=\frac{Q\delta}{2\pi},\qquad
\alpha=-\frac{17}{36}+\frac{i\delta}{4\pi}.
\tag{1}
\]

For $H=H_{m,n,r}$, $N=mn$, all actual characters and the full theta multiplier are retained. Write

\[
\mathscr D_H=\prod_{\chi\ne1}\Lambda_\chi,
\qquad
\mathcal B_H=(-1)^{N-1}\frac{\mathcal Z_H}{\mathscr D_H},
\qquad
H_N=(-1)^{N-1}N\mathscr D_H.
\tag{2}
\]

These are exactly the conventions of [the fixed-cusp determinant theorem](bethe-determinant-pressure.md). The numerator $\mathcal Z_H$ includes the original $SU(N)$ Cartan factor. No center, Weyl, raw Jacobian, or $N^{N-1}$ factor is removed from (2).

The [all-label numerator theorem](../tmp/tall-standard-numerator.md) applies to every prime in (1), not only the inherited least prime. It gives zero upper quadratic pressure for the absolute sum of all nonbasic $\mathcal Z_H$. Hence any family with a uniform subquadratic inverse cost can be transferred directly to complete grouped residues on the same regulator.

## Canonical quotient cusp

The quotient lattice of a standard subgroup is

\[
\mathcal L_H=\frac1m\mathbb Z+\frac{m\tau+r}{N}\mathbb Z,
\qquad \operatorname{covol}(\mathcal L_H)=\frac yN.
\tag{3}
\]

Choose a primitive vector

\[
v=\frac{C\tau+D}{N},\qquad
C=mh,\quad D=hr-bn,\quad \gcd(h,b)=1.
\tag{4}
\]

The real primitive direction $h=0$ is allowed. Set

\[
g=\gcd(C,D)>0,\qquad c=C/g,\quad d_0=D/g.
\tag{5}
\]

Since $g$ divides both $hN$ and $bN$, it divides $N$. Choose

\[
\gamma=\begin{pmatrix}a_0&b_0\\c&d_0\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z),
\quad w=c\tau+d_0,\quad R=|w|^2,
\quad\tau'=\gamma\tau,\quad\alpha'=\alpha/w.
\tag{6}
\]

The transformed subgroup is exactly $H_{M,g,r'}$, with $M=N/g$ and $0\le r'<g$. The character map is a bijection, retaining the shear carry. The quotient lattice after rescaling its real period has modulus $(M\tau'+r')/g$ and height

\[
\boxed{
Y=\frac{Ny}{g^2R}
=\frac{\operatorname{covol}(\mathcal L_H)}{|v|^2}
=\frac{MP'}{2\pi g},\qquad P'=-\log|e^{2\pi i\tau'}|=\frac{2\pi y}{R}.
}
\tag{7}
\]

Taking $v$ shortest makes this a reduced quotient height, with $Y\ge\sqrt3/2$. A shortest nonzero vector is primitive. Thus every standard label has such a representative, and a bounded quotient height describes the compact-shape regime. The choice need not be unique; the estimates below hold for any representative satisfying their hypotheses.

More generally, for any modular matrix (6), one can compute the transformed horizontal size without first choosing (4):

\[
M=\gcd(N,cn,d_0m-cr),\qquad g=N/M.
\tag{8}
\]

The full balanced kernel has weight one, so the determinant conversion is exact:

\[
\Lambda'_{\chi'}=w\Lambda_\chi,\qquad
\mathscr D_{H'}=w^{N-1}\mathscr D_H.
\tag{9}
\]

Since $\tau$ stays in a fixed compact subset of the upper half-plane,

\[
R\asymp c^2+d_0^2,\qquad R\ge r_0>0,\qquad P'\le C,
\tag{10}
\]

with absolute constants. In particular, a deep cusp constrains $g^2R=Ny/Y$, not $g$ alone. This is the growing-data version of the fixed rational-shear conversion.

## Complete off-wall theorem

The transformed flavor has rational vertical coefficient

\[
\boxed{
\beta_Q=\frac{17c}{36}+\frac{24d_0-5c}{48Q}.
}
\tag{11}
\]

Define the actual strip margin

\[
\eta=\min\{\operatorname{dist}(g\beta_Q,\mathbb Z),
\operatorname{dist}(2g\beta_Q,\mathbb Z)\}.
\tag{12}
\]

The new uniform result is

\[
\boxed{
Y\eta\ge4\log(N+e)\quad\Longrightarrow\quad
\log|\mathscr D_H|
=\frac{N-1}{2}\log\left(\frac{NY}{y}\right)+O(N).
}
\tag{13}
\]

The constant in $O(N)$ is absolute. It is independent of $m,n,r$, the modular matrix, the floor indices, the transformed shear, the nonzero strip margin, and the chosen prime. Every hard, winding, and soft eigenvalue is included. In particular the selected inverse determinants have uniform subquadratic logarithmic cost through every rank.

The [off-wall companion](../tmp/growing-cusp-offwall.md) proves (13) with the full product. The quantitative ingredients are recorded here because they are the new uniformity inputs.

Put $t=\{g\beta_Q\}$, $\eta_D=\min(t,1-t)$, and $\eta_E=|1-2t|$. Then $\eta=\min(\eta_D,\eta_E)$ and $2\eta_D+\eta_E=1$. After the exact floor shifts, the factor for every positive horizontal harmonic is

\[
F_{\ell,\nu}
=\sigma\frac{(1-D^\ell\zeta_\nu^j)^2(1-E^\ell\zeta_\nu^k)}
{1-(p')^{\ell/g}\zeta_\nu},\qquad
D^2E=(p')^{1/g},\quad 2j+k=1,
\tag{14}
\]
\[
-\log|D|=\frac{P'\eta_D}{g},\qquad
-\log|E|=\frac{P'\eta_E}{g}.
\]

The absolute sizes of the floor indices do not enter. Set $s=P'\eta/g$, so the full alias decay is

\[
e^{-Ms}=e^{-2\pi Y\eta}.
\]

The relative error after multiplying all characters is bounded by

\[
\mathcal E\le C N\left(1+g+\frac{g}{P'\eta}\right)^8e^{-2\pi Y\eta}.
\tag{15}
\]

Under (13), the polynomial factor is at most $CN^9$, while the exponential is at most $(N+e)^{-8\pi}$. Thus $\mathcal E=O(N^{-16})$. This is a quantitative alias estimate, not an appeal to finite-rank nonvanishing.

For $d_j=\gcd(g,j)$ and $d_k=\gcd(g,k)$, the complete hard Euler product has logarithmic modulus at most

\[
\frac C{P'}\left(\frac{d_j^2}{\eta_D}+\frac{d_k^2}{\eta_E}+1\right)
\le\frac{CN}{Y\eta}.
\tag{16}
\]

Only $d_j,d_k\le g$ is used. The earlier $\gcd<Q$ estimate is not assumed after a growing modular transformation.

There are $d_j-1$ and $d_k-1$ soft vertical modes. Their exact first nonzero aliases are proportional to $E^M$ and $D^M$, respectively, with uniform relative errors. Their total radial loss is at most $MP'$, and all winding and trigonometric factors cost at most $Cg\log(g+1)$. Thus the complete estimate before simplifying is

\[
\left|\log|\mathscr D_H|-
\frac{N-1}{2}\log\left(\frac{NY}{y}\right)\right|
\le C\left(MP'+g\log(g+1)+\frac{N}{Y\eta}+\mathcal E\right).
\tag{17}
\]

Equation (10) and $Y\eta\ge4\log(N+e)$ make its right side $O(N)$. The leading normalization uses the exact identity $M/\sqrt R=\sqrt{NY/y}$.

### Arithmetic range

Every nonzero margin in (12) is at least $1/(144Q)$. Consequently the simple sufficient range is

\[
\boxed{Y\ge576Q\log(N+e),\qquad\eta>0.}
\tag{18}
\]

This holds for every allowed prime, including both the inherited least-prime rule and the modified selection below. It allows all cusp data to grow, subject only to the actual quotient-height condition.

Write $K_0=24d_0-5c$. An exact wall requires $Q\mid K_0$, because $Q\nmid g$. The divisibility alone is not sufficient. If $K_0=QT$, then

\[
\beta_Q=\frac{68c+3T}{144},
\qquad \eta=0\ \Longleftrightarrow\ 72\mid g(68c+3T).
\tag{19}
\]

If $Q\mid K_0$ but the last divisibility fails, the margin is at least $1/144$, and $Y\ge576\log(N+e)$ already suffices. Exact walls are kept as separate cases rather than being estimated by a zero margin.

## Complete nonzero-direction wall

Suppose the representative has an exact strip wall, $\eta=0$, but

\[
K_0=24d_0-5c\ne0.
\]

For every allowed prime, the following uniform estimate holds at all sufficiently large ranks:

\[
\boxed{
Y\ge576Q\log(N+e)\quad\Longrightarrow\quad
\log|\mathscr D_H|
\ge\frac{N-1}{2}\log\left(\frac{NY}{y}\right)
-C\left(\frac{N^2}{Qg^2}+N\log(NQ+e)\right).
}
\tag{19a}
\]

Here $C$ is absolute and effective. It does not depend on the modular direction, transformed layer count, shear, or prime. The inverse cost is $o(N^2)$. The proof uses the actual sums, with no theta factor removed because its cusp limit vanishes.

### Arithmetic phase separation

After reversing the modular vector if necessary, take $c>0$. The transformed nome has

\[
\tau'=\frac{a_0}{c}-\frac1{c(K_0/24+icy)}.
\]

For a nonvertical endpoint, $1\le b_1<M$, $0\le\nu<g$, put

\[
z=(p')^{b_1/g}e^{-2\pi i\nu/g}.
\]

Its phase satisfies the exact relation

\[
\frac{\arg z}{2\pi}
\equiv\frac{a_0b_1-c\nu}{cg}
-\frac{b_1K_0}{24cgR}\pmod{\mathbb Z}.
\tag{19b}
\]

The [phase companion](../tmp/growing-cusp-phase.md) proves, uniformly whenever $Y\ge1$,

\[
\boxed{\left|1-\frac z{|z|}\right|\ge C_1(NQ+e)^{-C_2},\qquad K_0\ne0,}
\tag{19c}
\]

with effective absolute constants. This is separation from the positive ray, not a claim about $|\sin\arg z|$; negative real endpoints are harmless. At a vertical endpoint $b_1=0$, $\nu\ne0$, the elementary root bound supplies $|1-z|\ge c/g$ instead.

The primary arithmetic input is [Waldschmidt, *A lower bound for linear forms in logarithms*, Acta Arithmetica 37 (1980), main theorem, pp. 257–258](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37125.pdf). Its coefficients may be algebraic. Applied to the fixed logarithms $\log4$ and $\log(-1)=i\pi$, in the quadratic coefficient field $\mathbb Q(\sqrt{-r})$, it gives

\[
|\log4-\pi\sqrt r|\ge\exp[-C(1+h(r))],\qquad r\in\mathbb Q_{>0}.
\tag{19d}
\]

The form is nonzero by Gelfond–Schneider. The phase relation (19b), after subtracting its nearest integer, reduces to the distance between $(\log4/\pi)^2$ and a rational number of logarithmic height $O(\log(NQ+e))$. Indeed $g^2R\le CN$, so $c,|K_0|\le C\sqrt N$ and all integers in that reduction have polynomial size. Thus (19d) proves (19c). The companion records the theorem's parameters and the complete height reduction. There is no growing-degree modular norm or unspecified constant depending on $Q$.

### Wall torsion and sparse soft set

The horizontal transformed flavor coefficient is

\[
A'=-\frac{17a_0}{36}+\frac J{48Q},\qquad
J=5a_0-24b_0,
\qquad a_0K_0+cJ=24.
\tag{19e}
\]

The wall condition forces $Q\mid K_0$. Since $Q>5$ and the modular matrix is primitive, (19e) implies $Q\nmid J$. Also $Q\nmid M,g$. Every relevant unit factor and character phase is a root of unity of order dividing $144Qg$, and its nontrivial $Q$-part is retained.

At an integer wall $g\beta_Q=B\in\mathbb Z$, choose the adjacent chamber with $\sigma=1$. Then

\[
|D|=1,\qquad D=e^{2\pi iA'},\qquad
E=(p')^{1/g}/D^2,\qquad j=-B,\quad k=2B+1.
\]

At a half-integer wall $g\beta_Q=B+1/2$, choose the other adjacent open chamber with $\sigma=1$. Then

\[
|E|=1,\qquad E=e^{-4\pi iA'},\qquad
|D|=e^{-P'/(2g)},\qquad j=-B,\quad k=2B+1.
\]

In both cases $D^2E=(p')^{1/g}$ and $2j+k=1$. The unit factor's full horizontal alias $U$ is not one; at the integer wall it is also not minus one. Nonzero root differences have modulus at least $c/(Qg)$.

The two soft equations are $A=1$ and $A=U$, where $A$ is the corresponding unit harmonic at character $(b_1,\nu)$. Equation (19e) implies

\[
A=1\ \Longrightarrow\ Q\mid b_1,
\qquad A=U\ \Longrightarrow\ Q\mid(M-b_1).
\tag{19f}
\]

There are therefore at most $C(N/Q+g)$ soft modes, including the vertical characters. This count remains valid for all growing floor indices and shears.

### Integer wall: complete sum

Set $\zeta_\nu=e^{-2\pi i\nu/g}$ and

\[
A=D^{b_1}\zeta_\nu^j,\quad U=D^M\zeta_{-r'}^j,\quad
z=(p')^{b_1/g}\zeta_\nu,\quad q_0=(p')^{M/g}\zeta_{-r'}.
\]

The full harmonic has the exact decomposition

\[
\Phi_{\ell,\nu}=2V-V^2+\mathcal R(Z,V),\qquad
\mathcal R(Z,V)=\frac{ZC(V)}{1-Z},\qquad
C(V)=-\frac{(V-1)^3(V+1)}{V^2}.
\]

Here $V=D^\ell\zeta_\nu^j$ and $Z=(p')^{\ell/g}\zeta_\nu$. Resumming the nondecaying terms gives the exact full eigenvalue

\[
\begin{aligned}
\frac{\Lambda'_{b_1,\nu}}M
={}&\frac{(A-1)^2(A-U)^2}{A^2(1-U^2)}
+2\sum_{h\ge1}\mathcal R(q_0^h,U^h)\\
&-\sum_{h\ge0}\mathcal R(zq_0^h,AU^h)
-\sum_{h\ge1}\mathcal R(z^{-1}q_0^h,A^{-1}U^h).
\end{aligned}
\tag{19g}
\]

The absolutely convergent remainder retains every alias. The same formula includes $b_1=0$, $\nu\ne0$, through the complete zero-harmonic winding identity.

For $A=1$, its remaining bracket factors exactly as

\[
-\frac{(z-1)^2}{z}
\sum_{h\ge1}C(U^h)
\frac{q_0^h(1+q_0^h)}
{(1-q_0^h)(1-zq_0^h)(1-q_0^h/z)}.
\tag{19h}
\]

Since $|C(U^h)|\le h^3|C(U)|$, the first harmonic has a uniform relative tail $O(|q_0|)$. The potentially small first denominator moves into the numerator of the higher-harmonic ratio. Geometry gives $P'/g\ge c/N$, so $|1-z|\ge c/N$ for a horizontal endpoint; the vertical bound follows from root spacing. Consequently each such soft mode is bounded below by $M(NQ)^{-C}\exp[-P'(M-b_1)/g]$. The $A=U$ set follows by character inversion, with exponent $P'b_1/g$.

Hard interior modes follow from the bulk factor in (19g), once $(P'/g)\min(b_1,M-b_1)\ge C\log(NQ)$. Near one endpoint, keep its entire first remainder. The leading expression is exactly

\[
\frac{(A-1)^2}{A^2}
\frac{(A-U)^2-z(1-AU)^2}{(1-U^2)(1-z)}.
\tag{19i}
\]

For unit $A,U$, the ratio $(A-U)^2/(1-AU)^2$ is nonnegative real when defined. Equation (19c) and root separation therefore bound (19i) below by a fixed inverse power of $NQ$. If $1-AU=0$, its second term is absent and the bound is immediate. All omitted opposite-end aliases are $\operatorname{poly}(N,Q)e^{-cY}$ and are absorbed under the deep-cusp hypothesis. The other endpoint follows by character inversion.

### Half-integer wall: complete sum

The [half-wall companion](../tmp/growing-cusp-halfwall.md) gives the full uniform argument. Its exact harmonic decomposition is

\[
\Phi_{\ell,\nu}=W+\mathcal R(V,W),\qquad
\mathcal R(V,W)=\frac{V(1-W)[2-V(1+W)]}{1-WV^2}.
\tag{19j}
\]

Here $V=D^\ell\zeta_\nu^j$ and $W=E^\ell\zeta_\nu^k$. Put

\[
v_0=D^M\zeta_{-r'}^j,\quad U=E^M\zeta_{-r'}^k,\qquad
V=D^{b_1}\zeta_\nu^j,\quad A=E^{b_1}\zeta_\nu^k.
\]

The nondecaying bulk is $(1-A)(1-U/A)/(1-U)$; its three complete remainder sums have arguments $(v_0^h,U^h)$, $(Vv_0^h,AU^h)$, and $(V^{-1}v_0^h,A^{-1}U^h)$.

For $A=1$, expand (19j) while preserving every exact symmetric monomial factor $2-V^\ell-V^{-\ell}=-(V^\ell-1)^2/V^\ell$. If $|V|\ge|v_0|^{1/2}$, this retains the first nonzero factor $(V-1)^2$ and gives a relative error $O(|v_0|^{1/2})$. If $|V|<|v_0|^{1/2}$, keep the full first opposite-end rational term, whose modulus is at least $|1-U||v_0/V|(1-|v_0/V|)$. Its relative error is $O(N|v_0|^{1/2})$. Both regions yield

\[
|\Lambda'_{b_1,\nu}|\ge
\frac{cM}{QgN^2}\exp\left[-\frac{P'(M-b_1)}{2g}\right]
\quad(A=1),
\tag{19k}
\]

and character inversion gives the analogous $A=U$ bound. Vertical soft characters remain in the first region and have nonzero $(V-1)^2$ by $2j+k=1$.

For a hard endpoint, keeping its whole first remainder gives

\[
\frac{(1-A)[(1-V)^2-(U/A)(1-AV)^2]}
{(1-U)(1-AV^2)}.
\tag{19l}
\]

The inner numerator satisfies the exact geometric lower bound

\[
\left|(1-V)^2-(U/A)(1-AV)^2\right|
\ge2|1-A||V|\left|\sin\frac{\arg(AV^2)}2\right|.
\]

But $AV^2=(p')^{b_1/g}\zeta_\nu$ is precisely the phase in (19c). On the endpoint window, $|V|$ is itself bounded below by a fixed inverse power of $NQ$. Thus every hard endpoint has polynomial separation, including its full opposite-end error. Vertical hard characters have $AV^2=\zeta_\nu\ne1$ and use elementary root separation. A half-integer wall cannot have $K_0=0$, because then $\beta_Q=34/3$ and $g\beta_Q$ is never half-integral.

### Full wall product

In both wall types every hard mode costs $O(\log(NQ))$ beyond its explicit factor $M$. By (19f), the total radial cost of all soft modes is at most

\[
C\left(\frac NQ+g\right)\frac{MP'}g
\le C\left(\frac{N^2}{Qg^2}+\frac Ng\right),
\tag{19m}
\]

using $P'\le C$. All their remaining factors cost $O(N\log(NQ))$. Finally divide by the exact modular weight $w^{N-1}$ in (9), and use $M/\sqrt R=\sqrt{NY/y}$. This proves (19a). The new arithmetic input controls a genuine cancellation in each remaining hard endpoint; it is not a lower bound obtained by taking absolute values of separate summands.

## Growing distinguished wall on one selected prime

The exact wall with $K_0=0$ has primitive modular direction $(c,d_0)=(24,5)$, after reversing the vector if needed. Its transformed vertical flavor fraction is $1/3$. The wall therefore occurs precisely when $3\mid g$.

The fixed-$g$ endpoint proof used a minimum over finitely many analytic types. That minimum cannot be used uniformly when $g$ grows. The [growing-wall companion](../tmp/growing-cusp-wall.md) replaces it by a derivative bound and a simultaneous prime-selection argument.

Set

\[
R_N=\log^2N,\qquad
G_N=\left\lfloor\left(\frac{R_N}{(\log R_N)^4}\right)^{1/3}\right\rfloor.
\tag{20}
\]

One can select a single prime $Q_N\in[R_N,2R_N]$, $Q_N\nmid N$, such that every transformed standard label

\[
(M,g,r'),\qquad Mg=N,\qquad3\mid g,\quad g\le G_N,
\quad0\le r'<g
\]

satisfies the uniform bound

\[
\boxed{
\log|\mathscr D_H|
\ge (N-1)\log(N/g)
-C\left(\frac{N^2}{Q_Ng^2}+N\log R_N\right).
}
\tag{21}
\]

The constant is absolute. Every horizontal, vertical, hard, and soft character is present. The complete nonbasic residue sum over this family has zero upper quadratic pressure.

This is a new regulator selection. It is not a theorem for the old least prime that merely avoids dividing $N$. Both selections obey (1), so the previously established numerator and basic-residue theorems remain available on the new choice.

### Exact endpoint count and drift

Under $\gamma=\left(\begin{smallmatrix}5&1\\24&5\end{smallmatrix}\right)$, write $a=\pi^2/(6L)$. The only cancellation-sensitive hard endpoints have

\[
b_1=24s,\qquad
A=e^{\pi is/Q},\quad U=e^{2\pi it/(144Q)},\quad
z=\exp\left[-\frac{as}{g}\left(1-\frac1{2Q}\right)\right].
\tag{22}
\]

The exact aliases and elementary root separation restrict them to

\[
1\le s\le Cg\log(g+2),\qquad |t|\le Cg\log(g+2).
\tag{23}
\]

Thus at most $Cg^2\log^2(g+2)$ endpoint types occur for each $g$, allowing every possible residue class and shear. No parameter sampling is involved.

For $t\ne\pm72s$, put

\[
F_{s,t}(\varepsilon)=
\frac{\sin^2[\pi(s-t/72)\varepsilon/2]}
{\sin^2[\pi(s+t/72)\varepsilon/2]},
\]
\[
\mathcal A_{g,s,t}(Q)=\log F_{s,t}(1/Q)
+\frac{as}{g}\left(1-\frac1{2Q}\right).
\tag{24}
\]

The omitted values are the already treated soft equation or a noncancelling denominator. Uniformly for $g\le G_N$ and real $Q\in[R_N,2R_N]$, the difference of the two $x\cot x$ expansions gives

\[
\left|\frac d{d\varepsilon}\log F_{s,t}(\varepsilon)\right|
\le C s|t|\varepsilon.
\]

Since $G_N^2\log(G_N+2)=o(R_N)$, this proves

\[
\boxed{\mathcal A'_{g,s,t}(Q)\ge\frac{as}{16gR_N^2}>0.}
\tag{25}
\]

Exclude $|\mathcal A_{g,s,t}(Q)|<a/(256G_NR_N^2)$ for every type in (23). Each excluded interval has length at most $g/(8G_Ns)\le1/8$, so contains at most one integer prime. Across all $g\le G_N$, at most

\[
CG_N^3\log^2(G_N+2)=O\left(\frac{R_N}{(\log R_N)^2}\right)
\]

primes are removed. The interval contains $\gg R_N/\log R_N$ primes, and at most $\log N/\log R_N$ of them divide $N$. Hence a prime remains through every sufficiently large integer rank.

Choose the least remaining prime. On it, every hard endpoint has an explicit lower bound by a fixed power of $R_N^{-1}$ and $(g+2)^{-1}$; there is no unknown minimum over limiting constants. The exponentially small opposite-end alias is negligible uniformly for $g\le G_N$.

The soft equations require $Q\mid b_1$ or $Q\mid(M-b_1)$, so there are at most $C(N/Q+g)$ soft modes. Their exact first surviving aliases have total radial loss at most $C[N^2/(Qg^2)+N/g]$. Their prefactors and all hard modes cost $O(N\log R_N)$. The fixed modular weight contributes only $O(N)$. This proves (21).

## Remaining range

The off-wall theorem (13) controls all growing cusp data with the stated intrinsic margin. Its simple version (18), together with the complete nonzero-direction wall theorem (19a), controls every quotient representative with

\[
Y\ge576Q\log(N+e)
\]

except the distinguished wall $K_0=0$, $3\mid g$. On the newly selected prime, (21) controls that wall as well for $g\le G_N$.

Thus, using a shortest quotient representative, the unestimated standard family is contained in the union of the bounded-to-polylogarithmic transition region $Y<576Q\log(N+e)$ and the distinguished real wall with $g>G_N$. The stronger intrinsic condition (13) already removes some labels from that transition region. Constants from the fixed-cusp proof are not silently used in either remaining growing family.

The outstanding large-$g$ real wall has truly positive-real endpoint phases. Its comparison involves a trigonometric algebraic value and $\exp[-\pi^2s/(6gL)(1-1/(2Q))]$. The linear-logarithm phase lemma does not apply to that comparison: it must not be reinterpreted as an estimate for the nonlinear expression $L\log(\text{algebraic})-\pi^2$. The finite prime-exclusion count used above is sufficient only in its stated range (20).

The new choice of prime is not silently identified with the old least-prime regulator. No inverse bound is inferred merely from nonvanishing, and the earlier generic arithmetic bound is not used as a quadratic-scale substitute. No actual sequence obstructing a full subquadratic inverse bound is constructed.

Any complete nonbasic residue cap obtained here concerns only the corresponding actual grouped standard terms. Original-cycle incidence, nonstandard and continuous components, scalar contacts, and original four-charge coefficient extraction remain separate. No full-index pressure or universal entropy conclusion is asserted.
