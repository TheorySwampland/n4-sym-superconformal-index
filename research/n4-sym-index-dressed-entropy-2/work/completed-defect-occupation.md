# A completed Poisson degree band for the defect current

Date: 2026-10-28. Twelfth analytic batch. Status: an exact degree decomposition of the whole complementary defect current, with both deleted degree ranges evaluated and every contact endpoint retained. The finite macroscopic middle band remains signed and unevaluated. The derivation awaits independent review.

The unit entry was reread in full together with the eleventh continuation. This argument uses the completed contact identity from [extensive-defect-contact.md](extensive-defect-contact.md), its source estimate, and the original-field bound from [extensive-defect-filter.md](extensive-defect-filter.md). It introduces no replacement Gaussian field, new gauge contour, or finite-rank asymptotic substitution.

## Statement

Keep the physical quarter-root domain

\[
x=e^{-\delta}e^{i(\sigma\pi/2+\eta)},\qquad
\sigma\in\{1,-1\},\qquad |\eta|\le\delta/4,
\]
\[
|u|=|v|=|p|=t\le\frac14,\qquad q=xuv/p,
\qquad 0<\delta\le\frac1{100}.
\tag{1}
\]

The original source is

\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}.
\tag{2}
\]

Eventually take \(\delta=\delta_N=1/\log(N+e)\). Let \(\chi\) be any measurable function of the original Gaussian radii with \(|\chi|\le1\). It may depend on the external physical phases and on \(N\). All bounds below are uniform over this class.

For every complete original-particle alphabet, put

\[
Y=P_1P_{-1},\qquad
\Phi_k(Y)=e^{-64Y}\frac{(64Y)^k}{k!},
\qquad k\in\mathbb Z_{\ge0}.
\tag{3}
\]

Thus \(\Phi_0\) is the entire filter already used in the eleventh batch. Define

\[
K_N=\left\lfloor\frac{N^2}{4}\right\rfloor,\qquad
J_N=128N^2,
\]
\[
\Phi_N^{\mathrm{low}}=\sum_{1\le k\le K_N}\Phi_k,
\qquad
\Phi_N^{\mathrm{mid}}=\sum_{K_N<k\le J_N}\Phi_k,
\qquad
\Phi_N^{\mathrm{high}}=\sum_{k>J_N}\Phi_k.
\tag{4}
\]

The empty low sum is zero. All three are entire functions of \(Y\), and

\[
1-\Phi_0
=\Phi_N^{\mathrm{low}}
+\Phi_N^{\mathrm{mid}}
+\Phi_N^{\mathrm{high}}
\tag{5}
\]

is an exact identity, including on the actual mixed contact contours.

Write the completed contact identity, with an insertion evaluated inside every assigned integral, as

\[
I_N[\chi;F]
=\mathcal Q_N[\chi;F]
+\mathcal U_N^\le[\chi;F]
+\mathcal D_N^{\mathrm{new}}[\chi;F].
\tag{6}
\]

The first two currents are the previously evaluated complete near-quartet families. Then

\[
\boxed{
\mathcal D_N^{\mathrm{new}}[\chi;1-\Phi_0]
=\mathcal D_N^{\mathrm{new}}[\chi;\Phi_N^{\mathrm{mid}}]
+\mathcal E_N^{\mathrm{deg}}[\chi],
}
\tag{7}
\]
\[
\mathcal E_N^{\mathrm{deg}}[\chi]
:=\mathcal D_N^{\mathrm{new}}
[\chi;\Phi_N^{\mathrm{low}}+\Phi_N^{\mathrm{high}}],
\]
\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\left(1+\sup_{X,\chi}
|\mathcal E_N^{\mathrm{deg}}[\chi]|\right)
\le\frac4{243}<\frac{12}{625}.
}
\tag{8}
\]

The supremum is over both arcs in (1), all transverse phases, and all original radial masks specified above. The retained insertion in (7) is one explicit finite sum with

\[
\boxed{\frac{N^2}{4}<k\le128N^2.}
\tag{9}
\]

No defect occupation, deformed bulk, or contact endpoint is removed from the middle-band current. Its pressure has not been evaluated by (8).

