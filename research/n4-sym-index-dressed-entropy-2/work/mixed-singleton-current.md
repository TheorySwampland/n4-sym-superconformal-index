# Mixed singleton current

Date: 2026-10-28. Thirteenth analytic batch. **The complete mixed-length scalar integral is now bounded, including every singleton occupation and every prescribed contact endpoint. A shrinking non-clock graph then gives an all-transverse-phase pressure curve for the complete family with singleton density at most \(\rho\), preserving arbitrary original radial Gaussian masks and every first-mode Poisson degree.** At the native \(t=1/4\) phase, the entire \(n_1\le N/12\) family has cap \(9/500<12/625\); the larger \(n_1\le N/9\) family still has cap \(53/2000<27/1000\). One exact complementary occupation current remains.

This is a new derivation. The accepted input from [nonclock-contact-current.md](nonclock-contact-current.md) is its complete relative-chain identity and no-singleton theorem. Its later mixed-length and small-singleton paragraphs were exploratory and are not used as input here. The old file is unchanged. The new derivation awaits independent review.

## Original current and shrinking graph

Let
\[
x=e^{-\delta+i\alpha},\qquad
\alpha=\sigma\frac{\pi}{2}+\eta,\qquad
\sigma\in\{1,-1\},\qquad |\eta|\le\delta/4,
\]
\[
|u|=|v|=|p|=t\le1/4,\qquad q=xuv/p,
\qquad
g_m=(1-x^m)\left[
1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}
\right].
\tag{1}
\]
Every transverse phase is free. Assume
\[
\delta=\delta_N\longrightarrow0,\qquad
\log(\delta_N^{-1})=o(N),\qquad
\varepsilon_N=\min\{1/200,\sqrt{\delta_N}\}.
\tag{2}
\]
In particular, the inherited \(\delta_N=1/\log(N+e)\) is allowed. Eventually
\(10\delta<\varepsilon\le1/200\), \(\varepsilon\to0\), and
\(\delta/\varepsilon\to0\).

Use the graph
\[
z_\tau(\theta)=e^{i\theta+\sigma\tau\sin\theta},
\qquad0\le\tau\le\varepsilon.
\tag{3}
\]
For a length \(L\) root, its domain is
\[
A_L(\tau)=
\left\{\theta:
\sigma\tau[\sin\theta-\sin(\theta+j\alpha)]>j\delta
\quad(1\le j<L)\right\},\qquad A_1=\mathbb T.
\tag{4}
\]
The accepted relative-chain identity is parameterized by \(\tau\), so it may be stopped at the smaller value \(\varepsilon_N\). Its contacts, residue orientations, and canonical coefficient are unchanged. A fifth prefix is impossible because
\[
\sigma\tau[\sin\theta-\sin(\theta+4\alpha)]
\le4\varepsilon|\eta|<4\delta.
\tag{5}
\]
Thus only \(L=1,2,3,4\) occur. Every actual particle in a surviving string satisfies
\[
-\varepsilon\le\log|x^jz_\varepsilon(\theta)|\le\varepsilon.
\tag{6}
\]
The lower inequality is exactly the corresponding internal-prefix condition, and the upper one follows from its root height and \(j\delta\ge0\). In particular no regular-source pole is crossed.

Put \(G=\sum_m g_m/m\) and \(E_N=N(N-1)/2\). With a finite source cutoff first, angular balancing gives
\[
w(z;Z)=
\exp\sum_{m\ge1}\sqrt{g_m/m}
 \left(Z_mz^m+\overline Z_mz^{-m}\right),
\qquad
w_L(z)=\prod_{j=0}^{L-1}w(x^jz).
\tag{7}
\]
Balancing is performed inside the entire periodic Gaussian-angle integral; the original radii and any mask depending on those radii remain unchanged.

