# Zero accumulation in the complete source family

Date: 2026-10-28. Status: analytic result for an exact marked physical source; no finite-density coefficient lower bound. The complete entry, current report, and pinned ordinary-core source-amplitude and scalar-onset notes were reread for this continuation. The derivation awaits independent review.

Two exact-source mechanisms obstruct unrestricted zero-free continuation. The first gives zeros of a marked physical source near a calculable real-strength transition. The second uses the inherited high-density ordinary-core amplitude and exact root descent to force actual zeros of the meromorphically continued index within \(O(N^{-2})\) of its scalar onset root. The latter applies to every sufficiently large rank in two specified congruence classes; it does not assert a lower bound on an original coefficient window. The zeros may lie outside the original convergence chamber. The finite-density fifth-root endpoint \(s=2\) remains unevaluated.

## Physical source

Use the original variables \((x,u,v,p,q)=(x_1,x_2,x_3,y,x_1x_2x_3/y)\). Fix

\[
0<x,t<1,\qquad (x,u,v,p,q)=(x,t,t,t,xt).
\tag{1}
\]

All five fugacities are strictly inside the original convergence chamber, and their physical balance is exact. The complete single-letter source is

\[
f_m=x^m+g_m,\qquad
g_m=\frac{(1-x^m)^2t^m}{1-(xt)^m}>0.
\tag{2}
\]

Introduce one auxiliary marker \(w\), used once per regular-source occurrence:

\[
\mathcal I_N(w)
=\int_{SU(N)}dU\,
\exp\left[\sum_{m\ge1}\frac{x^m+w g_m}{m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)\right].
\tag{3}
\]

The marker has no Adams substitution. The original index at (1) is \(\mathcal I_N(1)\); \(w\) is not an additional physical fugacity. Every mode and the complete SU subtraction remain in (3).

Put

\[
G=\sum_{m\ge1}\frac{g_m}{m}<\infty,
\qquad n=N^2.
\]

The scalar reference measure is positive. The elementary bound \(\left||\operatorname{Tr}U^m|^2-1\right|\le n-1\) therefore gives

\[
|\mathcal I_N(w)|
\le \mathcal I_N(0)e^{(n-1)|w|G},
\qquad
\mathcal I_N(0)=\prod_{j=2}^N(1-x^j)^{-1}.
\tag{4}
\]

Uniform convergence of the source on the compact gauge group makes \(\mathcal I_N(w)\) entire for every fixed rank. The scalar product in (4) is bounded uniformly in rank. In particular, \(n^{-1}\log^+|\mathcal I_N(w)|\) is bounded on each fixed complex \(w\)-disk.

## Exact threshold

Define

\[
h_m=\frac{g_m}{1-x^m}
=\frac{t^m-(xt)^m}{1-(xt)^m},
\qquad
w_c=\frac1{h_1}
=\frac{1-xt}{(1-x)t}>1.
\tag{5}
\]

For every \(m\ge1\),

\[
h_m\le h_1,
\tag{6}
\]

strictly when \(m>1\). Indeed, with \(a=xt\),

\[
\frac{t^m-a^m}{t-a}
=\sum_{j=0}^{m-1}t^{m-1-j}a^j
\le\sum_{j=0}^{m-1}a^j
=\frac{1-a^m}{1-a}.
\]

Thus, for real \(0\le w<w_c\), all coefficients

\[
b_m(w)=x^m+w g_m
\tag{7}
\]

lie in \([0,1)\). The usual character expansion has only nonnegative terms in the variables \(b_m\), and full symmetric-group orthogonality bounds the finite-rank Haar moment by its unrestricted value. Explicitly,

\[
\mathcal I_N(w)
\le e^{-\sum_m b_m(w)/m}
\prod_{m\ge1}\frac1{1-b_m(w)}<\infty.
\tag{8}
\]

The right side is independent of rank and finite because \(b_m(w)\) decays exponentially with \(m\). This uses the bound

\[
\sum_{\substack{\mu\vdash |\lambda|\\\ell(\mu)\le N}}
\chi^\mu(\lambda)^2\le z_\lambda
\]

inside the exact character expansion; it does not replace a signed physical coefficient by an unsigned count.

For these real source strengths, Jensen's inequality and

\[
\int_{SU(N)}|\operatorname{Tr}U^m|^2\,dU=\min(m,N)
\]

also give \(\mathcal I_N(w)\ge1\). The SU moment equals the U(N) moment because the integrand is invariant under an overall unitary phase. Therefore

