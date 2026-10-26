# Hyperbolic transport of the complete center covariance

Date: 2026-10-27. Batch 50, following commit 798924b. The complete interaction at centers with the same image-circle height is unitarily equivalent. After a real circle automorphism, its scalar, source, and quadratic form can all be evaluated at one reference center. The actual centering condition becomes one explicit moving linear constraint. This supplies a different certificate design for the remaining compact-center cover: at fixed height the operator does not vary, and the constraint vector has a uniform Lipschitz bound in hyperbolic distance.

The result retains every physical factor and the positivity constraint on the shape measure. A covariance bound in the new coordinates implies an actual finite-rank bound by transport back to the original centered coarea integral. No new negative band or complete cover is asserted here. The deductions await separate independent review.

## Reference and coordinate

Use the complete physical source and nested center domain from [the global center construction](one-nome-global-center-transport-45.md). In particular

\[
p=e^{-13/170-5\pi i/102},\qquad q=p^{50},\qquad \xi=ie^{-13/10}.
\tag{1}
\]

All operators in this note initially include mode one. Centering is imposed after transport. Put

\[
M_c(u)=\frac{u+c}{1+cu},\qquad
w=\operatorname{arctanh}c=s+it,
\qquad a=\tanh s,\qquad d=i\tan t.
\tag{2}
\]

The branch in (2) maps the unit disk to \(|t|<\pi/4\). Then

\[
\boxed{
c=\frac{a+d}{1+ad},\qquad M_c=M_d\circ M_a,
\qquad \frac{2\operatorname{Im}c}{1-|c|^2}=\tan(2t).
}
\tag{3}
\]

Thus the image-circle height depends only on \(t\). The parameter \(s\) changes its parametrization by the real disk automorphism \(M_a\). These identities follow directly from the addition formula for \(\tanh\); they do not approximate the actual phase profile.

The full complex factor operator is

\[
\mathsf K(c)=-\sum_{n\ge1}(D_{p^n}(c)+D_{q^n}(c))
+3\sum_{j,k\ge0}(D_{\xi p^jq^k}(c)-D_{\xi^2p^jq^k}(c)).
\tag{4}
\]

Its Hermitian real part is the real symmetric full moment operator \(H(c)\). As in the [origin analysis](one-nome-origin-all-shape-bound-47.md), the sums converge in operator norm, and the actual operators are trace class with exponentially decaying coefficients on compact nested sets.

## Exact unitary equivalence

Let \(\mathcal D_0\) be the analytic Dirichlet space modulo constants, with orthonormal basis

\[
e_k(u)=\frac{u^k}{\sqrt{k}},\qquad k\ge1,
\qquad
\|f\|_{\mathcal D_0}^2=\frac1\pi\int_{\mathbb D}|f'(u)|^2\,d^2u.
\tag{5}
\]

Composition by the real disk automorphism, modulo its constant term, has matrix

\[
(U_a)_{kl}=\sqrt{\frac{k}{l}}[u^k]M_a(u)^l.
\tag{6}
\]

The area change in (5) proves

\[
\boxed{U_a^*=U_a^T=U_{-a},\qquad U_a^*U_a=I.}
\tag{7}
\]

Its entries are real. In particular no boundedness assertion for composition by a nonreal disk map is needed.

For a physical factor \(A\), the nested self-map is

\[
T_A(c)=M_{-c}\circ(A\,\cdot)\circ M_c.
\]

Equation (3) gives

\[
T_A(c)=M_{-a}\circ T_A(d)\circ M_a.
\]

Composition operators reverse the order of composition of their maps. Consequently their normalized Dirichlet matrices obey

\[
\boxed{D_A(c)=U_aD_A(d)U_a^*.}
\tag{8}
\]

This includes the complete vector family, its positive Cayley remainder, and the entire physical interaction:

\[
\boxed{
B(c)=U_aB(d)U_a^*,\qquad
\mathsf K(c)=U_a\mathsf K(d)U_a^*,\qquad
H(c)=U_aH(d)U_a^*.
}
\tag{9}
\]

