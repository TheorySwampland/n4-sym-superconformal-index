# Monotone terminal support bound

Date: 2026-10-27. Batch 54, baseline c04434d. The exploration entry was reread in full. A complete support-circle certificate at one finite point extends to every larger radius on the constant-height outer plateau, provided each auxiliary vertex uses a fixed real nonpositive centering slope. The extension is pointwise and requires no angular refinement near the limiting corner.

The [terminal certificate](one-nome-positive-moment-circle-taylor-54-r0p95-1.json) now verifies the starting point \(r=19/20\) with largest vertex upper bound \(-0.268243915531079\) and largest auxiliary-cell upper bound \(-0.14324391553107899<-1/8\). Its physical sources, trial vectors, and complete error bounds are fixed at the established \(r=9/10\) reference. The actual-integral consequence, including the compactness and boundary arguments, is recorded in [the outer-closure proof](one-nome-outer-closure-positive-moment-cover-54.md). This note supplies the analytic implication and the limiting support formula used to choose suitable real slopes. No numerical worker or certificate rerun was used here.

## Monotone terminal theorem

Let \(f:\mathbb T\to\mathbb R\) be continuous, let \(a\ge0\) be fixed, and put

\[
 M_b(w)=\frac{w+b}{1+bw},\qquad
 R_b(w)=f(w)+2a\operatorname{Re}M_b(w),
 \qquad -1<b<1.
 \tag{1}
\]

For every \(-1<b\le b_0<1\) and every \(w\in\mathbb T\),

\[
 \boxed{R_b(w)\le R_{b_0}(w).}
 \tag{2}
\]

Indeed, writing \(w=e^{i\theta}\) and \(x=\cos\theta\) gives

\[
 \operatorname{Re}M_b(e^{i\theta})
 =\frac{(1+b^2)x+2b}{1+b^2+2bx},
 \qquad
 \frac{\partial}{\partial b}\operatorname{Re}M_b(e^{i\theta})
 =\frac{2(1-b^2)(1-x^2)}
        {(1+b^2+2bx)^2}\ge0.
 \tag{3}
\]

The denominator is positive for every \(|b|<1\). At the two real endpoints,

\[
 M_b(1)=1,\qquad M_b(-1)=-1
 \qquad(-1<b<1),
 \tag{4}
\]

so their values are constant and satisfy the same conclusion. The undefined expression at \(b=-1,w=1\) is never substituted: the theorem holds on the entire open terminal interval \(-1<b\le b_0\).

In the support-dual convention

\[
 f(w)-2\operatorname{Re}\{\bar\gamma M_b(w)\},
 \tag{5}
\]

the theorem applies to the exact fixed choice \(\gamma=-a\in\mathbb R_{\le0}\). A complex slope has an additional imaginary-part term and does not inherit (2). In particular, one must set its imaginary part exactly to zero and certify that real slope at the starting point; a previously certified complex slope cannot simply be reused under (2).

## Actual support scope

On the constant-height plateau, write

\[
 c(r)=r\exp\!\left[
 i\arcsin\!\left(\frac{Y_0(1-r^2)}{2r}\right)\right],
 \qquad
 s(r)=\operatorname{Re}\operatorname{arctanh}c(r),\qquad
 b(r)=\tanh(s_0-s(r)),
 \tag{6}
\]

where \(Y_0\) is the image-circle height at the unchanged base radius \(9/10\), and \(s_0=s(9/10)\). The reference imaginary parameter \(t\) is fixed in \(c=\tanh(s+it)\). Explicitly,

\[
 |c|^2=\frac{\sinh^2s+\sin^2t}{\cosh^2s-\sin^2t}.
 \tag{7}
\]

This increases with \(s>0\), since \(0<|t|<\pi/4\). Hence \(s(r)\) increases, \(b(r)\) decreases, and \(b(r)\to-1\) as \(r\to1\). Formula (2) therefore applies throughout \(r\ge r_0\) once it is certified at \(r_0\).

For each of the fixed auxiliary vertices \(j\), the established fixed-reference comparison has the complete support rate

\[
 C_j+
 \max_{|w|=1}
 \left\{2\operatorname{Re}h_j(w)
       -2\operatorname{Re}\bigl(\bar\gamma_jM_{b(r)}(w)\bigr)\right\}.
 \tag{8}
\]

