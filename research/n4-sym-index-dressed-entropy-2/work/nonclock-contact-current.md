# Non-clock contact current

Date: 2026-10-28. Twelfth analytic batch. **The final parent uses the complete finite contact expansion and its entire no-singleton subfamily, with raw upper pressure at most \(3/200\) at the native physical phase, arbitrary original radial Gaussian masks, and the complete first-mode Poisson variation.** Its exact complement retains every singleton-containing term. The later mixed-length extension to at most \(N/1000\) singleton centers is preserved below as an exploratory child result; it was added after the parent assembly and is not used in the reported remainder or error cap. All new derivations await independent review.

The entry was reread in full. The old contact files and shared report are unchanged. The original \(SU(N)\) normalization, canonical particle count, all source modes, and original radial mask are retained. No hard gauge-moment mask is transported.

## Convention

Take
\[
x=e^{-\delta+i\alpha},\qquad
\alpha=\frac{\pi}{2}+\eta,\qquad |\eta|\le\frac{\delta}{4},
\qquad
\varepsilon=\frac1{200}.
\tag{1}
\]
The native transverse phase is
\[
u=v=it,\qquad p=te^{-i\pi/4},\qquad q=xuv/p,
\qquad t\in\{1/4,2/9\}.
\tag{2}
\]
The estimates use \(\delta\to0\) and \(\log(\delta^{-1})=o(N)\); the inherited choice \(\delta=1/\log(N+e)\) satisfies these assumptions. Set
\[
g_m=(1-x^m)h_m,\qquad
G=\sum_{m\ge1}\frac{g_m}{m},\qquad E_N=\frac{N(N-1)}2.
\tag{3}
\]
A finite source cutoff is imposed first. At fixed original Gaussian radii, angular translation balances the two linear source coefficients. This changes neither those radii nor any function of them: the angular integral is an entire periodic Laurent integral and depends on the product of the two coefficients. Thus one may use
\[
w(z;Z)=
\exp\sum_{m\ge1}\sqrt{\frac{g_m}{m}}
 \left(Z_mz^m+\overline Z_mz^{-m}\right),
\qquad
w_L(z)=\prod_{j=0}^{L-1}w(x^jz).
\tag{4}
\]
This is an equality of the angularly integrated functional; it is not a pointwise identification of the old and balanced auxiliary fields.

Let \(\chi=\chi((|Z_m|)_m)\) be any original radial mask with \(|\chi|\le1\). Let \(F\) be an entire symmetric insertion in the original \(N\) particle variables. In particular, put
\[
Y=P_1P_{-1},\qquad
\Phi_k(Y)=e^{-64Y}\frac{(64Y)^k}{k!},
\qquad
F_{\mathcal K}(Y)=\sum_{k\in\mathcal K}\Phi_k(Y).
\tag{5}
\]
The set \(\mathcal K\) can be the exact finite middle packet inherited from the preceding remainder, any other finite set, or all positive integers. The latter choice is \(1-e^{-64Y}\).

The graph and its deformation parameter are
\[
\Gamma_\tau:\quad z_\tau(\theta)=e^{i\theta+\tau\sin\theta},
\qquad0\le\tau\le\varepsilon.
\tag{6}
\]
For a root \(z_\tau(\theta)\), define the internal-prefix domain
\[
A_L(\tau)=
\left\{\theta:
 \tau\bigl[\sin\theta-\sin(\theta+j\alpha)\bigr]>j\delta
 \quad(1\le j<L)\right\};
\qquad A_1(\tau)=\mathbb R/(2\pi\mathbb Z).
\tag{7}
\]
There is deliberately no condition on the \(L\)th image. A first-return partition would already discard part of the canonical one-particle coefficient.

## Complete incidence