Let \(\chi((|Z_m|)_m)\) be any bounded original radial mask, \(|\chi|\le1\), possibly depending on rank and external phase. For an entire symmetric insertion \(F\), the exact accepted identity is
\[
\begin{split}
I_N[\chi;F]
={}&(1-x)e^{-G}x^{-E_N}
\sum_{\ell=1}^N\frac{(-1)^{N-\ell}}{\ell!}
\sum_{\substack{L_a\in\{1,2,3,4\}\\\sum_aL_a=N}}
\int_{\prod_a A_{L_a}(\varepsilon)}
\det\left[\frac1{1-x^{L_a}z_a/z_b}\right]\\
&\hspace{18mm}\times
\mathbb E\!\left[\chi F(\mathcal P_{\boldsymbol L})
 \prod_aw_{L_a}(z_a)\right]
\prod_a\frac{dz_a}{2\pi iz_a},
\qquad
\mathcal P_{\boldsymbol L}=\{x^jz_a:0\le j<L_a\}.
\end{split}
\tag{8}
\]
The mixed terms initially have the grouped relative-cycle endpoint prescription. The next section proves their absolute integrability and identifies the prescribed values with their ordinary terminal integral values.

The negative-quarter statement is direct. Replacing \(\theta\) by \(-\theta\) maps its scalar geometry to the positive-quarter geometry with \(\eta\) replaced by \(-\eta\). No Gaussian mask or physical source is conjugated.

## Complete mixed scalar integral

The following bound holds uniformly under \(10\delta<\varepsilon\le1/200\), for all sufficiently small \(\delta\), every length list, and both signs in (1):
\[
\boxed{
\int_{\prod A_{L_a}(\varepsilon)}
\left|\det\left[\frac1{1-x^{L_a}z_a/z_b}\right]\right|
\prod_a\frac{|dz_a|}{2\pi|z_a|}
\le\ell!\left(\frac{C}{\varepsilon\delta}\right)^\ell.
}
\tag{9}
\]
Here \(C\) is independent of \(N,\ell,\delta,\varepsilon\), and all transverse phases.

It suffices to prove this for \(\sigma=1\). In one determinant permutation, call an edge \(a\to b\) small if
\[
|1-x^{L_a}z_a/z_b|<\delta/1000.
\tag{10}
\]
A small edge implies
\[
\theta_b=\theta_a+L_a\alpha+e,\quad |e|\le\delta/500,
\qquad
\left|-L_a\delta+
 \varepsilon(\sin\theta_a-\sin\theta_b)\right|\le\delta/500.
\tag{11}
\]

First, a small edge cannot join two nonsingleton centers. Every such root obeys
\[
D_\alpha(\theta):=\sin\theta-\sin(\theta+\alpha)>\delta/\varepsilon.
\tag{12}
\]
For a length-two row, (11) would make the sum of the two values in (12) at most \(6|\eta|+2|e|\), contradicting (12). For a length-three row, put
\(d_3=\sin\theta_a-\sin(\theta_a+3\alpha)\).
The target inequality (12) gives
\(d_3<-\delta/\varepsilon+4|\eta|+2|e|\), whereas the modulus equation requires
\(\varepsilon d_3=3\delta+O(\delta/500+\varepsilon|e|)\).
A length-four row cannot have any small edge, even to a singleton: its phase differs from a complete turn by at most \(4|\eta|+|e|\), leaving its \(4\delta\) radial gap.

It follows that two consecutive small edges could only have row-length pair
\[
(1,1),\quad(1,2),\quad(2,1),\quad(1,3),\quad(3,1).
\tag{13}
\]
For the first three pairs, using (11) twice and replacing \(\alpha\) by \(\pi/2\) gives the following two real equations, each with error at most \(\delta/50\):
\[
\begin{array}{c|c}
(A,B)&\text{equations}\\ \hline
(1,1)&\varepsilon(\sin\theta-\cos\theta)=\delta,\
       \varepsilon(\cos\theta+\sin\theta)=\delta\\
(1,2)&\varepsilon(\sin\theta-\cos\theta)=\delta,\
       2\varepsilon\cos\theta=2\delta\\
(2,1)&2\varepsilon\sin\theta=2\delta,\
       \varepsilon(\cos\theta-\sin\theta)=\delta .
\end{array}
\tag{14}
\]
The errors include both small-edge logarithms and the phase displacement
\(\varepsilon|\eta|\); the stated \(1/50\) bound is conservative for \(\varepsilon\le1/200\).
These equations would put \((\sin\theta,\cos\theta)\) within
\(0.04\,\delta/\varepsilon\) of, respectively,
\[
\frac{\delta}{\varepsilon}(1,0),\qquad
\frac{\delta}{\varepsilon}(2,1),\qquad
\frac{\delta}{\varepsilon}(1,2).
\]
This contradicts unit norm when \(\varepsilon>10\delta\).
For \((1,3)\) and \((3,1)\), multiply the two small contacts. Their total phase differs from a complete turn by at most \(4|\eta|+\delta/250\), so the graph height difference is at most
\(\varepsilon(4|\eta|+\delta/250)\). It cannot supply their total radial difference \(4\delta+O(\delta/250)\).