\[
\boxed{
\lim_{N\to\infty}\frac1n\log\mathcal I_N(w)=0,
\qquad 0\le w<w_c.
}
\tag{9}
\]

At \(w=w_c\), only the first mode reaches one; all higher modes remain below one. For \(w>w_c\), the first mode satisfies

\[
b_1(w)-1=g_1(w-w_c)>0.
\tag{10}
\]

## Positive pressure beyond the threshold

Fix real \(w>w_c\). The integrand in (3) is positive. The lower bound here is for that complete positive auxiliary integral, with all its physical source modes retained.

Use the probability density

\[
\rho_r(\theta)=1+2r\cos\theta,
\qquad 0<r<1/2,
\]

relative to \(d\theta/(2\pi)\). It has \(\widehat\rho_r(1)=r\) and all higher positive Fourier coefficients zero. Weyl integration followed by Jensen's inequality under \(\rho_r^{\otimes N}\) gives

\[
\begin{aligned}
\log\mathcal I_N(w)\ge{}&
N(N-1)\bigl(b_1(w)-1\bigr)r^2\\
&+(N-1)\sum_{m\ge1}\frac{b_m(w)}m
-N\int\rho_r\log\rho_r\,\frac{d\theta}{2\pi}
-\log N!.
\end{aligned}
\tag{11}
\]

To check the complete quadratic term, the source expectation is

\[
\mathbb E_{\rho_r^{\otimes N}}|\operatorname{Tr}U^m|^2
=N+N(N-1)|\widehat\rho_r(m)|^2,
\]

while the logarithmic Vandermonde expectation per pair is \(-2r^2\). The diagonal source terms and the SU subtraction produce exactly the second term in (11). All displayed integrals are finite, since \(\rho_r\) is positive and smooth and the logarithmic collision singularity is integrable.

Divide (11) by \(n\), take the all-integer-rank lower limit, and then let \(r\uparrow1/2\). This proves

\[
\boxed{
\liminf_{N\to\infty}\frac1n\log\mathcal I_N(w)
\ge\frac{g_1}{4}(w-w_c)>0,
\qquad w>w_c.
}
\tag{12}
\]

No assertion about the exact pressure above the transition is needed.

## Zeros at every sufficiently large rank

**Theorem.** For every \(\delta>0\), every sufficiently large integer \(N\) has at least one zero of the entire function \(\mathcal I_N(w)\) in

\[
|w-w_c|<\delta.
\tag{13}
\]

It suffices to prove the statement for \(0<\delta<w_c\). Suppose instead that an infinite rank subsequence is zero-free on this disk. On the disk choose a holomorphic logarithm \(\ell_N\), normalized to be real at \(w_L=w_c-\delta/2\), and set

\[
u_N=\ell_N/n.
\]

The integral is strictly positive at every nonnegative real \(w\), so this branch is real on the entire real diameter. Equation (4) bounds \(\operatorname{Re}u_N\) above uniformly on the disk, and (9) gives \(u_N(w_L)\to0\). The Borel--Carathéodory estimate, or the equivalent harmonic upper-bound argument followed by Cauchy estimates, makes \(u_N\) a locally bounded holomorphic family. A subsequence therefore converges locally uniformly to a holomorphic function \(u\).

Equation (9) forces \(u=0\) on the real interval to the left of \(w_c\). The identity theorem gives \(u\equiv0\) on the whole disk. At \(w_R=w_c+\delta/2\), however, (12) gives

\[
\liminf_N u_N(w_R)\ge\frac{g_1\delta}{8}>0,
\]

a contradiction. Thus no infinite rank subsequence can remain zero-free on the disk, proving (13).

This is stronger than existence of an occasional zero: zeros approach the real threshold through all sufficiently large integer ranks. Their distance is not quantified here. The index remains positive on the real axis, so the approaching zeros themselves are nonreal.

Multiplication by any nonzero analytic normalization, including an exponential of a formal action, leaves this zero obstruction unchanged.

## A zero near the actual scalar onset

The full index supplies a more direct obstruction near its known ordinary-core family. Fix a sufficiently large **even integer** \(s\), large enough for the pinned source-amplitude theorem, and put

\[
d=3s-1,\qquad
\beta_s=\frac{\pi}{\sqrt{(s+1)d}},\qquad
\zeta=\exp\left[-\frac{2\pi i(s-1)}d\right],\qquad
k=\frac{3s-2}{2}.
\tag{15}
\]