For \(\boldsymbol L=(L_1,\ldots,L_\ell)\), set
\[
K_{\boldsymbol L}(z_a,z_b)=\frac1{1-x^{L_a}z_a/z_b},
\qquad
\mathcal P_{\boldsymbol L}
=\{x^jz_a:1\le a\le\ell,\ 0\le j<L_a\}.
\tag{8}
\]
Every \(P_m\), including those in \(F\), is evaluated on the full alphabet \(\mathcal P_{\boldsymbol L}\).

The complete graph expansion is
\[
\boxed{
\begin{split}
I_N[\chi;F]
={}&(1-x)e^{-G}x^{-E_N}
\sum_{\ell=1}^{N}\frac1{\ell!}
\sum_{\substack{L_a\in\{1,2,3,4\}\\\sum_aL_a=N}}
(-1)^{N-\ell}\\
&\quad\times
\int_{\theta_a\in A_{L_a}(\varepsilon)}
\det K_{\boldsymbol L}(z_a,z_b)\,
\mathbb E\!\left[\chi F(\mathcal P_{\boldsymbol L})
                 \prod_aw_{L_a}(z_a)\right]
\prod_{a=1}^{\ell}\frac{dz_a}{2\pi iz_a}.
\end{split}}
\tag{9}
\]
The mixed terms in (9) arise from a joint relative-cycle boundary value. This prescription retains the endpoint faces described below; one must not separate a scalar pole from its adjoining residue face and then choose an independent indentation. At the final fixed \(\varepsilon>10\delta\), all terms also have their ordinary absolutely convergent integral values, by the mixed-length estimate below. The nonsingleton terms are pointwise pole-free.

Here is a direct residue proof, including the endpoint incidence.

* At \(\tau=0\), all \(A_L\) with \(L\ge2\) are empty. The only term in (9) is the original scalar Cauchy determinant, with the original \(1/N!\) coefficient.
* At a forward scalar contact, an \(A\)-string root and a \(B\)-string root obey
  \[
  z_b=x^Az_a,\qquad
  \theta_b=\theta_a+A\alpha,\qquad
  \tau[\sin\theta_a-\sin(\theta_a+A\alpha)]=A\delta.
  \tag{10}
  \]
  The logarithmic residue in the moving column is \(+1\). Contracting its Cauchy determinant row and column contributes \(-1\), and
  \(w_A(z_a)w_B(x^Az_a)=w_{A+B}(z_a)\).
  An entire symmetric insertion undergoes the identical alphabet substitution.
* On the face (10), the left internal-prefix inequalities are exactly those of \(A_A\). For \(1\le j<B\), subtracting the equality (10) from the \((A+j)\)th prefix inequality gives exactly the \(j\)th prefix inequality of the right \(B\)-string. Conversely, the two child domains and (10) give every internal-prefix inequality of the fused string. Thus the face \(j=A\) of \(A_{A+B}\) is precisely the complete \(A+B\) contact domain. There is no unrecorded stopping condition.
* The crossed side has positive prefix excess. Increasing \(\tau\) adds that face to the fused domain with the sign opposite to the determinant residue. Consequently every contact boundary cancels against the corresponding fused-domain boundary. With the symmetric coefficient \(1/\ell!\), choosing an ordered row and column gives \(\ell(\ell-1)/\ell!=1/(\ell-2)!\); choosing the fused slot in the \((\ell-1)\)-center term gives the same coefficient. This fixes both the factor \(1/\ell!\) and the sign \((-1)^{N-\ell}\).
* A determinant has no branching residue: two attempted residues in the same row or the same column have zero joint coefficient. A directed scalar cycle would require \(x^M=1\) for a positive \(M\), which is impossible at strict radius. Hence all surviving multiple contacts are strings. At a corner, the two possible successive contractions are the boundaries of the same higher-string domain; their oriented boundaries cancel. Generic small separations of contact times give ordinary one-variable residues, and taking the grouped limit gives the stated relative-cycle prescription.
* Finally, a length-five string would require its fourth prefix to obey
  \[
  4\delta
  <\tau[\sin\theta-\sin(\theta+4\eta)]
  \le4\varepsilon|\eta|
  \le\varepsilon\delta,
  \tag{11}
  \]
  a contradiction. Thus the boundary hierarchy terminates at length four. No longer contact or omitted endpoint is needed.

