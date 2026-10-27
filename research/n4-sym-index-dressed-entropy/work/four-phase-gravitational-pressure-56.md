# Four-phase gravitational pressure at the confined modulus

Date: 2026-10-27. This note determines whether a complete four-phase zero-pressure bound at the moduli of the [completed confined limit](one-nome-full-cycle-limit-55.md) would contradict the [original universal coefficient-window statement](../input/81-n4-sym-index-dressed-entropy.md). It would not: the exact gravitational Legendre supremum at these moduli is zero. Every fixed interior charge has a strictly negative entropy-minus-cost value; the supremum is approached only as the charge tends to the excluded zero-charge boundary. No radial certificate is rerun or extended here. The new result is an elementary consequence of the original algebraic sheet and remains subject to separate review.

## Necessary canonical lower bound

Use the original four index charges and independent fugacities, in their original order:

\[
 \alpha=(\alpha_1,\alpha_2,\alpha_3,\alpha_4),\qquad
 (x_1,x_2,x_3,p),\qquad q=x_1x_2x_3/p.
\tag{1}
\]

Fix an inverse-modulus vector in the physical chamber,

\[
 \beta=(c,c,c,d),\qquad c>0,\quad 0<d<3c.
\tag{2}
\]

Thus \(|x_i|=e^{-c}\), \(|p|=e^{-d}\), and \(|q|=e^{-(3c-d)}\). The four phases vary independently; the phase of \(q\) is always their balanced combination. Put

\[
 \begin{aligned}
 B_N(\beta)&=\sum_{a\in\mathbb Z^4}|c_N(a)|e^{-\beta\cdot a},\\
 Q_N(\beta)&=\int_{[0,2\pi]^4}
   |\mathcal I_N(e^{-\beta+i\vartheta})|^2
   \frac{d^4\vartheta}{(2\pi)^4}
   =\sum_{a\in\mathbb Z^4}|c_N(a)|^2e^{-2\beta\cdot a},\\
 M_N(\beta)&=\sup_{\vartheta\in[0,2\pi]^4}
   |\mathcal I_N(e^{-\beta+i\vartheta})|.
 \end{aligned}
\tag{3}
\]

The notation in the integrand of (3) means the four fugacities in (1), with the dependent nome always balanced. At fixed rank the exact index is analytic on a neighborhood of this compact physical torus; its Laurent expansion gives the displayed Parseval identity. In particular these quantities are finite. The constant coefficient is one: every nonconstant single-letter monomial has strictly positive original grading \(j=2(a_1+a_2+a_3)+3a_4\). Hence \(B_N,Q_N,M_N\ge1\).

For the exact window in the question, let

\[
 S_{N,\epsilon}(\alpha)=\sum_{a\in W_{N,\epsilon}(\alpha)}|c_N(a)|,
 \qquad K_{N,\epsilon}=\#W_{N,\epsilon}(\alpha)
 \le(2\epsilon N^2+2)^4.
\tag{4}
\]

The elementary weighted inequalities, valid at every rank, are

\[
 \begin{aligned}
 B_N(\beta)
 &\ge e^{-N^2(\beta\cdot\alpha+\epsilon\|\beta\|_1)}
       S_{N,\epsilon}(\alpha),\\
 Q_N(\beta)^{1/2}
 &\ge \frac{e^{-N^2(\beta\cdot\alpha+\epsilon\|\beta\|_1)}}
             {\sqrt{\max\{1,K_{N,\epsilon}\}}}
       S_{N,\epsilon}(\alpha),\\
 M_N(\beta)&\ge Q_N(\beta)^{1/2}.
 \end{aligned}
\tag{5}
\]

The second line is Cauchy–Schwarz on that finite window. Its only loss is polynomial in \(N\); no coefficient outside the fixed window is used.

Assume the original universal statement. For every fixed \(\alpha\in\mathscr D\), its entropy \(\widehat s_{\mathrm{dress}}(\alpha)\) is positive, as shown by the small regular core construction in [the dressing geometry](geometry.md). Monotonicity in the window radius shows that the fixed-\(\epsilon\) lower rate of \(\log(1+S_{N,\epsilon})/N^2\) is at least that entropy. This positive rate permits removal of the added one for sufficiently large rank. First take the all-integer-rank lower limit in (5), then let \(\epsilon\downarrow0\). One obtains the necessary bounds

\[
 \boxed{
 \begin{aligned}
 \liminf_{N\to\infty}N^{-2}\log B_N(\beta)
 &\ge\mathcal P_{\mathrm{grav}}(\beta),\\
 \liminf_{N\to\infty}N^{-2}\log Q_N(\beta)^{1/2}
 &\ge\mathcal P_{\mathrm{grav}}(\beta),\\
 \liminf_{N\to\infty}N^{-2}\log M_N(\beta)
 &\ge\mathcal P_{\mathrm{grav}}(\beta),\\
 \mathcal P_{\mathrm{grav}}(\beta)
 &=\sup_{\alpha\in\mathscr D}
   \bigl[\widehat s_{\mathrm{dress}}(\alpha)-\beta\cdot\alpha\bigr].
 \end{aligned}}
\tag{6}
\]

