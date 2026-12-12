# Controlling the branch difference suffices

**Theorem.** Write \(\mathbb D_*=\{0<|z|<1\}\) and \(S_\pm=\{0<\pm\Re z<1\}\). Consider a family \(f_N(Z,W)\) on the product of the logarithmic covers of \(\mathbb D_*\), with ordinary spatial exchange and reality symmetries. Assume the following.

* On the two opposite half-plane products \(M_{+-}=\{\Im Z>0,\Im W<0\}\) and \(M_{-+}\) with reversed signs there are locally bounded holomorphic families on the Euclidean lifts. On compact real bases their growth toward the joint real edge in closed opposite subcones is at most a common inverse power of the imaginary distance.
* On \(P_+=S_+\times S_+\) and \(P_-=S_-\times S_-\) there are locally bounded holomorphic families on the respective physical determinations. The functions agree on each intersection with the opposite half-plane products. The positive strip uses the lift from positive \(Z,W\). The negative strip can equivalently be obtained by simultaneous sign reversal.
* Differences between any two determinations on a fixed local chart of \(\mathbb D_*^2\) are locally bounded in \(N\). It suffices to bound the difference for a single turn of either coordinate, locally on its logarithmic cover.

The matching here uses the principal argument in each upper or lower half-plane. In particular the intersection of \(P_-\) with \(M_{+-}\) uses the positive argument for \(Z\) and negative argument for \(W\). The passage to both positive arguments in the upper left quadrant involves an actual branch change.

Then the family is locally bounded on the **entire lifted bidisc**. In particular a single-valued holomorphic term of uncontrolled rank size cannot spoil local boundedness while the above hypotheses hold. The local identifications and growth needed for the current are given in [the application](residue.md).

This is an analytic result, not an assumption that the thermal coefficients have a sign. A proof for the mixed quadrants is necessary. Normality in two opposite wedges by itself would not justify evaluating arbitrary logarithmic lifts.

## Preliminary extension