Applying residue Stokes to this finite collection of relative chains proves that its total period is independent of \(\tau\). Its initial value is the original period, proving (9). This argument is at fixed canonical \(N\) and finite source cutoff; it exchanges neither a grand-rank sum nor an uncontrolled Gaussian expectation.

At the exact quarter phase \(\eta=0\), all terminal domains are single arcs once \(\varepsilon>3\delta\). With \(c=\delta/\varepsilon\), they are
\[
\begin{array}{c|c|c}
L&A_L(\varepsilon)&\text{terminal contact face}\\ \hline
1&\mathbb R/(2\pi\mathbb Z)&\text{none}\\[1mm]
2&(\frac\pi4+\arcsin(c/\sqrt2),\
     \frac{5\pi}4-\arcsin(c/\sqrt2))&1+1\\[1mm]
3&(\frac\pi4+\arcsin(c/\sqrt2),\
     \pi-\arcsin c)&1+2,\ 2+1\\[1mm]
4&(\frac\pi4+\arcsin(c/\sqrt2),\
     \frac{3\pi}4-\arcsin(3c/\sqrt2))&1+3,\ 3+1 .
\end{array}
\tag{12}
\]
The domains first appear at
\[
\tau_2=\delta/\sqrt2,\qquad
\tau_3=\delta,\qquad
\tau_4=\sqrt5\,\delta.
\tag{13}
\]
These include the birth corners, not only the terminal arcs. The \(2+2\) face of \(A_4\) is empty: its equality would give \(\sin\theta=c\), whereas the first and third strict prefix conditions would require both \(\cos\theta<0\) and \(\sin\theta+\cos\theta>3c\). This differs from the earlier binary-radius hierarchy, whose pair roots occupy different radial contours.

There is also an exact source-strip consequence. For every actual particle in a term of (9), either \(j=0\), or its prefix inequality gives
\[
-\varepsilon
\le\varepsilon\sin(\theta+j\alpha)
<\log|x^jz_\varepsilon(\theta)|
=\varepsilon\sin\theta-j\delta
\le\varepsilon .
\tag{14}
\]
Thus every particle stays in \(e^{-\varepsilon}\le|z|\le e^\varepsilon\). Since \(t e^{2\varepsilon}<1\), no regular-source singularity is crossed, and the full source converges normally on this strip.

## Complete nonsingleton family

Let \(\mathcal C_N^{\ge2}[\chi;F]\) be the sum in (9) over all ordered length lists with \(L_a\in\{2,3,4\}\). It contains every pair/triple/quartet occupation compatible with \(2n_2+3n_3+4n_4=N\), with its entire angular domain and signed coefficient. Let \(\mathcal C_N^{(1)}[\chi;F]\) be the complete remaining sum, including the deformed bulk. Then
\[
I_N[\chi;F]
=\mathcal C_N^{\ge2}[\chi;F]
+\mathcal C_N^{(1)}[\chi;F].
\tag{15}
\]
This is not a selection of one matching packet.

The scalar determinant in the first family is uniformly bounded pointwise. Write
\[
D_\alpha(\theta)=\sin\theta-\sin(\theta+\alpha).
\]
Every nonsingleton root satisfies
\[
D_\alpha(\theta)>\delta/\varepsilon.
\tag{16}
\]
Suppose \(|1-x^Lz_a/z_b|<\delta/100\). Its phase then puts
\(\theta_b=\theta_a+L\alpha+e\), with \(|e|\le\delta/50\), and its logarithmic modulus has absolute value at most \(\delta/50\), for sufficiently small \(\delta\).