The evenness of \(s\) makes \(\zeta\) primitive of the fixed odd order \(d\), and \(2k+1=d\). Fix the transverse fugacities

\[
p_s=e^{-\beta_s+i\pi/d},\qquad
u_s=v_s=\zeta^k p_s.
\tag{16}
\]

Let \(x\) vary, retaining the complete physical balance

\[
q=(x/\zeta)p_s.
\tag{17}
\]

At \(x=\zeta\), this is the conjugate scalar-onset point in the pinned [plateau approach](../../n4-sym-index-dressed-entropy/work/plateau-approach.md). Its four charges are \((s^3/2,(s^3-s)/2,(s^3-s)/2,0)\). Its formal canonical pressure is

\[
P_s=\frac{\pi(s-1)^2}{2}\sqrt{\frac{s+1}{3s-1}}>0.
\tag{18}
\]

This expression follows by substituting the endpoint potentials into the complete cubic action. In the positive additive branch, the ratio of the second electric potential to the equal angular period is

\[
\frac{\Delta_2}{\sigma}
=-\frac{s-1+i\sqrt{(s+1)d}}2,
\qquad \Delta_1=\frac{s-1}{d}.
\]

Taking the real part of \(-\pi i\Delta_1(\Delta_2/\sigma)^2\) gives (18). The conjugate physical branch has the same real part.

Define the complete scalar-normalized index

\[
P_N(x)=D_N(x)\mathcal I_N(x,u_s,v_s,p_s),
\qquad D_N(x)=\prod_{j=2}^N(1-x^j).
\tag{19}
\]

There are constants \(K_s<\infty\) and \(N_s\) such that, for every \(N\ge N_s\) with

\[
N\equiv0\text{ or }1\pmod d,
\]

the meromorphic scalar continuation of the **full original index** has a zero \(z_N\) satisfying

\[
\boxed{\qquad
0<|z_N-\zeta|<K_s/N^2.
\qquad}
\tag{20}
\]

The normalization by the nonzero formal exponential has the same zero. The proof uses the entire assembled index, not an isolated gauge region, rank layer, or residue.

### Exact root value

For any mode divisible by \(d\), the relations (16)–(17) give \(u_s^m=v_s^m=p_s^m\) and \(q^m=x^mp_s^m\). Hence the complete Hall--Littlewood activity obeys

\[
h_m=1-\frac{(1-u_s^m)(1-v_s^m)}{(1-p_s^m)(1-q^m)}
=\frac{p_s^m(1-x^m)}{1-x^mp_s^m}.
\tag{21}
\]

Thus \(h_m/(1-x^m)\) is regular at \(x=\zeta\) for resonant modes; it is regular directly for the other modes. This is the same full-source regularity used in [the fifth-root trace](fifth-root-trace.md), now at an arbitrary fixed onset root with (16).

The exact Hall--Littlewood formula is

\[
P_N=e^{-G}\sum_{\ell(\lambda)\le N}
\frac{(x;x)_N}{(x;x)_{N-\ell(\lambda)}}a_\lambda,
\qquad G=\sum_{m\ge1}\frac{g_m}{m},
\tag{22}
\]

with the complete source, at marker value one. If \(P_\lambda=\sum_\nu d_{\lambda\nu}(x)p_\nu\), the diagonal activity can be written

\[
a_\lambda
=b_\lambda(x)\sum_\nu d_{\lambda\nu}(x)^2z_\nu
\prod_m\left(\frac{h_m}{1-x^m}\right)^{\nu_m}.
\tag{23}
\]

Hall--Littlewood polynomial coefficients and \(b_\lambda\) are polynomial in \(x\). Equation (21) therefore makes each term regular at the root. First work at fixed transverse degree, where (22) is finite. If \(N=ad+r\), \(0\le r<d\), its rank factor vanishes whenever \(\ell(\lambda)>r\); for \(\ell(\lambda)\le r\), it equals the rank-\(r\) factor. Thus

\[
P_N(\zeta)=P_r(\zeta),
\tag{24}
\]

with the algebraic convention \(P_0=e^{-G}\). In particular,

\[
\boxed{
P_N(\zeta)=e^{-G(\zeta)}\ne0\quad(N\equiv0\bmod d),
\qquad
P_N(\zeta)=1\quad(N\equiv1\bmod d).
}
\tag{25}
\]

