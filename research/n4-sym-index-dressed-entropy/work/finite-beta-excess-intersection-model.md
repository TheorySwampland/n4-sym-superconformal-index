# A residual intersection model for a continuous Bethe fiber

Date: 2026-10-20. This note gives an exact local model that separates three issues in continuous-fiber localization: extracting a common divisor, resolving a residual intersection, and completing a proper trace. It is a diagnostic model, not an identified stratum of the physical Bethe map. It neither contradicts the physical [finite-target regularity theorem](finite-beta-finite-target-regularity.md) nor supplies a counterexample to the entropy proposition.

The useful conclusion is that a largest common divisor need not separate the residual zero sets on the continuous fiber. A holomorphic source at the residual intersection also does not, by itself, make the complete nearby two-sheet trace regular. Properness and the physical contour completion remain substantive hypotheses.

## Residual intersection

In a neighborhood of the origin of \(\mathbb C^2\), set

$$
F_1(x,y)=xy,\qquad F_2(x,y)=x(x+y).
\tag{1}
$$

The greatest common divisor of the two germs is \(h=x\). Their residual factors are

$$
g_1=y,\qquad g_2=x+y.
\tag{2}
$$

The germs \(g_1,g_2\) are relatively prime, but

$$
\{h=g_1=0\}=\{h=g_2=0\}=\{(0,0)\}.
\tag{3}
$$

Thus there is no further common divisor to absorb into \(h\). The common intersection in (3) has codimension two in the ambient surface, whereas an additional common divisor would have codimension one. These are distinct conditions.

This distinction matters when using the reduction in [Cabo-Bizet–Li, Section 2.4, Eqs. (60)–(61)](https://arxiv.org/html/2411.12018v2#S2.SS4). That passage proposes removing a simultaneous residual intersection by extracting another common divisor. Equations (1)–(3) show that the implication requires an additional geometric assumption; it is not valid for arbitrary analytic Bethe denominators. This observation does not decide whether a particular physical rank-three fiber has such an intersection.

For example, the multipliers \(A_i=1-F_i\) are holomorphic and nonzero in a sufficiently small neighborhood of the origin. Consequently, the phenomenon is compatible with finite nonzero multiplier values as a local analytic condition. Any exclusion for the physical system must use more than that condition alone.

## Exact nearby trace

Let the target coordinates be \((s,t)\), so that \(F_1=s\), \(F_2=t\). Away from \(t=s\), the two solutions are

$$
x_\pm=\pm\sqrt{t-s},\qquad
y_\pm=\frac{s}{x_\pm}.
\tag{4}
$$

The Jacobian is

$$
\det\frac{\partial(F_1,F_2)}{\partial(x,y)}
=
\det
\begin{pmatrix}
y&x\\
2x+y&x
\end{pmatrix}
=-2x^2.
\tag{5}
$$

For a polynomial source \(H(x,y)\,dx\wedge dy\), the sum over both sheets is therefore

$$
\boxed{
T_H(s,t)=
-\frac{H(x_+,y_+)+H(-x_+,-y_+)}{2(t-s)}.
}
\tag{6}
$$

This is the trace of the top form on regular values, or equivalently the sum of the ordinary residues with denominator pair \((F_1-s,F_2-t)\), with that ordered orientation. It retains both sheets; the singularities below are not caused by selecting only one square root.

Several exact choices are instructive:

$$
\begin{array}{c|c}
H&T_H\\ \hline
1&-\dfrac1{t-s}\\[2mm]
x^2&-1\\[1mm]
xy&-\dfrac{s}{t-s}\\[2mm]
y^2&-\dfrac{s^2}{(t-s)^2}
\end{array}
\tag{7}
$$

All four source forms are holomorphic at the origin. For a quadratic source \(H=ax^2+bxy+cy^2\), its trace is holomorphic across the target diagonal only when \(b=c=0\). Source holomorphy and even a second-order source zero do not imply the required transverse divisibility.

Along a fixed generic target ray

$$
(s,t)=\varepsilon(a,b),\qquad b\ne a,
\tag{8}
$$

both solutions in (4) approach the origin at order \(\sqrt\varepsilon\). Nevertheless, \(T_1=-[\varepsilon(b-a)]^{-1}\), while \(T_{xy}=-a/(b-a)\). The first trace diverges; the second has a direction-dependent limit. Thus neither completion over the two local sheets nor convergence of those sheets to the continuous fiber establishes a direction-independent central value.

## Where properness fails

There is no conflict with the proper-trace statement in [the physical base-resolution note](finite-beta-physical-base-resolution.md#what-a-complete-proper-trace-implies). The map (1) is not proper over any target neighborhood of the origin. Indeed, fix any small \(s_0\ne0\) and approach \((s,t)=(s_0,s_0)\). Equation (4) gives

$$
x_\pm\longrightarrow0,\qquad |y_\pm|\longrightarrow\infty.
\tag{9}
$$

The sheets leave every bounded source neighborhood. Restricting to a small source neighborhood does not repair the issue: its boundary is crossed by the fibers, so the restricted map is not a complete proper group over a full target neighborhood.

The critical-value diagonal has another visible feature. The fiber over \((s_0,s_0)\), \(s_0\ne0\), is empty, whereas the fiber over the origin contains the whole line \(x=0\). A compactification can add the missing points over the diagonal, but then the source and its boundary contribution must be examined there. Holomorphy in the original finite chart does not supply this extension.

## Resolved local form

Blowing up the origin makes the residual intersection explicit. In the chart \(y=xv\),

$$
F_1=x^2v,\qquad F_2=x^2(1+v),
\qquad
dx\wedge dy=x\,dx\wedge dv.
\tag{10}
$$

The central rational form for \(H=1\) becomes

$$
\frac{dx\wedge dy}{F_1F_2}
=
\frac{dx\wedge dv}{x^3v(1+v)}.
\tag{11}
$$

The residual divisors now meet the exceptional line at distinct points \(v=0,-1\), with a third chart needed at \(v=\infty\). The price is an explicit higher normal pole. A resolution separates the residual directions, but it does not turn their contribution into a regular scalar trace automatically.

For \(H=x^2\), the corresponding form is

$$
\frac{dx\wedge dv}{xv(1+v)}.
\tag{12}
$$

This is consistent with the constant trace in (7). The favorable result comes from the source factor as well as the grouping, not merely from extracting the gcd.

## Consequence for the physical program

The physical all-rank regularity result removes poles of local representatives of the resolved source wherever all multipliers are finite and nonzero. It does not assert that those representatives already form one proper scalar trace of the physical gauge contour.

Accordingly, a continuous-fiber construction should retain residual intersections and their exceptional directions until one has established all of the following:

* A complete proper group over a full target neighborhood, including any escape contribution.
* A scalar source or a justified descent construction on that group.
* The incidence weights inherited from the original gauge contour.

The model above is a concrete reason to keep those requirements separate. It provides no estimate of the physical incidence weights or of their large-rank growth, and it leaves the universal coefficient-window equality unresolved.