For \(L=2\), the two values of \(D_\alpha\) have sum at most
\(6|\eta|+2|e|\), contradicting (16) for both roots. For \(L=3\), put
\(d_3=\sin\theta_a-\sin(\theta_a+3\alpha)\). Equation (16) for the target forces
\[
d_3<-\delta/\varepsilon+4|\eta|+2|e|,
\]
whereas the logarithmic modulus would require
\(\varepsilon d_3=3\delta+O(\delta/50+\varepsilon|e|)\). For \(L=4\), its logarithmic modulus is
\[
-4\delta+O(4\varepsilon|\eta|+\varepsilon|e|),
\]
which is again impossible. Hence
\[
\boxed{
|1-x^{L_a}z_a/z_b|\ge\delta/100,\qquad
|\det K_{\boldsymbol L}|
\le(100\sqrt\ell/\delta)^\ell
\quad(L_a,L_b\ge2).
}
\tag{17}
\]
In particular the whole nonsingleton family has no singular endpoint prescription:
\[
\log\left[
 \sum_{\substack{\boldsymbol L\in\{2,3,4\}^{\ell}\\\sum L_a=N}}
 \frac1{\ell!}
 \int_{\prod A_{L_a}}
 |\det K_{\boldsymbol L}|\prod_a\frac{|dz_a|}{2\pi|z_a|}
 \right]
=O(N\log N+N\log\delta^{-1})=o(N^2).
\tag{18}
\]
There is no Hilbert--Schmidt estimate across a scalar crossing in (18).

The scalar integral estimate extends to all mixed lengths. For a determinant permutation, call an edge \(a\to b\) small when
\[
|1-x^{L_a}z_a/z_b|<\delta/100.
\tag{18a}
\]
No two consecutive edges can be small when \(\varepsilon>10\delta\), for sufficiently small \(\delta\). A length-four edge is excluded directly by its \(4\delta\) radial gap. A nonsingleton-to-nonsingleton edge is excluded by (17). The only remaining adjacent row-length pairs are
\[
(1,1),\quad(1,2),\quad(2,1),\quad(1,3),\quad(3,1).
\tag{18b}
\]
For the first three pairs, the approximate phase and modulus equations give, respectively,
\[
(\sin\theta,\cos\theta)
=\frac{\delta}{\varepsilon}(1,0),\
\frac{\delta}{\varepsilon}(2,1),\
\frac{\delta}{\varepsilon}(1,2)
 +O(\delta/\varepsilon)/10 .
\tag{18c}
\]
The error bound follows by using \(|\log(1+v)|\le2|v|\) on each small edge and \(|\eta|\le\delta/4\); the additional sine errors are at most \(3\varepsilon\delta/4\). Each alternative contradicts \(\sin^2\theta+\cos^2\theta=1\) when \(\varepsilon>10\delta\). The last two pairs have total length four: multiplying the two approximate contacts would require a radial difference \(4\delta\), while their total angle differs from a complete turn by at most \(4|\eta|+\delta/25\). The graph height difference is at most \(\varepsilon(4|\eta|+\delta/25)\), a contradiction. Thus all small factors form a matching of disjoint integration-variable pairs, including for permutation cycles of length two.

For \(L=1,2,3\), a single scalar kernel has the two-angle bound
\[
\int_{\Gamma_\varepsilon}\!\int_{\Gamma_\varepsilon}
 \frac{|dz|\,|dw|}{(2\pi)^2|z|\,|w|}
 \frac1{|1-x^Lz/w|}
\le C/\varepsilon .
\tag{18d}
\]
To see this directly, put \(d=\arg w-\arg z-L\alpha\). Near a possible pole, the real logarithmic denominator is
\[
b(\theta,d)=-L\delta+
\varepsilon\{\sin\theta-\sin(\theta+L\alpha+d)\}.
\]
For \(|d|\le1/10\), its sine amplitude is bounded below by a fixed multiple of \(\varepsilon\). Since \(L\delta<3\varepsilon/10\), every zero of \(b\) is transverse, with \(|\partial_\theta b|\ge c\varepsilon\). In a fixed neighborhood of the zero, change variables from \((\theta,d)\) to \((b,d)\); the singularity is bounded by \(C(b^2+d^2)^{-1/2}\), which is locally integrable. Away from that neighborhood, the denominator is bounded below by \(c\varepsilon\) or a fixed angular separation. This proves (18d). The length-four kernel is pointwise \(O(\delta^{-1})\).

