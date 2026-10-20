# One continued branch across the marking cut

Date: 2026-10-20. The single [self-dual continuation](complex-gap-directed-continuation.md) can be followed beyond its previous numerical stopping point after an exact change of marking. The continued branch then leaves \(|q|<1\) before reaching the desired central trace. These numerical statements are not certified path or root enclosures. The exact marking identities explain why the original principal-chart equation could not simply be reused after the negative-real cut.

## Exact chart

Write

$$
R=D_{\rm r},\qquad C=D_{\rm c},\qquad S=D_{\rm s},
\qquad y=2+4\pi^2hC^2.
$$

The principal marking uses literal upper stems, \(DCBA=I\), and \(P=CB\). Let the superscript \(\uparrow\) denote continuation through \(\arg q=\pi\), with the logarithmic argument continuing above \(\pi\), and let the unmarked symbols denote the principal lower-side chart. The inner columns in the continued chart are \(P^{-1}f_j\). Thus

$$
\boxed{
C^\uparrow=C,\qquad
\begin{pmatrix}R^\uparrow\\S^\uparrow\end{pmatrix}
=
\begin{pmatrix}
1&2\pi i C\\
-2\pi i hC&y-1
\end{pmatrix}
\begin{pmatrix}R\\S\end{pmatrix}.
}
\tag{1}
$$

The matrix has determinant one. This is a transition on general \(y\), not only at the physical trace \(y=1\). The full path derivation and reciprocal chart are recorded in the [companion marking note](complex-gap-cut-transition.md).

The selected self-dual branch has \(R^\uparrow=C^\uparrow\) and \(S^\uparrow=0\). Inverting (1) therefore gives

$$
\boxed{R=(y-1)C,\qquad S=\frac{2-y}{2\pi i}.}
\tag{2}
$$

Consequently its lower-side numerical equations are

$$
R(q,h)-(y_t-1)C(q,h)=0,\qquad
2+4\pi^2hC(q,h)^2=y_t,
\tag{3}
$$

where the unchanged trace path is

$$
y_t=(1-t)y_*+t,\qquad
y_*\simeq2-82.035221468233\,i.
$$

Equation (3) uses only the existing canonical \(R,C\) evaluator. No numerical evaluation of a near-colliding detour is required once the point is a definite distance below the cut.

At \(y_t=1\), (2) would force \(R=0\). Thus any endpoint of this branch with this single counterclockwise marking offset, and with principal \(q\) still in \(\mathcal Q\), would be the already excluded first target. This is a conditional statement about the continued marking. It does not exclude all initial higher-class branches or prevent further winding changes.

## Stored continuation

The first lower-side guess is the secant extrapolation from the two last accepted upper-side points at \(t=0.9525\) and \(t=0.955\). Newton iteration for (3), with ODE relative tolerance \(10^{-11}\), succeeds at \(t=0.9575\). The previous failure therefore did not establish a branch termination.

The continued data include:

| \(t\) | \(q\) | \(h\) | Scaled residual |
| --- | --- | --- | --- |
| \(0.9575\) | \(-0.6399913014-0.0304600973\,i\) | \(-7.9921119439-0.1084369709\,i\) | \(1.2\times10^{-11}\) |
| \(0.9625\) | \(-0.7168643708-0.1240896317\,i\) | \(-8.1653547066-7.6971851221\,i\) | \(2.1\times10^{-13}\) |
| \(0.965\) | \(-0.7664549087-0.1798883734\,i\) | \(-3.5887503782-12.1230754471\,i\) | \(1.3\times10^{-13}\) |
| \(0.9700\) | \(-0.9229797322-0.3194916043\,i\) | \(10.1940545027-4.7208105763\,i\) | \(1.6\times10^{-11}\) |
| \(0.970625\) | \(-0.9528864290-0.3411332871\,i\) | \(10.1768096204-2.3632680835\,i\) | \(2.5\times10^{-14}\) |

The last row has \(|q|>1\); the preceding row has \(|q|<1\). The displayed trace at the last row is still approximately

$$
y_t=1.029375-2.4097846306\,i,
$$

so the physical target has not been reached. The calculation stops there. The data bracket a crossing numerically if these sampled roots belong to one continuous branch; they do not certify that hypothesis or the exact boundary-crossing parameter.

The scaled residual is the maximum absolute real or imaginary component of

$$
\frac{R-(y_t-1)C}{1+|y_t-1|},
\qquad
\frac{y-y_t}{1+|y_t|}.
$$

A larger coarse step at \(t=0.965\) failed the prescribed residual threshold. That failed row remains in the data, and the subsequent smaller-step sequence is stored separately.

## Reciprocal boundary

There is an exact family equivalence under \(q\mapsto q'=1/q\), \(h\mapsto h\):

$$
u=qv,\qquad
\phi^\vee(v)=
\begin{pmatrix}0&1\\h&0\end{pmatrix}\phi(qv).
$$

For a lower-half-plane \(q\) and its upper-half-plane reciprocal, the paths give, in terms of the principal determinants at \(q'\),

$$
\boxed{
\begin{aligned}
R(q,h)&=R(q',h),\\
C(q,h)&=(x'-1)C(q',h)+2\pi iR(q',h)S(q',h),\\
S(q,h)&=S(q',h)+2\pi i hC(q',h)R(q',h),
\end{aligned}}
\tag{4}
$$

where \(x'=2-4\pi^2hR(q',h)^2\). In particular, if \(R=0\), then \(x'=2\) and \(C(q,h)=C(q',h)\). A putative trace-one endpoint of the once-crossed branch beyond the unit circle, in this reciprocal chart, would therefore map to the same excluded first target inside \(\mathcal Q\).

This implication uses the specified paths. An unmarked permutation of the four poles would not justify (4). It also does not extend the first-class theorem to all genuinely complex higher-class points.

## Reproduction and remaining issue

Run

```sh
uv run --with numpy --with scipy python research/n4-sym-index-dressed-entropy/work/complex_gap_cut_continuation.py --output /tmp/complex_gap_cut_continuation.json
```

The [script](complex_gap_cut_continuation.py) reads the stored self-dual anchor and upper-side steps; [the new data](complex_gap_cut_continuation.json) preserve the coarse and refined lower-side sequences. Re-running the script reproduces the displayed path to the reported precision. These residuals remain floating-point diagnostics, not validated ODE error estimates.

The remaining higher-class problem requires information about genuinely complex \(q\) away from the excluded real interval and the [new curve \(\operatorname{Re}m=1/2\)](complex-gap-vertical-modulus.md). The current path provides an exact transition between markings and a concrete numerical continuation, but no global description of the transmission branch's central-trace image.