Here \(B=\tfrac12I-\operatorname{Re}V_p\), with \(V_p\) from the [complete Nyström estimate](one-nome-vector-nystrom-column-tail-48.md). The real part commutes with (8) because \(U_a\) is real orthogonal. All passages through the physical sums are justified by their locally uniform convergence. The spectrum of the full operator therefore depends only on the image-circle height. Its compression to the original centered subspace need not have constant spectrum.

## The source and centering condition

For any probability measure \(\rho\) on the unit circle with finite logarithmic energy, let

\[
y_k=\frac{\int u^k\,d\rho(u)}{\sqrt{k}},\qquad
b_k(a)=\frac{a^k}{\sqrt{k}},\qquad
\nu=(M_a)_*\rho,
\qquad z_k=\frac{\int u^k\,d\nu(u)}{\sqrt{k}}.
\tag{10}
\]

Then

\[
\boxed{z=b(a)+U_a^*y,\qquad
\|b(a)\|^2=-\log(1-a^2).}
\tag{11}
\]

The moment identity first follows term by term from (6). The area identity and the displayed norm give its \(\ell^2\) interpretation. The smooth circle automorphism preserves finite logarithmic energy.

Retain the full scalar \(S\) and source \(\tau\) of [the exact quadratic expansion](one-nome-global-center-transport-45.md), now allowing their first entries. Define

\[
E_c(\rho)=\operatorname{Re}S(c)
+2\operatorname{Re}(\tau(c)^*y)
+y^*(H(c)-I)y.
\tag{12}
\]

This is the complete real mean-field action, including Haar logarithmic energy. Real circle transport gives the exact identity

\[
\boxed{E_c(\rho)=E_d(\nu).}
\tag{13}
\]

To verify it, substitute \(M_c=M_d\circ M_a\) into the physical pair product and use

\[
|M_a(u)-M_a(v)|
=\frac{(1-a^2)|u-v|}{|1+au|\,|1+av|}.
\tag{14}
\]

The two one-body logarithms and the constant in (14) are exactly the Haar contributions to \(\tau\) and \(S\). Expansion using (11) gives the equivalent coefficient identities

\[
\boxed{\begin{aligned}
\tau(c)&=U_a\{\tau(d)+(H(d)-I)b\},\\
\operatorname{Re}S(c)&=\operatorname{Re}S(d)
+2\operatorname{Re}(\tau(d)^*b)+b^*(H(d)-I)b.
\end{aligned}}
\tag{15}
\]

The identities hold first where the original source Fourier expansion converges after substitution. The nested physical factor product and its locally convergent logarithmic expansion extend them throughout the stated domain. Thus (15) does not sum the original physical Fourier series outside its convergence region.

The actual centered shape has \(y_1=0\). Define

\[
v_a=U_a^*e_1,
\qquad
(v_a)_k=\sqrt{k}(1-a^2)a^{k-1}.
\tag{16}
\]

It has norm one, and \(v_a^*b=a\). Therefore

\[
\boxed{y_1=0\quad\Longleftrightarrow\quad v_a^*z=a.}
\tag{17}
\]

This is a complex equality: the imaginary part is zero as well. Conversely, every probability measure \(\nu\) satisfying (17) pulls back to an actual centered probability measure. Equivalently, (17) says \(\int M_{-a}(u)\,d\nu(u)=0\). Positivity of measures is preserved in both directions.

Consequently the full centered variational problem at \(c\) is exactly the same energy at \(d\), restricted to the moving affine constraint (17). The scalar and source do not have to be separately differentiated along \(s\).

## A uniform moving-vector estimate

For real \(a,b\in(-1,1)\), direct summation yields

\[
\langle v_a,v_b\rangle
=\frac{(1-a^2)(1-b^2)}{(1-ab)^2}.
\tag{18}
\]

Putting \(a=\tanh s\), \(b=\tanh s_0\), one obtains

\[
\boxed{
\langle v_s,v_{s_0}\rangle=\operatorname{sech}^2(s-s_0),
\qquad
\|v_s-v_{s_0}\|=\sqrt2\,|\tanh(s-s_0)|.
}
\tag{19}
\]

In particular \(\|\partial_s v_s\|=\sqrt2\), even when the original center radius is close to one. For a finite projection \(P_J\), its exact remaining norm is