For each permutation, partition configurations according to their small-edge matching. Bound every other factor by \(100/\delta\), drop the matching indicator, and integrate its disjoint kernels using (18d). There are at most \(2^\ell\) matchings. Summing the \(\ell!\) determinant permutations gives
\[
\boxed{
\int_{\prod A_{L_a}}|\det K_{\boldsymbol L}|
 \prod_a\frac{|dz_a|}{2\pi|z_a|}
\le \ell!\left(\frac{C}{\varepsilon\delta}\right)^\ell
\quad(1\le L_a\le4).
}
\tag{18e}
\]
Thus the full mixed scalar variation is subquadratic after the \(1/\ell!\) coefficient and the finite length sum. Endpoint intersections are included in this integral; no separate norm of a singular contact block is taken.

## Original field average

On the original unitary balanced representation, before introducing the graph, remove the angle of the first original Gaussian by a common gauge rotation. The radial mask and \(Y=P_1P_{-1}\) are invariant under that rotation; the higher Gaussian angles shift by their corresponding multiples and retain their original measures. Write \(s=|Z_1|\) and \(b=\sqrt{g_1}=a+id\). At the native phase, \(a,d>0\) and \(a>d\) for sufficiently small \(\delta\); see the exact native bounds in [first-field-native-bath.md](first-field-native-bath.md).

At \(\delta=\eta=0\), a pair root \(z=e^{i\theta+\varepsilon\sin\theta}\) contributes
\[
P_1+P_{-1}
=2(\cos\theta-\sin\theta)\cosh(\varepsilon\sin\theta)
+2i(\sin\theta+\cos\theta)\sinh(\varepsilon\sin\theta).
\tag{19}
\]
On \(A_2\), \(D=\sin\theta-\cos\theta>0\). If the second term has an unfavorable real sign after multiplication by \(b\), then
\(\sin\theta>0\), \(\sin\theta+\cos\theta<0\), and
\[
\sin\theta\,|\sin\theta+\cos\theta|
\le D^2/8\le(\sqrt2/8)D.
\tag{20}
\]
Equations (19)--(20), \(d<a\), and \(\varepsilon\le1/100\) show that its first-field real action is nonpositive.

For a triple,
\[
P_1+P_{-1}
=-2\sin\theta\cosh(\varepsilon\sin\theta)
+2i\cos\theta\sinh(\varepsilon\sin\theta).
\tag{21}
\]
The domain \(A_3\) has \(\sin\theta>0\), so
\(\operatorname{Re}[b(P_1+P_{-1})]\le0\), using
\(d\varepsilon\cosh\varepsilon<a\). A quartet has zero first slot. The finite-\(\delta,\eta\) correction is \(O(\delta)\) per particle, uniformly on every stated domain. Thus the complete first-mode conditional factor obeys
\[
\left|\exp\{bs(P_1+P_{-1})\}\right|
\le e^{C_t\delta Ns}.
\tag{22}
\]
This also controls the complete large-\(s\) average: the original integral of
\(2s e^{-s^2+C_t\delta Ns}\) has logarithm \(O(\delta^2N^2+\log(N+2))=o(N^2)\).
No restriction of a Gaussian tail and no change of its precision is needed.

The mechanism is the sign of the native linear first-field action on the actual restricted arcs \(A_2,A_3,A_4\). It is not Gaussian stability of a full-circle pair or triple reference. Those full-circle effective first activities can exceed one; neither those circles nor their scalar probability measures are used here. The original higher radial masks are handled separately by \(\kappa\), as follows.