Consequently the small edges form a matching of disjoint integration-variable pairs. This includes permutation cycles of length two; a diagonal edge is never small.

For \(A=1,2,3\), the single-kernel estimate on the entire graph is
\[
\int_{\Gamma_\varepsilon}\!\int_{\Gamma_\varepsilon}
\frac{|dz|\,|dw|}{(2\pi)^2|z|\,|w|}
\frac1{|1-x^Az/w|}
\le C/\varepsilon.
\tag{15}
\]
Here is an explicit local argument. Set
\(d=\arg w-\arg z-A\alpha\) and
\[
b(\theta,d)=-A\delta+
 \varepsilon\{\sin\theta-\sin(\theta+A\alpha+d)\}.
\]
When \(|d|\le1/10\), the sine amplitude in \(b\) is at least \(\varepsilon\).
Since \(A\delta<3\varepsilon/10\), every zero has
\(|\partial_\theta b|\ge c\varepsilon\) on a fixed local neighborhood. In the coordinates \((b,d)\), the denominator is comparable to
\((b^2+d^2)^{1/2}\), with Jacobian bounded by \(C/\varepsilon\).
This singularity is integrable. Outside those neighborhoods the kernel is bounded by \(C/\varepsilon\) or a fixed angular denominator. The graph measure contributes only the bounded factor \(\sqrt{1+\varepsilon^2\cos^2\theta}\).

The same argument gives a locally uniform \(L^p\) bound for every fixed \(1<p<2\), including small generic regularizations of the contour endpoints. A length-four kernel is pointwise \(O(\delta^{-1})\).

Partition a permutation's domain by its small-edge matching. Bound every other factor by \(1000/\delta\), drop the matching indicator, and apply (15) to the disjoint variable pairs. There are at most \(2^\ell\) such matchings. Summing the \(\ell!\) determinant permutations proves (9).

This proof also resolves the endpoint limit. At fixed \(N,\delta,\varepsilon\), small generic regularizations preserve the matching exclusion and the local \(L^p\) bounds for some \(p>1\). Their products are uniformly integrable because the singular factors use disjoint variable pairs. The endpoint-domain indicators converge almost everywhere. Thus the grouped terminal boundary values in (8) converge in \(L^1\) to the stated integrals. All residue faces are still those in (8); no residue arc is dropped or reassigned. The shrinking neighborhoods contribute no additional scalar period.

After the canonical coefficient and all length sums, (9) gives
\[
\sum_{\ell,\boldsymbol L:\,\sum L_a=N}
\frac1{\ell!}
\int_{\prod A_{L_a}}|\det K_{\boldsymbol L}|
\prod_a\frac{|dz_a|}{2\pi|z_a|}
\le
\exp\{C N\log[(\varepsilon\delta)^{-1}]+CN\}.
\tag{16}
\]
Its quadratic pressure is zero under (2). The original factor \(x^{-E_N}\) costs only \(\delta N^2/2=o(N^2)\). This bound covers all occupations, not only a low-singleton region.

## Complete original radial average

The first Gaussian angle is fixed on the original unitary representation before graph deformation. A common gauge rotation removes that angle and shifts the higher Gaussian angles by their mode numbers. Every original radial mask and \(Y=P_1P_{-1}\) remains invariant. Choose
\[
b=\sqrt{g_1},\qquad a=\operatorname{Re}b\ge0,\qquad s=|Z_1|.
\]
No sign condition on \(\operatorname{Im}b\) is imposed.

Let \(n_L\) count the length-\(L\) centers. The limiting unit-radius alphabet is
\[
\mathcal P^0_{\boldsymbol L}
=\{e^{i\theta_a}(\sigma i)^j:0\le j<L_a\},
\qquad M_m=\sum_{\mathcal P^0_{\boldsymbol L}}z^m.
\tag{17}
\]
Its pair and triple first slots are
\[
2(\cos\theta-\sigma\sin\theta),\qquad
-2\sigma\sin\theta.
\tag{18}
\]
Both are nonpositive on their actual prefix domains. Indeed, the first and second prefix inequalities differ from their quarter-root limits by \(O(\delta)\), while their positive margins are \(\delta/\varepsilon\). A quartet has zero first slot. A singleton slot is \(2\cos\theta\le2\).

