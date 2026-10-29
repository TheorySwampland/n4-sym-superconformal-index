# Normal determinant of a punctured isogeny grid

Date: 2026-10-28. Fourteenth analytic batch. Status: a new compact and transition normal-determinant theorem, with two explicit analytic anchors, awaiting independent review. The exploration entry, specified input, and fourteenth coordination were read in full. The completed standard determinant theorem is an input and is not rederived. No numerical scan, old proof rerun, report edit, or commit was used.

The normal determinant of the three-coset continuous family is not a principal minor of a standard Jacobian. Its exact three-by-three blocks nevertheless admit a dual elliptic symbol with a controlled nonzero pole residue. A second, physical-flavour pole supplies the anchor for every remaining soft block. A refined common real phase selection gives subquadratic inverse cost for the whole nonzero-character normal product in compact and transition quotient shapes. The deep-cusp normal product and the original component current remain separate.

## Physical family and punctured grid

Set $N=3m$ and retain the supporting family

\[
L=\log4,\qquad Q\asymp\log^2N,\qquad Q>53,\qquad Q\nmid N,
\qquad \delta=\frac{2L}{2Q-1},
\]
\[
\tau=-\frac5{24}+\frac{iQ\delta}{2\pi},\qquad
\alpha_*=-\frac{17}{36}+\frac{i\delta}{4\pi}+\frac1Q.
\tag{1}
\]

The exact torsion order of the centre is $T=144Q$. A final additional real phase will be selected below. It keeps $a=e^{2\pi i\alpha}$, $x=a^2$, $u=v=p/a$, $p=q=e^{2\pi i\tau}$ at the same radii and preserves the balance.

Let $H\subset E_\tau$ be any finite subgroup of order $m$. Put

\[
K=[2]^{-1}H,\qquad |K|=4m,\qquad S=K\setminus H,\qquad |S|=3m.
\tag{2}
\]

The three nonzero cosets of $H$ in $K$ form the $\xi=1$ fibre point of the quotient degree-three continuous component. Write

\[
L_H=\mathbb Z+\tau\mathbb Z+H
=\omega(\mathbb Z+\sigma\mathbb Z),
\qquad Y=\operatorname{Im}\sigma\ge\sqrt3/2,
\]
\[
z=\alpha_*/\omega\pmod{\mathbb Z+\sigma\mathbb Z}.
\tag{3}
\]

The order $d$ of $z$ divides $T$ and is divisible by $Q$. In particular $2z,4z,6z$ are all nonzero on the quotient. The original base torus stays in a fixed compact family and

\[
|\omega|\asymp(mY)^{-1/2}.
\tag{4}
\]

## Exact normal block

Let $\mathcal K_\alpha$ be the complete physical logarithmic pair kernel. For $\chi\in\widehat H$, choose an extension $\widetilde\chi$ to $K$. Let $t_1,t_2,t_3$ represent the three nonzero cosets, with their quotient coordinates the three nonidentity half-periods $w_1,w_2,w_3$ of $E_\sigma$.

Define

\[
\kappa_a=\sum_{h\in H}\mathcal K_\alpha(t_a+h),\qquad
b_a=\sum_{h\in H}\mathcal K_\alpha(t_a+h)
\widetilde\chi(t_a+h)^{-1},
\]
\[
h_\chi=\Lambda_{H,\chi},\qquad
s=\kappa_1+\kappa_2+\kappa_3,\qquad q=h_\chi+s.
\tag{5}
\]

The actual nonzero-character block on $S$ is

\[
\boxed{
B_\chi=
\begin{pmatrix}
q-\kappa_1&-b_3&-b_2\\
-b_3&q-\kappa_2&-b_1\\
-b_2&-b_1&q-\kappa_3
\end{pmatrix},\qquad \chi\ne1.}
\tag{6}
\]

Changing the extension conjugates this matrix by a diagonal sign matrix and does not change its determinant. The zero character contains the centre and the tangent direction of the continuous component and is retained in the residual two-variable current.

The full $K$ block has diagonal $q$ and the same off-diagonal entries. Removing the $H$ coset subtracts $\operatorname{diag}(\kappa_1,\kappa_2,\kappa_3)$ from its principal block. Therefore a bound for the complete standard determinant of $K$ does not by itself bound (6). This subtraction is essential.

The quotient fibre implies

\[
\kappa_1\kappa_2+\kappa_2\kappa_3+\kappa_3\kappa_1=0.
\tag{7}
\]