## Absolute convergence on every actual contact

The crucial estimate is uniform in the degree subset, including infinite subsets. On an actual mixed contour, write all \(N\) original particle coordinates as

\[
z_j=e^{-\delta\ell_j}e^{i\theta_j},\qquad
0\le\ell_j\le H,\qquad H=\frac{23}{4}.
\tag{10}
\]

The same conservative height bound covers the old and new contact tables. A common radial rescaling does not change \(Y\). After centering the heights at \(H/2\), define

\[
C=\sum_{j=1}^N
\cosh\!\left(\delta(\ell_j-H/2)\right)e^{i\theta_j},
\qquad
S=\sum_{j=1}^N
\sinh\!\left(\delta(\ell_j-H/2)\right)e^{i\theta_j}.
\tag{11}
\]

Then

\[
P_1=C-S,\qquad P_{-1}=\overline C+\overline S,
\qquad
\operatorname{Re}Y=|C|^2-|S|^2.
\]

By the arithmetic-geometric mean inequality,

\[
|Y|=|C-S|\,|C+S|
\le\frac{|C-S|^2+|C+S|^2}{2}
=|C|^2+|S|^2.
\]

Consequently

\[
|Y|-\operatorname{Re}Y
\le2|S|^2
\le2N^2\sinh^2(H\delta/2).
\tag{12}
\]

The entire Poisson expansion has the exact total variation

\[
\sum_{k\ge0}|\Phi_k(Y)|
=\exp\!\left[64\{|Y|-\operatorname{Re}Y\}\right].
\]

Combining this identity with (12) gives

\[
\boxed{
\sum_{k\ge0}|\Phi_k(Y)|
\le\exp\!\left[128N^2\sinh^2(H\delta/2)\right]
=\exp[O(\delta^2N^2)].
}
\tag{13}
\]

Thus every degree subset \(A\subseteq\mathbb Z_{\ge0}\), even depending on \(N\), defines a normally convergent entire insertion \(\Phi_A=\sum_{k\in A}\Phi_k\) with the same bound. The original conditional source is integrable on these fixed-rank mixed contours by the full-mode geometric estimate already proved in [quarter-contact-source.md](quarter-contact-source.md). Multiplication by (13) preserves that domination. There are finitely many contact branches at each rank, with the previously established finite coefficient variation.

It follows that the degree sum commutes with the complete original Gaussian integration and with every integral in (6). Each analytic insertion is transported by direct substitution at each listed contact. The matching sign, reverse-contact sign, intersection multiplicity, canonical rank, and original singlet factor

\[
(1-x)e^{-G},\qquad G=\sum_{m\ge1}\frac{g_m}{m},
\tag{14}
\]

remain unchanged. In particular, this argument does not take a large-rank limit before the canonical projection.

The complete source theorem and (13) immediately imply, uniformly over every degree subset \(A\),

\[
\limsup_N\frac1{N^2}
\log\left(1+\sup_{X,\chi,A}
|\mathcal Q_N[\chi;\Phi_A]|\right)\le\frac4{243},
\]
\[
\limsup_N\frac1{N^2}
\log\left(1+\sup_{X,\chi,A}
|\mathcal U_N^\le[\chi;\Phi_A]|\right)\le\frac4{243}.
\tag{15}
\]

At the slow radius, the additional term in (13) is \(o(N^2)\). These estimates hold directly for either root sign and do not require a complex mask to commute with conjugation.

## A sufficient original-field filter of strength four

The first-mode filter can be weakened from \(64\) to \(4\) for the original-cycle upper bound. Indeed, throughout (1),

\[
|1-x|^2
\le2+2|\eta|
\le2+\frac1{200}<\frac94,
\qquad
|h_1|\le8t\le2,
\]
\[
\operatorname{Re}x\le|\eta|\le\frac1{400}.
\]

Therefore

\[
\boxed{\operatorname{Re}x+|g_1|<4.}
\tag{16}
\]

For \(m\ge2\), put

\[
\beta_m=\max\{\operatorname{Re}x^m+|g_m|,0\}.
\]