Here \(C_j\) contains the fixed scalar and finite quadratic terms, and \(h_j\) is the complete analytic residual with its first harmonic restored. All physical coefficients, trial vectors, auxiliary vertices, and hence \(C_j,h_j\), stay at the same physical base. The nonpositive affine correction may be discarded as in [the fixed-height transfer theorem](one-nome-fixed-height-positive-moment-transfer-53.md).

Suppose an outward starting-point calculation, with exact real slopes \(\gamma_j=-a_j\le0\), proves that (8) is at most \(U_j\). Then the same \(U_j\) holds for every \(r\ge r_0\), \(r<1\). If a retained residual \(h_j^{\rm ret}\) is used, a uniform bound

\[
 \sup_{\mathbb T}2|h_j-h_j^{\rm ret}|\le E_j
 \tag{9}
\]

is added once to the retained support estimate. The value \(E_j\), and the fixed scalar and quadratic input errors, remain unchanged as \(b\) varies. No derivative of an omitted physical tail is needed for the monotone transfer.

The same fixed auxiliary domain and its 25 half-unit cells remain valid on the plateau. The actual Hölder interpolation adds \(1/8\) to a cell's largest vertex bound. Thus the terminal point certificate's strict vertex margin below \(-1/4\) yields a strict cell margin below \(-1/8\) uniformly on \(r\in[19/20,1)\).

This statement makes the support exponent uniform. The established finite-\(N\) comparison has uniform prefactors on each compact interval \([19/20,1-\delta]\). The outer-closure proof uses the separately controlled boundary annulus with \(\delta=2^{-74}\), whose total variation is bounded by \(e^{-N^2/8}\) for \(N\ge64\). This supplies the integrated boundary control without assuming that the compact-set Gaussian prefactor stays uniform as \(r\to1\).

## Limiting support value

For continuous \(f\), define

\[
 S_b(f)=\inf_{\gamma\in\mathbb C}
 \max_{w\in\mathbb T}
 \{f(w)-2\operatorname{Re}(\bar\gamma M_b(w))\},
 \qquad
 F=\max_{\mathbb T}f,\qquad f_1=f(1).
 \tag{10}
\]

Then

\[
 \boxed{\lim_{b\to-1}S_b(f)=\frac{F+f_1}{2},\qquad
 \gamma_*=-\frac{F-f_1}{4}.}
 \tag{11}
\]

The displayed \(\gamma_*\) is a single asymptotically optimal real nonpositive slope. More generally, for any fixed \(a\ge0\),

\[
 \lim_{b\to-1}\max_{\mathbb T}
 \{f(w)+2a\operatorname{Re}M_b(w)\}
 =\max\{F-2a,f_1+2a\}.
 \tag{12}
\]

To prove the upper bound in (12), take any sequence of maximizing points and a convergent subsequence. If its limit differs from \(1\), then \(M_b(w)\to-1\), giving at most \(F-2a\). If its limit is \(1\), use \(\operatorname{Re}M_b\le1\), giving at most \(f_1+2a\). Evaluation at \(w=1\) supplies the second lower bound; approaching a maximizer of \(f\) away from \(1\) supplies the first whenever it can be larger. Balancing the two values gives \(\gamma_*\) and the upper bound in (11).

The matching lower bound can be seen directly from positive measures. Standard finite-moment support duality gives

\[
 S_b(f)=
 \sup_{\substack{\mu\ge0,\ \mu(\mathbb T)=1\\
                  \int M_b(w)\,d\mu(w)=0}}
 \int f(w)\,d\mu(w).
 \tag{13}
\]

For a maximizer \(w_*\ne1\), pair \(w_*\) with

\[
 T_b(w_*)=M_{-b}(-M_b(w_*))
 =-\frac{(1+b^2)w_*+2b}{1+b^2+2bw_*}.
 \tag{14}
\]

The equal-weight pair is exactly feasible, and \(T_b(w_*)\to1\), so its objective tends to \((F+f_1)/2\). If \(F=f_1\), the preimages under \(M_b\) of \(\pm i\) are an exactly feasible pair whose two points tend to \(1\).

The weak limits of the feasible measures in (13) are exactly those with mass at least \(1/2\) at \(1\). Necessity follows because \(\operatorname{Re}M_b\to-1\) uniformly outside every fixed neighborhood of \(1\), while \(\operatorname{Re}M_b\le1\) everywhere. For the converse, write a proposed limit as \(t\delta_1+(1-t)\nu\), where \(t\ge1/2\) and \(\nu(\{1\})=0\). The feasible measure \((\nu+(T_b)_*\nu)/2\) tends to \((\nu+\delta_1)/2\). The feasible pullback \((M_{-b})_*\) of normalized circle measure tends to \(\delta_1\). Their convex combination with weights \(2(1-t)\) and \(2t-1\) has the required limit. These measures describe the linear support optimization; no physical saddle assertion is used.