\[
\boxed{
\|(I-P_J)v_a\|^2
=a^{2J}\bigl[(J+1)-Ja^2\bigr].
}
\tag{20}
\]

Equations (19) and (20) control radial variation and truncation separately. They do not say that a fixed number of monomial modes resolves the limit \(a\to1\).

## A fixed-reference covariance certificate

Let \(G\ge0\) be a finite Hermitian matrix on reference modes \(1,\ldots,M\), extended by zero. For \(h_k(u)=u^k/\sqrt{k}\), write

\[
q_0=\sum_{k=1}^M\frac{G_{kk}}k,
\qquad
q_n=\sum_{k=1}^{M-n}\frac{G_{k,k+n}}{\sqrt{k(k+n)}},
\qquad \eta_n=\sqrt n\,\overline{q_n}\quad(n\ge1).
\tag{21}
\]

All harmonics, including the first, are retained in \(\eta\). Jensen's inequality gives, for every probability measure \(\nu\),

\[
z^*Gz\le q_0+2\operatorname{Re}(\eta^*z).
\tag{22}
\]

Suppose the full reference operator has a gap

\[
A=I-H(d)+G\ge\gamma I>0,
\qquad w=\tau(d)+\eta.
\tag{23}
\]

Completing the square on the affine hyperplane \(v_a^*z=a\) proves

\[
\boxed{
E_c(\rho)\le \mathcal R_d(a;G):=
\operatorname{Re}S(d)+q_0+w^*A^{-1}w
-\frac{|a-v_a^*A^{-1}w|^2}{v_a^*A^{-1}v_a}.
}
\tag{24}
\]

Indeed the unconstrained maximizer of \(2\operatorname{Re}(w^*z)-z^*Az\) is \(A^{-1}w\). Enforcing the one complex linear equality subtracts exactly the last nonnegative term in (24). The formula uses the complete inverse, not a principal inverse without a tail estimate.

At fixed height, \(A,w,S,q_0\) are independent of \(s\). The only varying data in (24) are \(a=\tanh s\) and the explicit unit vector (16). Thus one gap estimate and one inverse enclosure can serve a whole radial interval. Whether a selected finite \(G\) makes (24) negative is a separate mathematical and numerical question.

There is also a cost-free way to regularize the constraint direction. If only the compression of \(A\) to \(v_a^\perp\) has a strict gap, choose \(\kappa\ge0\) large enough that

\[
A_\kappa=A+\kappa v_av_a^*\ge\gamma I>0.
\tag{24a}
\]

Such a choice exists by the Schur complement of the gapped compression. Since \(|v_a^*z|^2=a^2\) on the actual affine constraint, the valid rate is

\[
\boxed{
\operatorname{Re}S(d)+q_0+\kappa a^2+w^*A_\kappa^{-1}w
-\frac{|a-v_a^*A_\kappa^{-1}w|^2}{v_a^*A_\kappa^{-1}v_a}.
}
\tag{24b}
\]

The expression is independent of the chosen admissible \(\kappa\): it is the same constrained quadratic maximum. The term \(\kappa a^2\) is retained exactly, not estimated by a second Jensen inequality. After transport back, this extra matrix is \(\kappa e_1e_1^*\), whose centered compression vanishes. Thus lack of a full gap solely in the known constraint direction does not itself obstruct this method. A fixed full gap as in (23) remains the simpler option for sharing one inverse across an interval.

## Transfer to the actual finite-rank integral

The preceding bound is not limited to a formal empirical-measure principle. It can be used in the original centered Haar comparison without replacing that measure by a Gaussian or by a nonlinear delta constraint in the reference coordinate.

Put

\[
G_c=U_aGU_a^*,\qquad
q_c=q_0+2\operatorname{Re}(\eta^*b)-b^*Gb,
\qquad
\eta_c=U_a(\eta-Gb).
\tag{25}
\]

Substitute (11) into (22). It gives the exact pointwise covariance inequality on the original centered shape,

\[
y^*G_cy\le q_c+2\operatorname{Re}(\eta_c^*y).
\tag{26}
\]