For each higher mode, exact Gaussian-angle integration followed by the original radial integral gives, for any coupled radial mask bounded by one,
\[
\left|\mathbb E_{\ge2}\!\left[
 \chi\,\prod_aw_{L_a}(z_a)\mid |Z_1|=s\right]\right|
\le
\exp\sum_{m\ge2}
 \frac{\kappa(g_mP_mP_{-m})}{m},
\qquad
\kappa(z)=\frac{|z|+\operatorname{Re}z}{2}.
\tag{23}
\]
More precisely, the first-field factor is kept outside this bound. Equation (23) follows from
\[
|I_0(2r\sqrt z)|\le I_0(2r\,|\operatorname{Re}\sqrt z|),
\qquad
\int_0^\infty2r e^{-r^2}I_0(2r\sqrt{\kappa(z)})\,dr=e^{\kappa(z)}.
\tag{24}
\]
The step \(|\chi|\le1\) is made only after angular integration. In particular, \(\operatorname{Re}g_2<0\) is not substituted for \(\kappa(g_2)\).

At the exact limiting quarter phase, write \(n_L\) for the number of \(L\)-strings. For odd \(m\),
\[
|P_mP_{-m}|
\le e^{2m\varepsilon}(\sqrt2\,n_2+n_3)^2
\le\frac{N^2}{2}e^{2m\varepsilon}.
\tag{25}
\]
For \(m\equiv2\pmod4\), pairs and quartets cancel, and only triples remain. Their root heights belong to \([0,\varepsilon]\). If \(Q_m\) is their unit-radius sum, then
\[
|P_mP_{-m}-|Q_m|^2|
\le n_3^2(e^{m\varepsilon}-1),\qquad n_3\le N/3.
\tag{26}
\]
Modes divisible by four have \(g_m=0\) at this limiting phase.

The following elementary envelopes retain the complete physical bath:
\[
\begin{array}{c|c}
m&\text{native bound at }r=1\\ \hline
3&|g_3|\le(7/3)t^3\\
m\ge5\text{ odd}&|g_m|\le(16/3)t^m\\
m\equiv2\pmod4&\kappa(g_m)\le(11/10)t^m,\quad |g_m|\le6t^m .
\end{array}
\tag{27}
\]
For the odd rows, with \(y=t^m\),
\[
|g_m|\le
\frac{2\sqrt2\,|i^m-e^{-im\pi/4}|\,y+2y^2}{(1-y)^2}.
\tag{28}
\]
At \(m=3\), the leading coefficient is \(2\sqrt{4-2\sqrt2}<11/5\); at all odd \(m\) it is less than \(21/4\). The bounds \(y\le1/64\), respectively \(y\le1/1024\), prove the first two rows of (27).

For \(m\equiv2\pmod4\), \(g_m\) is one of a conjugate pair
\[
-\frac{4y(1+y-i)}{(1+iy)^2}.
\]
Its modulus is at most \(6y\). Also
\[
\kappa(g_m)
=\frac{2y\{(1+y^2)\sqrt{2+2y+y^2}
 -(1-y-y^2-y^3)\}}{(1+y^2)^2}
\le\frac{11}{10}y,\qquad0\le y\le1/16.
\tag{29}
\]
For example, use \(\sqrt{2+2y+y^2}\le47/32\),
\(1+y^2\le257/256\), and
\(1-y-y^2-y^3\ge3823/4096\); twice the resulting bracket is
\(4433/4096<11/10\).

Since \(\kappa\) is positively homogeneous and \(1\)-Lipschitz, (25)--(29) give the complete higher-source cap
\[
\begin{split}
B(\varepsilon,t)
={}&\frac7{18}T^3+\frac8{15}\frac{T^5}{1-T^2}
+\frac{11}{90}\frac{t^2}{2(1-t^4)}
+\frac{2\varepsilon}{3}\frac{t^2e^{2\varepsilon}}
 {1-t^4e^{4\varepsilon}},\\
&T=te^{2\varepsilon}.
\end{split}
\tag{30}
\]
All finite-\(\delta,\eta\) corrections sum to \(O_t(\delta)N^2\). This follows by differentiating the full geometric source envelope and the finite string alphabets: the resulting series is bounded by a constant times
\(\delta\sum_m m t^m e^{2m\varepsilon+6m\delta}\).
Thus (30) is a full-source estimate, not a low-mode truncation.