All actual particles differ from (17) by \(O(\varepsilon+\delta)\) in logarithmic radius and angle. Since \(g_1\) is uniformly bounded on the physical torus,
\[
\operatorname{Re}\{bs(P_1+P_{-1})\}
\le 2a n_1s+C_t\varepsilon Ns.
\tag{19}
\]
The imaginary part of \(b\) contributes only to the vanishing graph correction. This is a termwise estimate on the actual restricted arcs, not a stability assertion for full-circle pair or triple references.

The original radial Gaussian therefore gives
\[
\log\int_0^\infty 2s
 e^{-s^2+2a n_1s+C_t\varepsilon Ns}\,ds
\le
\left[\kappa(g_1)\left(\frac{n_1}{N}\right)^2
 +O_t(\varepsilon)\right]N^2+O_t(\log(N+2)),
\]
\[
\kappa(z)=\frac{|z|+\operatorname{Re}z}{2}.
\tag{20}
\]
Every first-field radius is included. A radial mask, including one coupling this radius to all other radii, can be retained and bounded by one only after the corresponding angular integrations.

For each higher mode, exact angle integration gives
\[
|I_0(2r\sqrt z)|\le I_0(2r\sqrt{\kappa(z)}),
\qquad
\int_0^\infty2r e^{-r^2}I_0(2r\sqrt{\kappa(z)})\,dr=e^{\kappa(z)}.
\tag{21}
\]
Thus the complete higher-mode cost, for any original bounded radial mask, is
\[
\exp\sum_{m\ge2}\frac{\kappa(g_mP_mP_{-m})}{m}.
\tag{22}
\]
Replacing this by an unmasked exponential with coefficient \(\operatorname{Re}g_m\) would be invalid for a general \(\chi\); (22) is the bound used here.

Let \(g_m^0\) denote the physical source at \(x=\sigma i\), with the same \(u,v,p\) and \(q_0=\sigma iuv/p\). Uniformly on the complete transverse torus,
\[
|g_m^0|\le16t^m,\qquad
|g_m-g_m^0|\le C_t m\delta\,t^m,
\]
\[
|P_mP_{-m}-|M_m|^2|
\le C N^2m\varepsilon e^{C m\varepsilon}.
\tag{23}
\]
The first envelope follows from
\(|h_m|\le(4t^m+2t^{2m})/(1-t^m)^2\).
Using the \(1\)-Lipschitz property of \(\kappa\), normal convergence gives
\[
\sum_{m\ge2}\frac{\kappa(g_mP_mP_{-m})}{m}
=
\sum_{m\ge2}\frac{\kappa(g_m^0)|M_m|^2}{m}
+O_t(\varepsilon)N^2.
\tag{24}
\]
The equality here means a uniformly bounded absolute difference of the two real quantities. All resonant and nonresonant modes are included.

## All-phase occupation pressure

Define the continuous phase functions
\[
c_1=\kappa(g_1^0),\qquad
A_o=\sum_{\substack{m\ge3\\m\ {\rm odd}}}
 \frac{\kappa(g_m^0)}{m},\qquad
A_e=\sum_{\substack{m\ge2\\m\equiv2\ (4)}}
 \frac{\kappa(g_m^0)}{m}.
\tag{25}
\]
They depend on \(\sigma,t,\arg u,\arg v,\arg p\). The sums converge uniformly. Modes divisible by four have \(g_m^0=0\).

For odd \(m\), the unit alphabet gives
\[
|M_m|\le n_1+\sqrt2\,n_2+n_3.
\]
For \(m\equiv2\pmod4\), pairs and quartets cancel, so
\[
|M_m|\le n_1+n_3.
\tag{26}
\]
Put \(r=n_1/N\), \(p_2=n_2/N\), \(p_3=n_3/N\).
The full source rate is consequently bounded by
\[
c_1r^2+
 A_o(r+\sqrt2\,p_2+p_3)^2+
 A_e(r+p_3)^2+o(1),
\qquad
2p_2+3p_3\le1-r.
\tag{27}
\]
The two bath terms must be maximized together. Their sum is convex in \((p_2,p_3)\); its maximum on the triangular feasible set occurs at a vertex. The pure quartet vertex is dominated by the other two. Therefore define
\[
\boxed{
\Pi_{\sigma,t,\varphi}(\rho)
=c_1\rho^2+
\max\left\{
 A_o\left[\rho+\frac{1-\rho}{\sqrt2}\right]^2+A_e\rho^2,\
 (A_o+A_e)\left[\frac{1+2\rho}{3}\right]^2
\right\}.
}
\tag{28}
\]
Here \(\varphi=(\arg u,\arg v,\arg p)\). This function is nondecreasing for \(0\le\rho\le1\). Hence (28) bounds the entire occupation family \(n_1\le\rho N\), not merely a fixed occupation.