The determinant is explicitly

\[
\det B_\chi=q^3-sq^2-q\sum_a b_a^2
+\sum_a\kappa_ab_a^2-\kappa_1\kappa_2\kappa_3-2b_1b_2b_3.
\tag{8}
\]

The normal product to be controlled is

\[
\Delta_{H,\perp}(\alpha)=\prod_{\chi\in\widehat H\setminus\{1\}}
\det B_\chi(\alpha).
\tag{9}
\]

It contains all $3m-3$ nonzero-character directions of the actual rank-$3m$ Jacobian.

## Exact dual matrix symbol

Write $z=(A+B\sigma)/T$ in the quotient, keeping the unreduced torsion numerator when defining character phases. For a character with multipliers $e^{2\pi iu},e^{2\pi iv}$ on the quotient periods, set

\[
\eta=u\sigma-v,
\qquad
\xi=\exp[2\pi i(A_0u+B_0v)/T]\in\mu_T.
\tag{10}
\]

For $w=x_w+y_w\sigma$, define the completed Kronecker section

\[
F_w(\eta)=e^{2\pi iy_w\eta}
\frac{\theta_1'(0;\sigma)\theta_1(w+\eta;\sigma)}
{\theta_1(w;\sigma)\theta_1(\eta;\sigma)}.
\tag{11}
\]

It is unchanged by a period shift of $w$ with the corresponding change of $y_w$. Let $w_0=0$ and use the expression below only where its shifted arguments are regular. The complete twisted sums in (5), after multiplication by $2\pi i\omega$, are

\[
\boxed{
\mathfrak b_a(\eta)=
\xi^2F_{w_a+2z}(\eta)-\xi^{-2}F_{w_a-2z}(\eta)
-2\xi F_{w_a+z}(\eta)+2\xi^{-1}F_{w_a-z}(\eta).}
\tag{12}
\]

For the untwisted sums,

\[
\mathfrak k_a=
\widehat E_1(w_a+2z)-\widehat E_1(w_a-2z)
-2\widehat E_1(w_a+z)+2\widehat E_1(w_a-z),
\tag{13}
\]

where $\widehat E_1(w)=E_1(w)+2\pi i\operatorname{Im}w/Y$. Completion terms cancel in the balanced difference. With

\[
\mathfrak q=\sum_{a=0}^3\mathfrak k_a-\mathfrak b_0,
\]

the normalized block $\mathfrak B_\xi(\eta)$ is (6) with $q,b_a,\kappa_a$ replaced by $\mathfrak q,\mathfrak b_a,\mathfrak k_a$. Thus the exact actual sample is

\[
\boxed{\det B_\chi=(2\pi i\omega)^{-3}
D_{\xi_\chi}(\eta_\chi),\qquad
D_\xi(\eta)=\det\mathfrak B_\xi(\eta).}
\tag{14}
\]

Equation (12) follows from the completed twisted trace on $H$. The extension phase at $w_a$ cancels $e^{2\pi iuw_a}$, leaving $e^{2\pi iy_a\eta}$; the remaining flavour phase is exactly the one in (10). No winding constant is dropped.

## A genuine dual-pole anchor

At a dual lattice point $\lambda=s+t\sigma$, define

\[
\rho_z(\lambda)=e^{2\pi i(Bs-At)/T},\qquad
y=\xi\rho_z(\lambda),\qquad
C(y)=y^2-y^{-2}-2y+2y^{-1}.
\tag{15}
\]

The half-period multipliers $\rho_a(\lambda)$ are signs and satisfy $\rho_1\rho_2\rho_3=1$. After a diagonal sign conjugation, the matrix Laurent residue at that pole is

\[
\boxed{\operatorname{Res}\mathfrak B_\xi=-C(y)\mathbf1\mathbf1^{\mathsf T}.}
\tag{16}
\]

It has rank one. Consequently $D_\xi$ has at most a simple pole at every possible dual pole, even though it is a three-by-three determinant.

Translate the pole to zero and put $v=y+y^{-1}$. The regular coefficients of (12) are

\[
c_a(v)=(v^2-2)\widehat E_1(w_a+2z)
-2v\widehat E_1(w_a+z).
\tag{17}
\]

Let $M(v)$ be the resulting regular matrix. The complete determinant residue is

\[
-C(y)P(v),\qquad
P(v)=\mathbf1^{\mathsf T}\operatorname{adj}M(v)\mathbf1,
\qquad \deg P\le4.
\tag{18}
\]

This cofactor cannot be replaced by a scalar standard pole residue. Its highest coefficient is, however, explicit and nonzero. Put

\[
f_a=\widehat E_1(w_a+2z)-\widehat E_1(2z)
=\frac{\wp'(2z)}{2(\wp(2z)-e_a)},
\qquad e_a=\wp(w_a).
\tag{19}
\]

The half-period addition formula gives the second equality. The common $\widehat E_1(2z)$ term is a rank-one matrix and drops out of the cofactor on the plane orthogonal to $\mathbf1$. Thus

\[
[v^4]P(v)=-\sum_a f_a^2+2\sum_{a<b}f_af_b.
\]

Using $\wp'(u)^2=4\prod_a(\wp(u)-e_a)$ and the duplication identity gives

\[
\boxed{[v^4]P(v)=4[\wp(2z)-\wp(4z)].}
\tag{20}
\]

For example, if $X=\wp(2z)$ and $M=\wp''(2z)$, the left side is $12X-(M/\wp'(2z))^2$, while duplication makes this $4(X-\wp(4z))$.

The right side can vanish only when $2z\equiv\pm4z$, which would force the order of $z$ to divide six. The surviving $Q$-primary part excludes this. The theta product for the Weierstrass difference, together with torsion clearance of $2z$ and $6z$, gives uniformly on the reduced quotient family

\[
\boxed{|\wp(2z)-\wp(4z)|\ge cT^{-2}e^{-CY}.}
\tag{21}
\]

On a fixed compact quotient the exponential factor is an absolute constant. For general reduced height, the theta Green bounds contribute $e^{O(Y)}$ because the arguments $2z,4z,6z$ need only finitely many period shifts after $z$ is reduced. The poles in the denominator can only improve this lower bound.

The Laurent polynomial $-C(y)P(y+y^{-1})$ has degree at most six in both directions, with its $y^6$ coefficient equal to the negative of (20). The values $y$ at dual poles run through a coset of all $d$-th roots, and $d\ge Q>12$. Discrete Parseval therefore gives an actual pole whose determinant residue has modulus at least the lower bound in (21). This supplies a quantitative anchor for the complete determinant symbol.

## Minimal cover and hard normal product

For $\lambda\in\mathbb Z+\sigma\mathbb Z$, equation (12) gives

\[
\mathfrak B_\xi(\eta+\lambda)
=D_\lambda\mathfrak B_{\xi\rho_z(\lambda)}(\eta)D_\lambda,
\]

where $D_\lambda=\operatorname{diag}(\rho_1,\rho_2,\rho_3)$ and $D_\lambda^2=1$. Therefore

\[
\boxed{D_\xi(\eta+\lambda)=D_{\xi\rho_z(\lambda)}(\eta).}
\tag{22}
\]

The half-period signs disappear from the determinant. Its minimal cover is consequently $\mathbb C/\ker\rho_z$, of degree $d\le T$, rather than a necessary fourfold larger cover. Each symbol has at most $d$ simple poles. Sector translation leaves at most $T/d\le144$ sectors, so their total zero degree is at most $T$.

Distinct translated actual character samples have separation $c\sqrt{Y/m}$ on that cover. Its reduced height is at most $CdY$. The same explicit theta Green divisor calculation used for the scalar symbol, now with the actual residue anchor (21), proves the following new matrix-symbol estimate:

\[
\boxed{
\#\mathcal S_H\le T,\qquad
|\det B_\chi(\alpha_*)|
\ge c(mY)^{3/2}
\exp[-C\{T^2Y+T\log(mTY+e)\}]
\quad(\chi\notin\mathcal S_H\cup\{1\}).}
\tag{23}
\]

Here $\mathcal S_H$ is defined by the displayed threshold. The determinant's analytic prefactor is controlled by (18)–(21), not by a bare zero count. The full nonzero-character normal product still retains every exceptional block.

For $Y\le Y_*$, put

\[
E_*=C\{T^2Y_*+T\log(mTY_*+e)\}.
\tag{24}
\]

The complete hard product has inverse logarithmic cost at most $CmE_*$. In particular, for $Y_*=O(Q\log N)$ this is $O(N\log^7N)$.

## Exact finite-dilation formula

There is a useful full-source reduction for the remaining cusp analysis. Expand the actual determinant residue as

\[
-C(y)P(y+y^{-1})=\sum_{k=-6}^{6}r_k(z)y^k.
\tag{24a}
\]

It is odd under $y\mapsto y^{-1}$, so $r_{-k}=-r_k$ and $r_0=0$. Equation (20) fixes

\[
r_6(z)=-4[\wp(2z)-\wp(4z)].
\]

The determinant itself is Laurent polynomial of degree at most six in $\xi$. Its $\xi^k$ coefficient has flat dual multiplier $\rho_z^k$ by (22) and at most one simple pole on the base quotient torus. For $1\le|k|\le6$, the point $kz$ is not a period because the $Q$-primary order survives. Uniqueness of the completed Kronecker section therefore identifies that coefficient with $r_kF_{kz}$. The $\xi^0$ coefficient is a constant. At $\xi=1$, $\eta=0$, the regular matrix is the rank-one trivial-character block, so its determinant is zero and fixes this constant. The exact identity is

\[
\boxed{
D_\xi(\eta)=\sum_{k=1}^{6}r_k(z)
\left\{\xi^kF_{kz}(\eta)+\xi^{-k}F_{kz}(-\eta)
-2\widehat E_1(kz)\right\}.}
\tag{24b}
\]

Every alias remains in the Kronecker sections. The formula is not a trigonometric approximation. The coefficients are determined by the explicit quartic cofactor (17)–(18). In addition, $P(2)=0$ because the trivial-character regular block has rank one. Thus the residue has the extra factor $(y-1)^2$ beyond $C(y)$.

Equation (24b) reduces a cusp calculation to six complete dilation sections and finitely many crossed-strip walls. It does not itself bound cancellations among their leading terms. In particular it does not justify dropping the nome corrections in the quarter-strip regime described below.

## A physical-flavour anchor for every soft block

For fixed $H$ and $\chi\ne1$, the function $\alpha\mapsto\det B_\chi(\alpha)$ is elliptic on the original base torus. Its possible poles lie in

\[
[2]^{-1}K,
\]

a set of $16m$ points, and each has order at most three. Thus its total pole and zero degrees are at most $48m$.

At a point $h_0\in H$, every cross-coset $\kappa_a,b_a$ is regular: its shifted arguments remain in the nonzero coset $t_a+H$, while $\pm h_0,\pm2h_0\in H$. Only the common intra-orbit eigenvalue $h_\chi$ has a pole. Its exact physical residue is

\[
r_\chi(h_0)=-\frac{(\chi(h_0)-1)^4}{4\pi i\chi(h_0)^2}.
\]

Choose $h_0$ with $|\chi(h_0)-1|\ge\sqrt3$. Then

\[
\boxed{
B_\chi(\alpha)=\frac{r_\chi(h_0)}{\alpha-h_0}I_3+O(1),
\qquad
\det B_\chi(\alpha)=\frac{r_\chi(h_0)^3}{(\alpha-h_0)^3}
+O((\alpha-h_0)^{-2}),
\qquad |r_\chi(h_0)|\ge\frac9{4\pi}.}
\tag{25}
\]

Thus no nontrivial-character determinant is identically zero as a physical-flavour function. The leading coefficient in (25) is an actual uniform triple-pole anchor.

Distinct possible poles have separation $c/m$ on the fixed original torus. Applying the exact elliptic divisor identity with pole multiplicities gives

\[
\boxed{
\operatorname{dist}(\alpha,Z_{H,\chi})\ge\eta
\quad\Longrightarrow\quad
\log|\det B_\chi(\alpha)|
\ge-Cm\{\log(m+e)+\log(1/\eta)\}.}
\tag{26}
\]

The constant in the divisor factorization is controlled by (25) and the $c/m$ pole spacing. Moving zeros need not be torsion.

## Refined common phase selection

This section constructs a refinement of the common fine-phase choice. It is not a claim that every phase admitted by the earlier standard theorem automatically satisfies the new normal estimate.

The torsion centre has clearance $c/(mT)$ from the possible normal poles. On a fixed fraction of that disk, the complete kernel gives

\[
|B_{\chi,ab}|\le Cm^2T,
\qquad
|\partial_\alpha B_{\chi,ab}|\le Cm^3T^2,
\qquad
|\partial_\alpha\det B_\chi|\le Cm^7T^4.
\tag{27}
\]

Take

\[
r_*=(Cm^{10}T^6)^{-1}e^{-2E_*}.
\tag{28}
\]

Every hard determinant in (23) retains at least half its centre modulus on $|\alpha-\alpha_*|\le12r_*$. There are at most $m(1+\log m)$ subgroup labels of order $m$. Their retained soft zero divisors have total degree at most $48m^2T(1+\log m)$. Removing disks of radius

\[
\eta_*=
\frac{r_*}{C[1+m^2T(1+\log m)]}
\tag{29}
\]

around those zeros removes only a fixed small fraction of $[r_*/2,r_*]$. Equations (26), (28), and (29) bound every soft determinant at every remaining point by $\exp[-Cm(E_*+\log(mT+e))]$.

The same interval may be intersected with the earlier standard zero-avoidance and anchored deep-determinant exclusions. Their explicit total deleted length can be decreased by a fixed factor, and their logarithmic pressure cost is unchanged at the scales stated below. Thus there is one common real $t_N\in[r_*/2,r_*]$ preserving the complete standard theorem and simultaneously satisfying

\[
\boxed{
\max_{H:\,Y_H\le Y_*}
\log^+|\Delta_{H,\perp}(\alpha_*+t_N)|^{-1}
\le CmT\{E_*+\log(mT+e)\}.}
\tag{30}
\]

For the polylogarithmic transition cutoff $Y_*=O(Q\log N)$, this is

\[
\boxed{O(NQ^4\log N)=O(N\log^9N)=o(N^2).}
\tag{31}
\]

More generally, (30) is subquadratic whenever

\[
T^3Y_*=o(m).
\tag{32}
\]

For example, $Y_*=m/\log^K m$ with any fixed $K>6$ satisfies (32). The finer phase radius then has $\log(1/r_*)=O(m/\log^{K-4}m)$; the retained standard soft factors still have subquadratic cost because the same condition controls their additional zero-distance loss. The standard deep determinant is handled on that rescaled disk by its existing centre anchor, so its Cartan loss depends on $\log N$, not $\log(1/r_*)$.

Every nonzero-character direction is present in (30). The zero character and the actual continuous-component residue operation remain outside this normal product.

## Source and current consequence

The parent route's [exact periodic-source and isogeny calculation](nonstandard-isogeny-source.md) gives the punctured-grid anchor

\[
|\mathcal Z_S|^2=|\mathcal I_1|\,|\mathcal Z_K|\,|\mathcal Z_H|^2.
\tag{33}
\]

Its all-label numerator classification makes the full punctured source upper rate nonpositive. Combining (30) with (33) therefore controls the scalar source divided by the entire nonzero-character normal product for the stated compact and transition family.

The exact fibre divisor argument also gives the same $\mathfrak n(\xi)=(\xi+1)^2/\xi$ dependence for each normal block as in the horizontal cyclic family; the companion [subgroup-bethe-normal.md](subgroup-bethe-normal.md) records the general-subgroup identity. The [supporting cyclic calculation](nonstandard-elliptic-complement.md) retains the source/normal current and its lifted cocycle. A restriction to the fibre does not determine the first transverse jet required by an unsymmetrized excess residue. Nor does a normal determinant estimate assign the original winding, transport caps, or incidence differences.

No statement here sets those terms to zero. In particular, the newly evaluated original basic transport packet has a cap of rate $P_0$, so a componentwise zero-rate assertion for every original transport cap would be false in that decomposition.

## Deep-cusp limitation

It is not justified to extrapolate the simple horizontal asymptotic

\[
(1-a^r)^4\frac{1-(p/a^4)^r}{1-p^r}
\]

across every transformed flavour strip. The omitted nome terms are not relative errors when the transformed vertical flavour fraction exceeds $1/4$.

The issue is visible directly in a deep quotient cusp. For a fraction $1/4<\beta<1/2$, the leading untwisted half-period sums are proportional to $(1,-2,-2)$, while the interior complete-grid value gives $q\sim-2$. The leading punctured matrix then has diagonal proportional to $(-3,0,0)$. Two normal directions can therefore be controlled by exponentially small aliases over an extensive set of characters. Their product can have a quadratic cost. Torsion separation of a finite exceptional set is not a replacement for that bulk calculation.

Consequently the all-isogeny continuous-current problem needs a **joint** source-and-normal cusp asymptotic, with the crossed strips and their complete aliases retained. A negative source anchor alone does not establish that its normal denominator costs $o(N^2)$ in this range. The present theorem covers (32); it leaves the remaining very deep family and the entire original residual current unestimated.

The new completed result is the explicit matrix dual anchor (20), the physical triple-pole anchor (25), and the simultaneous full normal-product bound (30). These remove a genuine compact/transition obstruction without turning a local normal estimate into an original-index pressure theorem.