As in [the integration argument](cross.md#a-two-variable-continuation), use the classical cross theorem for open arms and the continuity of extension in the topology of uniform convergence on compacta. We use \(h\) for the upper regularized relative extremal function. When one of the following harmonic upper bounds is obtained on a component of the complement of an arm, the maximum principle applies to subharmonic functions \(\le1\) that are \(\le0\) on the arm. Smooth interior edges have extremal value zero by local regularity, or by displacing the edge into the arm and taking a limit. Isolated ends of a piecewise smooth boundary can be ignored for bounded functions by harmonic measure.

For real \(Z,W\) with \(0<|Z|,|W|<1\), the family is locally bounded. To see this directly, fix a local lift at such a point \((x,y)\). Restrict to the complex lines
\[
 (Z,W)=(x+\zeta,y+t\zeta),\qquad -2\le t\le-1 .
\]
Choose one circle \(|\zeta|=r\) small enough for these lines to stay in the chart. Off the real diameter the assumed growth and bounded differences give \(C|\Im\zeta|^{-k}\), increasing the integer \(k\) if needed. Multiplying by \((1-\zeta^2/r^2)^k\) and using the maximum principle gives a bound on \(|\zeta|\le r/2\) independent of \(N,t\). Each Taylor coefficient at order \(n\) is a polynomial \(P_n(t)\) of degree at most \(n\), bounded on \([-2,-1]\) by \(C'(2/r)^n\). Interpolation at \(n+1\) equally spaced points bounds its maximum on \(|t|\le1\) by an additional factor at most \((6e)^n\), since the sum of the Lagrange bounds is at most \(3^n n^n 2^n/n!\). The coefficients of \(P_n\) are the bivariate Taylor coefficients of total degree \(n\). A smaller fixed bidisc therefore has a uniform bound. This proof never presumes uniform boundary distributions for the desired continuation.

If \(Z\) is real nonzero in the unit interval in modulus and \(W\) is in the upper half-disc, use the cross with \(W\) in the upper half-plane, \(Z\) in the strip \(S_\pm\) of its real sign, and arms \(W\in S_\pm\) or \(\Im Z<0\). The arm values are the physical and transfer functions. The extremal function in \(Z\) vanishes at its real edge, and the other one is strictly below one at interior points. Thus one reaches a neighborhood of the point. The extension agrees with the lower-\(Z\) lift locally by moving \(Z\) slightly down, and the branch hypothesis gives every other lift. Symmetry and conjugation cover the remaining cases with one real coordinate.

## The mixed sector

It remains to propagate through \(\Im Z,\Im W>0,\ \Re Z<0<\Re W\). Write
\[
 Z=i r e^{i\theta},\quad W=i s e^{-i\psi},\qquad
 0<\theta,\psi<\pi/2,\quad 0<r,s<1 .
\]
Define the real functions
\[
 U=\arg(1-Z^2),\quad V=-\arg(1-W^2),\quad
 D=2\theta-U,\quad E=2\psi-V,\qquad
 u=U/D,\quad v=V/E .
 \tag{1}
\]
Indeed \(1-Z^2=1+r^2e^{2i\theta}\), so \(0<U<\theta\), and likewise \(0<V<\psi\). In particular \(0<u,v<1\). For fixed angle the quantities \(U,V\) increase with their respective radii.

Call a pair \(0\le p,q\le1\) admissible if local boundedness is known wherever \(u<p,\ v<q\) in this sector. The following implication is the main step. If \(p,q\) are admissible, \(p<1,\ q>0\), then there is local boundedness at every point with
\[
 v<q,\qquad (U-pD)_+ < E-V/q.
 \tag{2}
\]
The transposed implication holds as well. Apply the same construction to the family \(\overline{f_N(-\overline W,-\overline Z)}\), choosing the physical and transfer determinations on the transformed domains. This exchanges \(u,v\) and \(D,E\) and sends an admissible pair to its transpose. One can work on any compatible local lift, since the differences are bounded.

### Proof for \(p>0\)

Take the \(Z\) domain to be the entire upper half-plane, with arm
\[
 A_p=\{0<\Re Z<1,\ \Im Z>0\}
 \ \cup\ \{Z\text{ in the upper left unit quadrant},\ u<p\}.
\]
Take the \(W\) domain \(G_q\) to consist of the lower right unit quadrant, the interval \(0<W<1\), and the upper right unit quadrant restricted to \(v<q\). It is open and connected because \(v\to0\) on the open positive real interval. Its arm \(B\) is the lower right unit quadrant. The cross has locally bounded functions from \(M_{+-},P_+\), admissibility and the preliminary extension at real \(W\). They agree using the upper argument of \(Z\) and the right-half-plane argument of \(W\). On the part with \(Z\) in the left unit quadrant one uses the existing lifted holomorphic function for all \(W\) in \(G_q\).

In the upper left quadrant one has
\[
 h_{A_p,\mathbb H^+}(Z)\le (U-pD)_+/\pi.
 \tag{3}
\]
For the calculation allow \(r>1\) and continue \(U=\arg(1-Z^2)\) into \((0,2\theta)\). The harmonic function \((1+p)U-2p\theta\) is zero on the inner curved edge \(u=p\), tends to zero on the positive imaginary axis and tends to \(\pi\) on the negative real ray below \(-1\). For \(r\ge1\) it is positive since \(U\ge\theta\). For \(r<1\) its negative set is the indicated arm. The imaginary axis has zero extremal value from the right strip. These facts give (3) by the maximum principle.

On the upper part of \(G_q\),
\[
 h_{B,G_q}(W)\le 1-(E-V/q)/\pi .
 \tag{4}
\]
The harmonic function \(2\psi-(1+1/q)V\) tends to \(\pi\) on the positive real interval, and to zero on the remaining upper boundary, including the imaginary edge wherever that is reached. This gives (4). Adding (3) and (4) proves inclusion in the cross extension under (2). To identify the result inside the bidisc, decrease \(r\) at the same angle. The left hand side of (2) decreases to zero and one reaches \(u<p\). The identity theorem along this path proves agreement with the specified lift. Uniformity on a neighborhood follows from continuity of the extension map.

### Starting with \(p=0\)

Here the negative part of \(A_p\) is replaced by a collar of the real interval \((-1,0)\) from above, inside the unit disc. For any relatively compact open exhaustion \(G_{q,j}\nearrow G_q\), the preliminary extension and compactness of \(\overline{G_{q,j}}\) give such a collar with possibly varying thickness at each point of \((-1,0)\). Its width need not be uniform in \(j\). Use the whole positive strip as before. The extremal bound (3) with \(p=0\) follows on the full quadrant because the boundary on \((-1,0)\) now has value zero. The extremal functions for \(B\cap G_{q,j}\) in \(G_{q,j}\) decrease to \(h_{B,G_q}\), since the decreasing limit is subharmonic, bounded by one and zero on the open arm, and restriction gives the opposite inequality. Take a connected exhaustion containing a fixed open piece of the lower arm.

For identification one can first shrink \(s\), then increase \(\psi\) to \(\pi/2\) at sufficiently small \(s\), and enter the lower arm across the positive real interval. The right hand side of (2) increases as \(s\) decreases and is as close to \(2\psi\) as desired on the remaining angular arc. This path satisfies the strict upper-bound test, including at the positive real interval, and fits in the extension for one sufficiently large \(j\) by compactness and the decreasing extremal bounds. The lower arm identifies the original germ. Taking \(p=0,q=1\) therefore proves local boundedness when \(U+V<E\). The transposed implication gives it when \(U+V<D\). In particular all pairs with \(u+v<1\) are covered, since \(U+V\le(u+v)\max(D,E)\).

## Iteration without loss of radius

Let \(T(x)=-\log(1-x)\) on \([0,1)\). We prove coverage of \(T(u)+T(v)<L\) for every finite \(L>0\). It holds for small \(L\) by the preceding paragraph. Suppose the supremal such \(L\) is finite. All pairs \(p,q>0\) with \(T(p)+T(q)=L\) are admissible, by strictness of the definition.

Fix a point \((u_0,v_0)\) of this level curve in the open square. Write the curve as \(v=g(u)\) and let \(k=-g'(u_0)>0\). Choose two nearby pairs on it, \(p_-<u_0<p_+\), \(q_-=g(p_-)>v_0>q_+=g(p_+)\). At the point in question, (2) with the first pair gives coverage when
\[
 \frac{D}{E}<\frac{1-v_0/q_-}{u_0-p_-}.
\]
The transposed implication with the second pair gives coverage when
\[
 \frac{D}{E}>\frac{v_0-q_+}{1-u_0/p_+}.
\]
As the pairs tend to the point, these thresholds tend to \(k/v_0\) and \(k u_0\), respectively. They overlap strictly since \(u_0v_0<1\). Fix the pairs sufficiently close. The same overlap holds on a neighborhood of \((u_0,v_0)\), for **every** positive ratio \(D/E\). At the endpoints on the axes there is already the open condition \(u+v<1\). The level curve with endpoints is compact, so these neighborhoods yield a larger covered sublevel, a contradiction. This proves the claim.

## Completion

The same-sign real halves of the upper quadrants use \(P_+\) or \(P_-\) and bounded branch changes. When one real part vanishes and the other does not, the cross of the preliminary argument with the strip arm in the variable having vanishing real part has extremal value zero on that vertical edge. This covers such points too. At a simultaneous vanishing of both real parts, use the circle \((Z+\zeta,W+i\zeta)\), \(|\zeta|=\delta\), in the local chart about that point. Its compact boundary avoids simultaneous vanishing, also for small perturbations of the center. The maximum principle fills the center. Complex conjugation gives the lower quadrants, and the opposite imaginary signs were given by transfer. The symmetry used here follows for the diagonal spatial components from invariance under \(r\mapsto-r\), reality on the Euclidean slice and exchange. The argument takes place away from \(ZW=0\), exactly as required on the logarithmic cover.