Thus the squared norm itself has necessary lower rate \(2\mathcal P_{\mathrm{grav}}(\beta)\). Taking the supremum over \(\alpha\) in (6) does not interchange a limit with an optimization: the same canonical lower limit bounds each fixed-charge expression separately. No assumption about charge tightness, coefficient signs, or a selected subsequence is needed. Conversely, the local assertion alone supplies no canonical upper bound, because it need not control charges escaping all fixed intensive windows.

## The original sheet in angular coordinates

For a regular core \(b=(q_1,q_2,q_3,j_1,j_2)\in B\), write

\[
 \begin{gathered}
 Q=q_1+q_2+q_3,\quad
 K=q_1q_2+q_1q_3+q_2q_3,\quad
 T=q_1q_2q_3,\quad s=\sqrt{A(b)}>0,\\
 \theta_i=\arg(q_i+is),\qquad
 \psi_a=\arg(j_a+is),\qquad 0<\theta_i,\psi_a<\pi.
 \end{gathered}
\tag{7}
\]

The definition \(A=K-(j_1+j_2)/2\) and the exact sheet equation \(T+j_1j_2/2=(Q+1/2)A\) are together equivalent to

\[
 \prod_{i=1}^3(q_i+is)
 =-\frac12(j_1-is)(j_2-is).
\tag{8}
\]

Consequently the sum of the five angles is congruent to \(\pi\) modulo \(2\pi\). The original pairwise charge inequalities select the correct branch without any assumption that the individual charges are positive. If \(\gamma_i,\gamma_j\) are any two of these angles, then

\[
 \frac{b_i+b_j}{s}
 =\cot\gamma_i+\cot\gamma_j
 =\frac{\sin(\gamma_i+\gamma_j)}{\sin\gamma_i\sin\gamma_j}
 \ge0,
\tag{9}
\]

so \(\gamma_i+\gamma_j\le\pi\). Summing all ten pairs gives a total angle at most \(5\pi/2\). The only positive odd multiple of \(\pi\) in that range is therefore

\[
 \boxed{\theta_1+\theta_2+\theta_3+\psi_1+\psi_2=\pi.}
\tag{10}
\]

All pairwise inequalities are in fact strict at such a core, since the other three angles are positive. In particular \(\pi(b)\in\mathscr D\), using the exact domain \(\alpha_i>0\), \(\alpha_i+\alpha_4>0\) from the dressing geometry.

The cost is invariant along the original index-line direction and is exactly

\[
 \begin{aligned}
 \beta\cdot\pi(b)
 &=cQ+d j_1+(3c-d)j_2,\\
 \frac{\beta\cdot\pi(b)}s
 &=c\sum_{i=1}^3\cot\theta_i
   +d\cot\psi_1+(3c-d)\cot\psi_2.
 \end{aligned}
\tag{11}
\]

This retains both spins, all five original pairwise constraints, and the exact quotient geometry.

## A global entropy–cost inequality

Set \(\Psi=\psi_1+\psi_2\in(0,\pi)\). Since the cotangent is decreasing on \((0,\pi)\), both spin cotangents exceed \(\cot\Psi\). The two spin costs are positive and sum to \(3c\), so

\[
 d\cot\psi_1+(3c-d)\cot\psi_2
 \ge3c\cot\Psi.
\tag{12}
\]

For three positive angles with fixed sum \(3\theta<\pi\),

\[
 \sum_{i=1}^3\cot\theta_i\ge3\cot\theta.
\tag{13}
\]

One proof is pair averaging: whenever \(a+b<\pi\),
\(\cot a+\cot b=\sin(a+b)/(\sin a\sin b)\ge2\cot((a+b)/2)\).
Alternatively the sum tends to \(+\infty\) on the boundary at fixed total below \(\pi\), and its stationary equations force equal sines; supplementary angles are excluded by the fixed total. This proves the global inequality even when one original angle is obtuse.

Combining (10)–(13), with \(\Psi=\pi-3\theta\), gives

\[
 \frac{\beta\cdot\pi(b)}s
 \ge3c(\cot\theta-\cot3\theta)
 =\frac{6c\cos\theta}{\sin3\theta},
 \qquad 0<\theta<\frac\pi3.
\tag{14}
\]

The remaining one-variable minimum is exact. For \(t=\tan\theta\in(0,\sqrt3)\),

\[
 \frac{\sin3\theta}{\cos\theta}
 =\frac{t(3-t^2)}{1+t^2},\qquad
 \frac{d}{dt}\frac{t(3-t^2)}{1+t^2}
 =\frac{3-6t^2-t^4}{(1+t^2)^2}.
\tag{15}
\]

Its unique maximum has \(t^2=2\sqrt3-3\), and the squared maximum is \(6\sqrt3-9\). Hence the original regular sheet obeys the global bound