The complete higher-mode estimate already proved in [extensive-defect-filter.md](extensive-defect-filter.md) gives

\[
0\le\beta_m
\le1-\frac{1-r^m}{16},
\qquad
\beta_m\le r^m+16t^m,
\qquad r=e^{-\delta},
\tag{17}
\]
\[
\log\prod_{m\ge2}(1-\beta_m)^{-1}
=O\!\left(\delta^{-1}\log(1/\delta)\right).
\tag{18}
\]

These inequalities retain the resonant modes \(4\mid m\).

On the original unitary gauge cycle, \(Y=|P_1|^2\). Integrating every original Gaussian angle first, then completing the radial estimate with \(|\chi|\le1\), gives

\[
\left|
\mathbb E\!\left[
\chi\,
\exp\!\sum_{m\ge1}\sqrt{\frac{h_m}{m}}
\left((1-x^m)Z_mP_m+\overline Z_mP_{-m}\right)
\right]\right|
\le
\exp\!\sum_{m\ge1}\frac{|g_m|}{m}|P_m|^2.
\tag{19}
\]

This is the original asymmetric field completion; no event in an auxiliary positive Gaussian representation replaces \(\chi\). The scalar contribution to the gauge modulus is \(\operatorname{Re}x^m\), and the original singlet satisfies

\[
|(1-x)e^{-G}|\le2e^{16/3}.
\tag{20}
\]

For any nonnegative sequence \(b_m<1\), the Haar Schur/Cauchy estimate is

\[
\int_{U(N)}
\exp\!\sum_m\frac{b_m}{m}|P_m|^2\,dU
\le\prod_m(1-b_m)^{-1}.
\tag{21}
\]

Equations (16)–(21), with the negative remaining first-mode coefficient dropped, prove

\[
\boxed{
|I_N[\chi;e^{-4Y}]|
\le B_N,\qquad
B_N:=2e^{16/3}
\prod_{m\ge2}(1-\beta_m)^{-1},
\qquad \log B_N=o(N^2).
}
\tag{22}
\]

The proof gives the same positive majorant after multiplying the original integrand by any nonnegative unitary-cycle insertion bounded by a constant times \(e^{-4Y}\). This stronger form is what is used below; it does not compare absolute values of two signed integrals.

All insertions depend on the common-center-invariant product \(P_1P_{-1}\). Hence the existing \(SU(N)\)-to-normalized-\(U(N)\) reduction applies without a new abelian factor.

## Complete low-degree estimate

On the unitary cycle put \(\lambda=64Y\ge0\), and choose \(z=15/16\). Since \(z^k\ge z^{K_N}\) for \(k\le K_N\),

\[
0\le\Phi_N^{\mathrm{low}}(Y)
\le
z^{-K_N}e^{-\lambda}
\sum_{k\ge0}\frac{(z\lambda)^k}{k!}
=z^{-K_N}e^{-4Y}.
\tag{23}
\]

Applying the positive majorant underlying (22) yields the actual full-source estimate

\[
\boxed{
|I_N[\chi;\Phi_N^{\mathrm{low}}]|
\le
\left(\frac{16}{15}\right)^{K_N}B_N.
}
\tag{24}
\]

Its raw upper rate is at most

\[
\ell=\frac14\log\frac{16}{15}.
\tag{25}
\]

In fact it is smaller than the already assigned contact cap. The convexity of \((1+s)^{-1}\) gives the strict trapezoidal estimate

\[
\log\frac{16}{15}
=\int_0^{1/15}\frac{ds}{1+s}
<
\frac1{30}\left(1+\frac{15}{16}\right)
=\frac{31}{480}.
\]

Thus

\[
\boxed{
\ell<\frac{31}{1920}<\frac4{243}<\frac{12}{625}.
}
\tag{26}
\]

This estimate sums the entire low range before taking a modulus. It includes degrees proportional to \(N^2\), not merely a fixed or sublinear set.

## Complete upper-tail estimate

On the original unitary cycle \(0\le Y\le N^2\). The ordinary exponential Markov estimate, applied directly to the complete Poisson tail, gives