Let \(\mathcal C_N^{\le\rho}[\chi;F]\) be the complete sum in (8) with this inequality, including all other occupation counts and every endpoint. Define the complementary current \(\mathcal C_N^{>\rho}\) by the exact remaining sum. Then
\[
I_N[\chi;F]
=\mathcal C_N^{\le\rho}[\chi;F]
+\mathcal C_N^{>\rho}[\chi;F].
\tag{29}
\]
No auxiliary degree is substituted for the canonical constraint \(\sum_aL_a=N\).

## Full Poisson packet and rate

For
\[
Y=P_1P_{-1},\qquad
\Phi_k(Y)=e^{-64Y}\frac{(64Y)^k}{k!},
\]
the actual particle strip (6) gives
\[
\sum_{k\ge0}|\Phi_k(Y)|
=e^{64(|Y|-\operatorname{Re}Y)}
\le e^{128N^2\sinh^2\varepsilon}
=e^{o(N^2)}.
\tag{30}
\]
The elementary estimate behind this is
\[
|Y|-\operatorname{Re}Y
\le\tfrac12|P_1-\overline{P_{-1}}|^2
\le2N^2\sinh^2\varepsilon.
\]
This is the reason for shrinking the graph: the complete analytic insertion and its entire degree variation now have zero quadratic cost.

Combining (16), (20), (24), (28), and (30), with the original \(SU(N)\) prefactor in (8), proves
\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
 \log\left(1+\sum_{k\ge0}
 \left|\mathcal C_N^{\le\rho}[\chi;\Phi_k]\right|\right)
\le\Pi_{\sigma,t,\varphi}(\rho).
}
\tag{31}
\]
The estimate is uniform on the complete physical transverse torus, on both scalar arcs in (1), and over all bounded original radial masks. Thus it includes the exact retained interval
\(N/13<|Z_1|<4N\), the original all-field annulus, and their intersection. It also includes the exact middle degree packet \(N^2/4<k\le128N^2\), every signed subpacket, and \(1-e^{-64Y}\). For the unfiltered insertion \(F=1\), sum all \(k\ge0\) before the final triangle inequality.

All interchanges are at fixed canonical rank. At finite source cutoff, the terminal scalar integrals are absolutely convergent by (9), and the fixed-rank Gaussian source has an integrable absolute envelope. The complete source is then removed using (23)--(24) and the geometric tail. The all-\(k\) passage uses the pointwise full variation (30). No infinite grand-rank Gaussian exchange or degree truncation is used.

## Native certificate and explicit phase region

At the positive-quarter native point
\[
u=v=it,\qquad p=te^{-i\pi/4},
\]
set \(t=1/4\) for the following certificates. The accepted elementary source envelopes give
\[
c_1\le\frac32,\qquad
|g_3^0|\le\frac73t^3,\qquad
|g_m^0|\le\frac{16}{3}t^m\quad(m\ge5\ {\rm odd}),
\]
\[
\kappa(g_m^0)\le\frac{11}{10}t^m
\quad(m\equiv2\pmod4).
\tag{32}
\]
These are full-source geometric envelopes, not omitted-mode approximations. In particular at \(t=1/4\),
\[
A_o\le
\frac79t^3+\frac{16}{15}\frac{t^5}{1-t^2}
=\frac{191}{14400},
\qquad
A_e\le\frac{11}{10}\frac{t^2}{2(1-t^4)}
=\frac{44}{1275}.
\tag{33}
\]
The same constants hold at the negative-quarter native point with
\(u=v=-it,\ p=te^{i\pi/4}\), directly from the physical letters. No symmetry of a radial mask is assumed.