Rank one has trivial adjoint character, so its full index and its scalar normalization are both one. The root identity extends from transverse coefficients to the fixed values (16) by the normal convergence established next. No unproved positivity of a complex Hall--Littlewood trace is used.

### Exterior bound

The exterior analytic construction of [the nonreal trace note](nonreal-trace.md), equations (5)–(13), uses only strict transverse radii for this part of its proof. Its separate antipodal activity hypothesis is not needed here. For clarity, choose

\[
e^{-\beta_s}<T<1,\qquad
c=\tfrac14\log(1/T),\qquad
T_1=\sqrt T.
\]

All four transverse radii \(|u_s|,|v_s|,|p_s|,|u_sv_s/p_s|\) are at most \(T\). On \(|x|=e^{-1/N^2}\), scale all three independent transverse variables by a common number of modulus \(T^{-1/2}\). Then \(|q|\le T_1\), and the complete regular source has the uniform bound

\[
\sum_{m\ge1}\frac{|g_m|}{m}
\le A_T:=12\sum_{m\ge1}\frac{T_1^m}{m(1-T_1^m)^2}<\infty.
\tag{26}
\]

Keeping the scalar reference exact bounds the full scalar-normalized trace by \((4N^2)^N e^{A_TN^2}\). Each complete transverse homogeneous component of degree \(H\) is a scalar polynomial of degree at most \((N+2)H\), by the inherited finite-head identity used in that note. Cauchy's estimate in the common transverse scale, followed by the polynomial radius bound, therefore sums as a geometric series on \(|x|\le e^{c/N}\). Its ratio tends to \(e^{-c}<1\). Consequently the full series defines an analytic continuation and

\[
\boxed{
\sup_{|x|\le e^{c/N}}|P_N(x)|
\le \exp\{A_TN^2+O_T(N\log(N+1))\}.
}
\tag{27}
\]

This also justifies (24) at every fixed \(|p_s|<1\). The continuation crosses only scalar poles already removed by \(D_N\); no unnormalized integration contour is moved through them.

### Interior amplitude and Harnack comparison

Fix \(\tau>0\), and put \(x_N=\zeta e^{-\tau/N^2}\). The pinned [source-amplitude theorem](../../n4-sym-index-dressed-entropy/work/source-amplitude.md), including its full sparse and diffuse estimates, applies for the fixed sufficiently large even \(s\). It gives

\[
\log|\mathcal I_N(x_N,u_s,v_s,p_s)|
=N^2P_s+o(N^2).
\tag{28}
\]

The \(O(N^{-2})\) change in \(q\) is retained by (17). It changes the formal action by \(O(N^{-2})\), and remains within the four-variable physical neighborhood of that theorem. The source error is chosen smaller than one by the sufficiently small fixed temperature; the rank-dependent scalar distance satisfies the stated rank threshold.

Furthermore,

\[
1-|x_N|^j\ge\frac{\tau j}{N^2+\tau j},
\qquad |1-x_N^j|\le2,
\]

so \(\log|D_N(x_N)|=O_\tau(N\log N)\). Equations (19) and (28) imply

\[
\frac1{N^2}\log|P_N(x_N)|\longrightarrow P_s>0.
\tag{29}
\]

Choose a fixed \(C>A_T\) so that (27) is bounded by \(e^{CN^2}\) for all sufficiently large ranks. Suppose \(P_N\) has no zero in \(|x-\zeta|<K/N^2\). This disk lies inside the analytic disk of (27) for large \(N\). The function

\[
v_N(x)=C-\frac1{N^2}\log|P_N(x)|
\]

is positive and harmonic there. Since \(|x_N-\zeta|\le\tau/N^2\), the disk Harnack inequality gives

\[
\frac1{N^2}\log|P_N(x_N)|
\le\frac{2C\tau}{K+\tau}
+\frac{K-\tau}{K+\tau}
\frac1{N^2}\log|P_N(\zeta)|,
\qquad K>\tau.
\tag{30}
\]

For either rank class in (25), the last term is \(O(N^{-2})\). Fix \(K>\tau\) large enough that \(2C\tau/(K+\tau)<P_s/2\). Equation (30) contradicts (29) at every sufficiently large rank in those classes. Hence \(P_N\) has a zero in the stated \(K/N^2\) disk.

### The zero is not introduced by scalar clearing