\[
\begin{aligned}
0\le\Phi_N^{\mathrm{high}}(Y)
&\le2^{-128N^2}
e^{-\lambda}
\sum_{k\ge0}\frac{(2\lambda)^k}{k!}\\
&=2^{-128N^2}e^\lambda\\
&\le
\exp[-(128\log2-64)N^2].
\end{aligned}
\tag{27}
\]

No expansion of the physical source is used in this estimate. To bound its full conditional gauge modulus, use (16) and \(Y\le N^2\) to extract \(e^{4N^2}\), then apply (17)–(21) to every remaining mode. Consequently

\[
\boxed{
|I_N[\chi;\Phi_N^{\mathrm{high}}]|
\le
B_N\exp[-(128\log2-68)N^2].
}
\tag{28}
\]

The exponent is strictly negative, and in fact \(128\log2-68>20\). For example,

\[
\log2
=2\sum_{j\ge0}\frac{1}{(2j+1)3^{2j+1}}
>
\frac{56}{81}>\frac{11}{16}
\]

proves the last inequality without a numerical estimate. Equation (28) bounds the entire infinite degree tail of the original masked current.

## Subtraction of the completed contact family

Apply the exact identity (6) separately to the low and high insertions. Equations (15), (24), (26), and (28) imply

\[
\limsup_N\frac1{N^2}
\log\left(1+\sup_{X,\chi}
|\mathcal D_N^{\mathrm{new}}
[\chi;\Phi_N^{\mathrm{low}}]|\right)
\le\frac4{243},
\]
\[
\limsup_N\frac1{N^2}
\log\left(1+\sup_{X,\chi}
|\mathcal D_N^{\mathrm{new}}
[\chi;\Phi_N^{\mathrm{high}}]|\right)
\le\frac4{243}.
\tag{29}
\]

The high-range defect bound is obtained by exact subtraction from the exponentially small original high-range current. It does not claim that the high-degree insertion is exponentially small pointwise on a mixed contact contour. Its contour total variation is instead bounded by (13), which is exactly sufficient for (15).

The finite sum of the two currents in (29) has the maximum of their upper rates, not their sum. Combining (5) and (29) proves (7)–(8).

The statement holds, in particular, for the saved original Gaussian annulus

\[
\chi_{\mathrm{ann}}
=\mathbf1_{\{N/200<W_0<10N\}},
\qquad
W_0=\sum_{m\ge1}\sqrt{|h_m|/m}\,|Z_m|,
\tag{30}
\]

and for its intersection with any other already justified original radial event. This follows from the uniform quantifier on \(\chi\); no hard gauge filter is moved through the contact hierarchy. Thus the degree reduction may be combined directly with [defect-first-field-band.md](defect-first-field-band.md), while retaining both exact complementary errors.

## Original four-charge transfer and remaining problem

At every fixed rank, (7) is an identity of the original physical integrals before any external coefficient is extracted. The degree insertions are neutral, and all four fugacities, all original source modes, the complete Gaussian radial tails, and the unique singlet subtraction remain present.

Applying the original four-charge Cauchy functional to (7) therefore gives the corresponding exact coefficient identity. The error bound is uniform over the complete transverse phase torus and both saved scalar arcs, with the same original radial Cauchy factor. The raw cap \(4/243\) is unchanged from the completed near-quartet family. Hence the already proved local gap \(2561/243000\) and full Gaussian gap greater than \(1/250\) at localization strength at least \(256\) transfer unchanged at the saved small-charge target. No external coefficient is replaced by a coefficient of a limiting pole.

The remaining current is the whole actual contact hierarchy with the finite macroscopic insertion \(\Phi_N^{\mathrm{mid}}\). Its occupation range in (9) is a first-mode Poisson degree; it is neither the contact defect count nor the periodic-return order, and it is not the all-mode neutral degree used by the separate filter-completion route.

The argument does not evaluate a single packet with \(k=\nu N^2\) by a stable Gaussian saddle. Such an amplitude would require a uniform finite-rank remainder with the complete higher-mode bath. It also does not establish a pressure bound for the retained middle band, a new full-index equality region, or an entropy counterexample.