## Entire insertion and evaluated rate

For any \(N\) particles in the band (14), put \(Y=P_1P_{-1}\). The elementary two-vector estimate gives
\[
|Y|-\operatorname{Re}Y\le2N^2\sinh^2\varepsilon.
\tag{31}
\]
Indeed, with \(A=P_1\) and \(B=\overline{P_{-1}}\),
\[
|AB|-\operatorname{Re}(A\overline B)
\le\tfrac12|A-B|^2,
\quad
|A-B|\le\sum_j2|\sinh\log|z_j||
\le2N\sinh\varepsilon.
\]
Consequently the complete Poisson variation, before selecting any packet, obeys
\[
\sum_{k\ge0}|\Phi_k(Y)|
=e^{64(|Y|-\operatorname{Re}Y)}
\le e^{128N^2\sinh^2\varepsilon}.
\tag{32}
\]
This also justifies all-\(k\) contact interchange on the full bounded source strip. No product structure of the insertion is used.

At \(\varepsilon=1/200,\ t\le1/4\), elementary rational bounds give
\[
\boxed{B(\varepsilon,t)+128\sinh^2\varepsilon<\frac3{200}.}
\tag{33}
\]
One certificate uses
\(T\le25/99\), \(t^2e^{2\varepsilon}\le25/396\), and
\(\sinh\varepsilon\le200/39999\) in (30). The resulting rational expression is
\[
\frac7{18}\left(\frac{25}{99}\right)^3
+\frac8{15}
 \frac{(25/99)^5}{1-(25/99)^2}
+\frac{88}{22950}
+\frac1{300}\frac{25/396}{1-(25/396)^2}
+128\left(\frac{200}{39999}\right)^2
<\frac3{200}.
\tag{34}
\]

Combining (18), (22)--(24), (30), and (32), with the original prefactor in (9), proves through every integer rank
\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
 \log\left(1+
 \sum_{k\ge0}\left|
 \mathcal C_N^{\ge2}[\chi;\Phi_k]\right|\right)
\le\frac3{200}.
}
\tag{35}
\]
The bound is uniform in the original bounded radial mask, including phase-dependent masks and their intersections with the original first-field interval. It therefore applies to the entire inherited middle Poisson packet, to \(1-e^{-64Y}\), and to their signed subpackets. The factor \(x^{-E_N}\) costs \(\delta N^2/2=o(N^2)\); the singlet factor and the contour combinatorics also have subquadratic logarithms.

There is a small fixed transverse phase neighborhood of the native point on which (35) holds with \(4/243\) in place of \(3/200\). The proof is existence by continuity, not an explicit radius: the first-field inequalities remain strict for \(a,d>0\) and \(a>d/2\), the full higher-source series converges normally on the same particle strip, and (33) leaves a strict margin below \(4/243\). The geometric incidence and scalar clearance are already uniform on \(|\eta|\le\delta/4\). No full transverse-torus bound is claimed.

## Positive singleton fraction

This extension is not part of the final scope used in [unfiltered-defect-current.md](unfiltered-defect-current.md). Its proposed larger-family bound and corresponding remainder are retained for future exploration; the current parent keeps the complete singleton-containing complement.

The mixed scalar estimate (18e) permits an extensive singleton fraction. Write \(\rho=n_1/N\), and let \(\mathcal C_N^{\le\rho_*}\) be the complete sum in (9) with \(n_1\le\rho_*N\), including every other string occupation and every endpoint.