Although \(G_c\) need not have finite monomial support, it is positive and finite rank. Its columns and \(\eta_c\) are analytic on an annulus larger than the unit circle for \(|a|<1\), with uniform exponential coefficient decay on compact \(a\)-sets. Hence they satisfy the same weighted summability hypotheses as the actual kernel in the [negative-quadratic centered Haar estimate](one-nome-negative-quadratic-rate-47.md).

Equations (9), (15), and (25) give

\[
I-H(c)+G_c=U_aAU_a^*\ge\gamma I,
\qquad
\tau(c)+\eta_c=U_a(w-Ab).
\tag{27}
\]

Compress (27) to the original \(e_1^\perp\) subspace. The scalar-plus-resolvent rate in that actual centered estimate equals (24), because its completed square is precisely the constrained optimization already evaluated there. The determinant belongs to the actual trace-class operator \(H(c)-G_c\); no scalar infinite-dimensional majorant is inserted into it.

Therefore, on any compact part of the actual center profile where (23) holds uniformly and \(\mathcal R_{d(r)}(a(r);G(r))\le-\delta<0\), with uniformly controlled analytic finite-rank Gram data, the actual shape integral has the same type of bound as batch 48:

\[
\boxed{\operatorname{TV}(\text{that center interval})
\le C N^4e^{-\delta N^2}.}
\tag{28}
\]

The bounded center Jacobian and scalar \(|1-c^2|^{-2}\) are included in \(C\). Uniform weighted coefficient bounds and a uniform positive gap are part of the hypothesis. An isolated finite-matrix optimization is not such a certificate.

## Positive transport when the height changes

The same coordinate improves transport of an existing positive vector estimate. Let

\[
Y_* = \frac{\sinh(13/340)}{\sin(5\pi/204)},
\qquad h_* = \frac12\arctan Y_*.
\tag{29}
\]

The vector operator \(B(\tanh w)\) is positive and operator-valued harmonic on the strip \(|\operatorname{Im}w|<h_*\). This follows from the nested contraction identity and norm-analyticity established in the [Harnack band proof](one-nome-center-harnack-band-49.md).

For \(|t|,|t_0|<h_*\), put

\[
q(t)=\tan\frac{\pi t}{4h_*},\qquad
\delta(t,t_0)=\frac{|q(t)-q(t_0)|}{1-q(t)q(t_0)},
\qquad
\vartheta(t,t_0)=\frac{1-\delta(t,t_0)}{1+\delta(t,t_0)}.
\tag{30}
\]

The conformal map \(w\mapsto\tanh(\pi w/(4h_*))\) sends this strip to the unit disk. Apply the ordinary positive harmonic Harnack inequality after the disk automorphism sending \(it_0\) to zero. For every vector this gives the Loewner inequality

\[
B(i\tan t)\ge\vartheta(t,t_0)B(i\tan t_0).
\tag{31}
\]

Together with (9), this transports any existing reference point \(c_0=\tanh(s_0+it_0)\):

\[
\boxed{
B(c)\ge
\vartheta(t,t_0)\,
U_{\tanh(s-s_0)}B(c_0)U_{\tanh(s-s_0)}^*.
}
\tag{32}
\]

There is no loss from horizontal motion. If \(B(c_0)\ge N_0-\varepsilon I\) is the complete batch-48 Nyström estimate, then (32) immediately gives

\[
B(c)\ge \vartheta U_{\tanh(s-s_0)}N_0U_{\tanh(s-s_0)}^*
-\vartheta\varepsilon I.
\tag{33}
\]

The transformed finite-rank columns are analytic rational functions, so their truncation must still be bounded. Equation (33) preserves the already certified complete operator error before that additional truncation. It does not require recalculating the original physical vector columns.

## Continuation target

The new task is to find a small family of reference-height Gram matrices with full gap (23), then bound the scalar function (24) across the corresponding \((s,t)\) intervals. A height interval can use exact operator estimates at its small purely imaginary reference centers or the positive transport (32), while (19) controls the moving centering constraint. The known origin and boundary bounds remain available.

This formulation retains every physical mode, every complex centered moment, and the exact shape covariance constraint. It proves an operator reduction and a finite-rank certificate implication. It does not prove that such a negative finite cover exists, evaluate the complete one-nome integral, or establish any new four-charge coefficient window.