\[
 \boxed{
 \beta\cdot\pi(b)
 \ge 2c\sqrt{3+2\sqrt3}\,\sqrt{A(b)}.
 }
\tag{16}
\]

Continuity extends (16) to the ordinary closure \(\overline B\). This argument has not replaced the sheet by an equal-charge ansatz: only the global lower bound (13) averages its angular variables.

## Evaluation at the requested modulus

Now specialize to

\[
 c=\frac{13}{10},\qquad d=\frac{13}{170},\qquad
 3c-d=\frac{65}{17}.
\tag{17}
\]

Define

\[
 k=\frac{13}{5}\sqrt{3+2\sqrt3},\qquad
 \eta=\frac{2\pi}{k}.
\tag{18}
\]

The strict inequality \(k>2\pi\) is elementary. Indeed,
\(k>(13/5)\sqrt6>44/7>2\pi\); the middle inequality follows by squaring from \(49686>48400\), and the last uses \(\pi<22/7\). For orientation only, \(k\approx6.61039537\), \(k-2\pi\approx0.32721006\), and \(\eta\approx0.95050068\). These decimal values are not used in the proof.

For every feasible dressed pair \((b,r)\), the five physical cost coefficients are
\((c,c,c,d,3c-d)\), all positive. Thus

\[
 \beta\cdot\pi(r)\ge0,\qquad
 2\pi\sqrt{A(b)}
 \le\eta\,\beta\cdot\pi(b)
 \le\eta\,\beta\cdot\alpha,
 \qquad \pi(b+r)=\alpha.
\tag{19}
\]

Taking the original dressing supremum gives, throughout the original domain,

\[
 \boxed{
 \widehat s_{\mathrm{dress}}(\alpha)
 \le\eta\,\beta\cdot\alpha,
 \qquad
 \widehat s_{\mathrm{dress}}(\alpha)-\beta\cdot\alpha
 \le-(1-\eta)\beta\cdot\alpha<0,
 \qquad \alpha\in\mathscr D.
 }
\tag{20}
\]

Here \(\beta\cdot\alpha>0\): if \(\alpha_4\ge0\), this follows from \(\alpha_i>0\); if \(\alpha_4<0\), use \(\alpha_i>-\alpha_4\) and \(d<3c\). Equation (20) includes every dressing phase and every interior interface, with the same original five-charge and index-line constraints.

The supremum in (6) is nevertheless zero. To obtain its lower bound, use the regular equal-charge cores

\[
 b(q)=(q,q,q,j(q),j(q)),\qquad
 j(q)=\frac{(1+4q)^{3/2}-1-6q}{2},\qquad q>0.
\tag{21}
\]

For sufficiently small \(q\), one has \(j(q)=3q^2-2q^3+O(q^4)>0\), \(A(b(q))=2q^3+O(q^4)>0\), and
\(\alpha(q)=\pi(b(q))=(q+j(q),q+j(q),q+j(q),0)\in\mathscr D\).
The exact sheet equation holds, and the undressed core is feasible at this charge. Its entropy-minus-cost tends to zero. Together with (20), this proves

\[
 \boxed{
 \mathcal P_{\mathrm{grav}}
 \left(\frac{13}{10},\frac{13}{10},\frac{13}{10},\frac{13}{170}\right)
 =0.
 }
\tag{22}
\]

The value is not attained at any fixed \(\alpha\in\mathscr D\). No assertion about the excluded zero-entropy boundary has been inserted into the original conjecture; approaching it only evaluates a supremum over allowed positive charges.

The same sufficient zero-pressure criterion holds for every nome split in (2) whenever

\[
 c>\frac{\pi}{\sqrt{3+2\sqrt3}}\approx1.23565089.
\tag{23}
\]

This is a sufficient region derived from (16), not a claim that its boundary is the exact gravitational canonical transition.

## Consequence for phase coverage

A bound \(\limsup_NN^{-2}\log M_N(\beta)\le0\), or directly the analogous bound for \(Q_N(\beta)^{1/2}\), would contradict the universal window claim if \(\mathcal P_{\mathrm{grav}}(\beta)>0\). At the requested moduli, (22) makes the necessary lower bound exactly zero, already supplied by the vacuum coefficient. Thus even a complete uniform four-phase zero-pressure theorem at these same moduli would be compatible with the original claim. At every fixed interior charge, (20) leaves a strict margin between the gravitational entropy and the elementary Cauchy cost \(\beta\cdot\alpha\).

The completed batch-55 result proves a nonzero confined limit at one complex fugacity point and on a small open neighborhood. Such a result does not bound the norm over the entire four-phase torus. Even pointwise zero pressure at each phase would need additional uniform or integral control to exclude rank-dependent moving peaks. These distinctions remain relevant, but repairing them at the present moduli cannot produce the proposed gravitational-pressure contradiction.

The original universal coefficient-window statement remains unresolved. A phase-norm contradiction would require another modulus with a positive value in (6), or a different weighted or localized coefficient inequality that detects a fixed interior charge.