Every zero of \(D_N\) is a root of unity of order at most \(N\). A root \(e^{2\pi i b/j}\ne\zeta=e^{2\pi i a/d}\), with \(j\le N\), has circular angular distance at least \(2\pi/(dN)\) from \(\zeta\). Its chord distance is at least \(4/(dN)\). Therefore, for fixed \(K\) and sufficiently large \(N\), the disk of radius \(K/N^2\) contains no zero of \(D_N\) other than \(\zeta\) itself.

Equation (25) excludes a zero of \(P_N\) at \(\zeta\). Every zero forced by (30) is consequently a zero of \(P_N/D_N\), the actual meromorphic scalar continuation of the complete index. This proves (20), including the divisor qualification.

The result does not put these zeros inside \(|x|<1\). In fact, the inherited amplitude estimate supplies an \(a_s>0\) such that, for sufficiently large ranks, it is nonzero throughout the nearby physical part with \(1-|x|\ge e^{-a_sN}\). This follows directly by choosing \(a_s\) small in its explicit rank condition \(C\log[CN/(1-|x|)]\le cND^2/\beta_s^2\). Thus any forced zero on the inner side must lie in the exponentially thinner collar \(0<1-|x|<e^{-a_sN}\). Exterior zeros remain possible.

For \(s=2\), all algebraic root and exterior-disk facts above still apply, with \(d=5\) and \(P_2=\pi\sqrt{15}/10\). The missing input is (28): the pinned small-temperature theorem does not reach that value. If a future full-index amplitude extension establishes (28) there, the same proof automatically forces genuine meromorphic zeros at distance \(O(N^{-2})\) for ranks \(N\equiv0,1\pmod5\). A rank-independent zero-free neighborhood extending across that scalar root would therefore be the wrong continuation target even for an affirmative finite-density amplitude theorem.

## Consequence for amplitude continuation

The pinned [source-amplitude theorem](../../n4-sym-index-dressed-entropy/work/source-amplitude.md), read at `fa83ee2`, obtains a nonzero normalized full-index amplitude by a quantitative small-source disk and a separate bound for every complementary gauge region. Its auxiliary marker multiplies a compact modular remainder, whereas (3) marks the full regular scalar source. The two entire functions are distinct; zeros proved for (3) are not silently attributed to the compact modular amplitude.

The present theorem shows that entire dependence on a source marker, preservation of the full physical balance, and an exact nonzero source-free anchor do not provide unrestricted zero-free continuation for the actual marked index. This conclusion comes from the exact matrix integral, rather than from an arbitrary analytic counterexample.

The obstruction can approach the physical source value when the fugacity family varies:

\[
w_c-1=\frac{1-t}{(1-x)t}\longrightarrow0
\quad(t\uparrow1,\ x\text{ fixed}).
\tag{14}
\]

Hence no fixed zero-free complex neighborhood of \(w=1\) works uniformly over this entire legal family and all sufficiently large ranks. At each fixed pair \((x,t)\), however, \(w_c>1\), and the theorem does not place a zero near \(w=1\).

For the desired scalar-onset endpoint \(s=2\), the pinned formal family has \(\beta=\pi/\sqrt{15}\), \(B=3\), and a nonreal fifth-root scalar phase. The auxiliary-strength theorem (9)–(14) does not apply to that complex physical path; the actual scalar theorem (20) reaches it only conditionally on the missing amplitude estimate (28). No new physical zero-free amplitude, full-contour gap, or four-charge coefficient lower bound has been established there. Extending the known ordinary-core result still requires a quantitative estimate of the actual full normalized amplitude and its complete complement, or a different completed norm argument.

## Source

The starting source identity is the exact single-letter expression in [the input](../input/81-n4-sym-index-dressed-entropy.md). The source marker convention agrees with [the complete trace note](extensive-trace.md). The pinned [scalar-onset note](../../n4-sym-index-dressed-entropy/work/scalar-onset.md), [source-amplitude theorem](../../n4-sym-index-dressed-entropy/work/source-amplitude.md), and [plateau approach](../../n4-sym-index-dressed-entropy/work/plateau-approach.md) specify the inherited high-density input and the \(s=2\) endpoint. The Hall--Littlewood identity and scalar polynomial degree bound are imported through [the fifth-root trace](fifth-root-trace.md) and [exterior trace construction](nonreal-trace.md), with their recorded evidence status. Their exact physical hypotheses are checked above. The pressure transition, the resulting auxiliary zeros, and the Harnack implication from root descent to genuine onset zeros are deductions here. No numerical computation or separate independent review was performed.