The occupation maximum in (28), using (33), gives the following exact rational certificates. For the pair branch one may replace \(1/\sqrt2\) by \(71/100\); the triple branch is rational already.
\[
\begin{array}{c|c|c}
\rho&\text{native upper cap}&\text{comparison}\\ \hline
1/12&9/500&9/500<12/625\\
1/10&23/1000&23/1000<27/1000\\
1/9&53/2000&53/2000<27/1000 .
\end{array}
\tag{34}
\]
For example, at \(\rho=1/12\) the two branch bounds are
\[
\frac1{96}
+\frac{191}{14400}\left(\frac{881}{1200}\right)^2
+\frac{44}{1275\cdot144}<\frac9{500},
\]
\[
\frac1{96}
+\frac{2339}{48960}\left(\frac7{18}\right)^2
<\frac9{500}.
\tag{35}
\]
At \(\rho=1/9\), the larger triple certificate is
\[
\frac1{54}+
\frac{2339}{48960}\frac{121}{729}
=\frac{943979}{35691840}<\frac{53}{2000}.
\tag{36}
\]
Thus the controlled family has an extensive singleton population and arbitrary extensive pair/triple/quartet populations. It is not a finite-defect or single matching packet.

The all-phase theorem gives a specified region, beyond an unspecified continuity box:
\[
\mathfrak E_{\sigma,t}(\rho,c)
=\{\varphi:\Pi_{\sigma,t,\varphi}(\rho)\le c\}.
\tag{37}
\]
On this entire closed phase set, the family's raw cap is \(c\). At \(t=1/4\), the choice \((\rho,c)=(1/12,12/625)\) contains an open neighborhood of each corresponding native point by the strict certificate (34). It therefore preserves the inherited common discarded-error cap. The choices \((1/10,23/1000)\) and \((1/9,53/2000)\) give larger controlled occupation families below the \(27/1000\) gravitational allowance on their respective phase sublevels.

The region (37) is determined by uniformly convergent, explicit physical letters. If a finite certificate is desired, the uncomputed tail of either sum in (25) is at most
\[
\frac{16t^{M+1}}{(M+1)(1-t)}
\tag{38}
\]
after degree \(M\). No numerical scan is needed to define the region or prove the theorem. No analogous below-\(0.003056\) native cap at \(t=2/9\) is inferred from (34).

## Exact remainder and original gauge interface

Write the accepted old decomposition with the same original mask and insertion as
\[
I_N[\chi;F]
=\mathcal Q_N^{\rm old}[\chi;F]
+\mathcal U_N^\le[\chi;F]
+\mathcal D_N^{\rm new}[\chi;F].
\]
The new identity gives
\[
\boxed{
\mathcal D_N^{\rm new}[\chi;F]
=\mathcal C_N^{>\rho}[\chi;F]
+\mathcal C_N^{\le\rho}[\chi;F]
-\mathcal Q_N^{\rm old}[\chi;F]
-\mathcal U_N^\le[\chi;F].
}
\tag{39}
\]
On the phase region (37), the second term has the full cap \(c\), while the two old evaluated terms retain their established bounds. Outside that phase region the old complete remainder is retained. Thus every \(n_1>\rho N\) occupation, all of its contacts, and the deformed bulk remain in one explicit signed complementary current. Nothing is identified term by term with an old matching history.

There is also a legal interface with the original native gauge/trace-wedge current in [native-signed-annulus.md](native-signed-annulus.md), equations (24)--(30). Apply (29) to the whole unmasked original index with \(\chi=1,F=1\), then subtract that companion's explicitly controlled original-gauge complement. Its normalizing factor and inverse have subquadratic logarithms. Hence the original native gauge carrier equals the normalized \(\mathcal C_N^{>\rho}\) plus an error with cap \(\Pi(\rho)\), including the companion's zero-rate error. Agreement of rates follows only above that cap. No hard trace band or marker-wedge mask is transported through the graph.

The scalar estimate (9) is also available for a separate full signed radial completion across all occupations. Such a completion must state its own mask scope; unmasked signed Gaussian completion cannot be substituted for (21)--(24) when \(\chi\) couples the radii.

The completed result is the uniform all-mixed scalar theorem and the all-phase positive-density pressure curve (31). The full signed rate of \(\mathcal C_N^{>\rho}\) remains unknown, so the universal entropy equality is not decided.