A singleton has first-field slot of modulus at most \(2e^\varepsilon\). Hence its contribution to the original first-radial integral costs at most
\[
|g_1|e^{2\varepsilon}\rho^2N^2+o(N^2),
\qquad |g_1|\le17/10
\tag{35a}
\]
at the native phase; this follows by completing the original \(s\)-Gaussian with linear coefficient \(2|b|e^\varepsilon n_1+O(\delta N)\). The pair, triple, and quartet slots retain the sign estimate already proved.

Let \(B_{\rm odd}\) denote the first two terms of (30). Adding \(n_1\) singletons increases the odd-mode bound by at most
\[
(2\sqrt2\,\rho+2\rho^2)B_{\rm odd}N^2.
\tag{35b}
\]
For \(m\equiv2\pmod4\), retain the complete triple bound and estimate the singleton-square and singleton-triple cross terms. Their additional cost is at most
\[
\left(\rho^2+\frac{2\rho}{3}\right)
\frac{3T^2}{1-T^4}\,N^2,
\qquad T=te^{2\varepsilon}.
\tag{35c}
\]
This uses \(|g_m|\le6t^m\), the strip bound, and
\(\sum_{m\equiv2(4)}T^m/m\le T^2/[2(1-T^4)]\).
Every resonant correction remains \(O(\delta N^2)\).

At \(\rho_*=1/1000\), adding (35a)--(35c) to the rational certificate (34) is still strictly less than \(3/200\). A rational certificate replaces \(2\sqrt2\) by \(3\), \(B_{\rm odd}\) by \(7/1000\), \(T\) by \(25/99\), and \(e^{2\varepsilon}\) by \(100/99\). Thus
\[
\boxed{
\limsup_N\frac1{N^2}\log\left(1+
\sum_{k\ge0}\left|
\mathcal C_N^{\le1/1000}[\chi;\Phi_k]\right|\right)
\le\frac3{200}.
}
\tag{35d}
\]
This is a complete sum with a positive extensive singleton count, not a bounded number of defects. The same normal-convergence and strict-margin argument gives a fixed transverse phase neighborhood with cap \(4/243\), uniformly on the scalar arc in (1).

## Exact remainder and limitation

The new identity is an identity for the whole original current. It must not be identified term by term with the old radial hierarchy. For the insertion \(F=F_{\mathcal K}\), write the previously evaluated sum as
\[
I_N[\chi;F]=\mathcal Q_N^{\rm old}[\chi;F]
+\mathcal U_N^{\le}[\chi;F]
+\mathcal D_N^{\rm new}[\chi;F].
\]
Equation (15) gives the exact replacement
\[
\boxed{
\mathcal D_N^{\rm new}[\chi;F]
=\mathcal C_N^{(1)}[\chi;F]
+\mathcal C_N^{\ge2}[\chi;F]
-\mathcal Q_N^{\rm old}[\chi;F]
-\mathcal U_N^{\le}[\chi;F].
}
\tag{36}
\]
Every original radial cutoff stays in this formula. The old evaluated terms retain their established bounds; the newly evaluated term is (35). The remaining current \(\mathcal C_N^{(1)}\) contains all singleton occupations, all of their scalar-contact endpoint prescriptions, and the deformed bulk. Its full signed rate is not bounded here.

Using the stronger family (35d), define \(\mathcal C_N^{>1/1000}\) to be the complete complementary sum in (9). The final replacement is
\[
\boxed{
\mathcal D_N^{\rm new}[\chi;F]
=\mathcal C_N^{>1/1000}[\chi;F]
+\mathcal C_N^{\le1/1000}[\chi;F]
-\mathcal Q_N^{\rm old}[\chi;F]
-\mathcal U_N^\le[\chi;F].
}
\tag{37}
\]
Only the entire \(n_1>N/1000\) current remains unestimated on this phase neighborhood. The result evaluates a complete non-clock family with arbitrary pair/triple/quartet occupations and an extensive singleton fraction, including extensive old defects. It does not evaluate the complete remaining entropy carrier or establish the universal entropy claim or its negation.