## Rational slope and a quantitative alternative

A starting-point certificate may use any exact rational \(a\ge0\). If rational outward bounds satisfy \(\overline F\ge\max f\) and \(\overline q\ge f(1)\), put

\[
 B_0=\max\{\overline F-2a,\overline q+2a\}.
 \tag{15}
\]

Only the upper endpoint of an enclosure for \(f(1)\) is needed. When \(\overline F\ge\overline q\), the balanced rational choice \(a=(\overline F-\overline q)/4\) minimizes (15); otherwise \(a=0\) is sufficient. Formula (15) also handles any rational rounding of \(a\) without an unrecorded slope error.

For a mesh-free quantitative bound, suppose

\[
 |f(w)-f(1)|\le L|w-1|.
 \tag{16}
\]

For every \(\delta>0\) and \(0<\varepsilon_0<1\) satisfying

\[
 L^2\varepsilon_0^2\le4\delta^2(1-\varepsilon_0),
 \tag{17}
\]

the same fixed slope \(\gamma=-a\) certifies

\[
 \max_{\mathbb T}\{f+2a\operatorname{Re}M_b\}\le B_0+\delta
 \qquad(-1<b\le-1+\varepsilon_0).
 \tag{18}
\]

To verify it, write \(z=|w-1|\), \(\varepsilon=1+b\), and clear the positive denominator \(D=\varepsilon^2+(1-\varepsilon)z^2\). The margin for the target \(B_0+\delta\) is bounded below by

\[
 \begin{aligned}
 &\varepsilon^2(\delta-Lz)+\delta(1-\varepsilon)z^2\\
 &=\delta(1-\varepsilon)
 \left[z-\frac{L\varepsilon^2}{2\delta(1-\varepsilon)}\right]^2
 +\varepsilon^2
 \left[\delta-\frac{L^2\varepsilon^2}{4\delta(1-\varepsilon)}\right]\ge0.
 \end{aligned}
 \tag{19}
\]

The condition at \(\varepsilon_0\) implies the condition for every smaller \(\varepsilon\). For \(f=2\operatorname{Re}h\), one may take \(L=2\sup_{\overline{\mathbb D}}|h'|\). Alternatively, a whole-circle angular derivative bound \(K\ge\sup|f'(\theta)|\) gives \(L=\pi K/2\). If \(f\) is replaced by a retained analytic approximation with uniform value error \(E\), apply (15)–(19) to that approximation and add \(E\) to (18); its omitted tail needs no derivative bound.

## Cleared denominator criterion

For a general fixed complex slope \(\gamma=\alpha+i\beta\), write \(x=\cos\theta\), \(y=\sin\theta\). The support inequality \(f-2\operatorname{Re}(\bar\gamma M_b)\le B\) is equivalent, for \(|b|<1\), to

\[
 \begin{aligned}
 P(b,\theta)
 &=(1+b^2+2bx)(B-f)\\
 &\quad+2\alpha((1+b^2)x+2b)+2\beta(1-b^2)y
 \ge0.
 \end{aligned}
 \tag{20}
\]

This is a quadratic polynomial \(p_0+p_1b+p_2b^2\), with

\[
 p_0=B-f+2\alpha x+2\beta y,\qquad
 p_1=2x(B-f)+4\alpha,\qquad
 p_2=B-f+2\alpha x-2\beta y.
 \tag{21}
\]

On a parameter interval \([\ell,u]\), its three Bernstein coefficients are

\[
 P(\ell,\theta),\qquad
 p_0+\frac{\ell+u}{2}p_1+\ell u\,p_2,\qquad
 P(u,\theta).
 \tag{22}
\]

Nonnegativity of all three on the circle is a sufficient full-interval certificate. The limiting factors are preserved exactly:

\[
 P(-1,\theta)=2(1-\cos\theta)(B-f-2\alpha),\qquad
 P(b,0)=(1+b)^2(B-f(1)+2\alpha).
 \tag{23}
\]

One can factor these expressions before enclosing a corner arc. For a uniform retained-function error \(E\), subtract \(ED\) from the retained cleared margin, where \(D=1+b^2+2bx\); the same degeneracy is preserved. This polynomial criterion can be useful for complex-slope parameter patches. The completed terminal extension uses the simpler monotonic theorem (2).
