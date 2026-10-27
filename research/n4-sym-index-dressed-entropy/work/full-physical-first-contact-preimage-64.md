# Actual contact preimage and the boundary of the cubic chart

Date: 2026-10-27. Batch 64, baseline `74733d0`. The exploration entry was read in full. One bounded new diagnostic locates the physical \(p\)-contact preimages on the saved positive continuation curve at \(\tau=124\) and the rejected proposal at \(\tau=122\). It performs no endpoint Newton solve, source scan, force solve, or rerun of an old certificate.

The four-vertex straddling pairing used in Batch 63 is present on the rejected \(122\) curve. The recorded curve supports that combinatorial pairing, but does not justify its regular positive-cubic realization. It has nonzero contact density and a crossing angle of only \(2.43^\circ\), so it is far from the perpendicular, vanishing-density cubic junction imposed in the attempted repair. The detected central minimum identifies a self-dual tangency as the local birth mechanism under a smooth central continuation. A regular four-distinct-vertex chart reaches a singular boundary there; it is not an ordinary local coordinate through the birth.

## Data and the one new diagnostic

The [runner](full-physical-first-contact-preimage-64.py) reads [the Batch 63 feedback record](full-physical-common-current-feedback-63.json). The accepted \(124\) density coefficients are used directly. The rejected \(122\), iteration-zero row saved its endpoint and reference contour but omitted its density coefficients. The runner reconstructs those coefficients once by the fixed-endpoint linear density equation, using the saved \(124\) reference curve. Neither the endpoint nor the source is varied. The recovered coefficients are saved in [the new result](full-physical-first-contact-preimage-64.json), so this reconstruction need not be repeated.

The reconstruction has endpoint residual \(1.74\times10^{-11}\), compared with \(1.36\times10^{-11}\) in the original row; its central contact diagnostic agrees with the old sampled minimum to about \(1.1\times10^{-11}\). This recovers a numerical rejected proposal, not a new saddle. The later \(122\) feedback iterate already failed its endpoint condition and is not used as a stationary continuation point.

The positive mass curve is evaluated through its actual inverse cumulative map. A spline supplies only an initial guess for converting angle to mass parameter. The angle inversion and contact roots are then refined using that original map and its analytic derivatives. The sole diagnostic took about \(2.44\) seconds on one CPU. Completeness of its critical-point and root list is a finite sampled diagnostic, not an interval theorem.

## Actual contact list

Write

\[
U(\theta)=H(\theta)+i\theta,\qquad H(-\theta)=-H(\theta),
\qquad a=\log p=-\frac1{17}-\frac i{10},
\]

and

\[
D(\theta)=H(\theta-0.1)-H(\theta)+\frac1{17}.
\tag{1}
\]

A root means \(U(\theta-0.1)-U(\theta)=a\), an actual pair of support points related by \(p\). The new root calculation gives:

| Quantity | Accepted \(\tau=124\) | Rejected \(\tau=122\) proposal |
| --- | ---: | ---: |
| Detected critical angle of \(D\) | \(0.05\) | \(0.05\) |
| \(D(0.05)\) | \(0.00090966277\) | \(-0.000202712865\) |
| \(D''(0.05)\) | \(6.53680017\) | \(6.70707869\) |
| \(D\) at either overlap endpoint | \(0.0144562612\) | \(0.0141575044\) |
| Number of detected contact pairs | 0 | 2 |

At both parameters, every sampled derivative to the left of the center is negative and every sampled derivative to its right is positive. The only detected interior critical point is the center. The \(122\) contact pairs are

| Pair | Lower angle | Upper angle | Lower cumulative mass | Upper cumulative mass |
| --- | ---: | ---: | ---: | ---: |
| First | \(-0.05776691885\) | \(0.04223308115\) | \(0.1650862994\) | \(0.7601498524\) |
| Second | \(-0.04223308115\) | \(0.05776691885\) | \(0.2398501476\) | \(0.8349137006\) |

The upper logarithmic positions are approximately

\[
C_-=0.02565864927+0.04223308115\,i,
\qquad
C_+=0.03316488014+0.05776691885\,i,
\qquad C_-+C_+=-a.
\tag{2}
\]

The lower positions are \(-C_+\) and \(-C_-\). Thus the four vertices in increasing mass are paired as \((1,3)\) and \((2,4)\), exactly the straddling topology. The five masses that these preimages cut out are

\[
(q_0,q_1,q_2,q_3,q_4)
\approx
(0.16508630,\ 0.07476385,\ 0.52029970,\ 0.07476385,\ 0.16508630).
\tag{3}
\]

Each contact preimage is separated from the nearest support endpoint by more than \(0.05707\) in angle. These contacts are interior, not endpoint contacts. Each pair has translated tangent angle

\[
\vartheta\approx0.04237421\ \mathrm{radian}
=2.42786326^\circ.
\tag{4}
\]

The positive line densities at its two preimages are approximately \(4.05234\) and \(4.60545\), both nonzero. Consequently this rejected smooth curve does not satisfy the local regular positive cubic contact law. Merely partitioning it into five panels does not supply the missing physical junction.

## What the central birth changes

Inversion gives the exact identity

\[
D(\theta)=D(0.1-\theta).
\tag{5}
\]

If a smooth continued graph first loses separation at the detected central minimum, the birth has \(D(0.05)=0\). Its two preimages are then

\[
U(0.05)=-a/2,
\qquad U(-0.05)=a/2.
\tag{6}
\]

They are exchanged by inversion and have identical tangent lines, because \(H'\) is even. There are only two distinct contact preimages at birth. The four-preimage chart appears only after the central double root splits. Its two bridge masses collapse to zero at the birth; the perpendicular positive cubic condition cannot be obtained by a small change of these parallel tangents.

The [analytic contact-birth calculation](full-physical-contact-birth-topology-64.md) makes this statement quantitative. Put \(\theta=0.05+t\), \(\epsilon=-D(0.05)>0\), and \(\kappa=-H''(0.05)>0\). The central local model gives

\[
t_\pm=\pm\sqrt{\epsilon/\kappa}+O(\epsilon^{3/2}),
\qquad
\vartheta=\frac{2\kappa|t_+|}{1+H'(0.05)^2}+O(|t_+|^3),
\tag{7}
\]

while each short bridge mass is

\[
q_{\rm bridge}=2\rho_\theta(0.05)|t_+|+O(|t_+|^3).
\tag{8}
\]

For the rejected \(122\) graph, the actual offset is \(0.007766919\); the quadratic prediction is \(0.007774795\). Formula (7) predicts angle \(0.04224344\), compared with \(0.04237421\) observed. Formula (8) predicts bridge mass \(0.07476101\), compared with \(0.07476385\). These comparisons support the central fold description on the recorded curve. They do not locate or certify a transition parameter for an exact stationary branch.

The practical conclusion is specific: the saved postcontact curve supplies the correct straddling preimage order and masses, but the regular perpendicular cubic chart cannot be initialized as a smooth local continuation at its birth. A repair requires a singular local change of geometry and density, a degenerate tangency construction, or another support topology. The existing five-panel coordinate may describe a later regular crossing; its applicability there still requires a solved full-force current.

## Author check and finite endpoint

The new diagnostic records its own consistency checks. The refined contact displacement residual is below \(2.8\times10^{-17}\); the paired masses satisfy inversion to \(1.4\times10^{-15}\); the two upper angles sum to \(0.1\) within \(2.5\times10^{-16}\). The angle-to-positive-mass inversion residual is below \(5.6\times10^{-17}\), and the sampled identity (5) holds to \(4.2\times10^{-17}\). These are checks on the represented numerical curves, not outward error bounds on an unknown continuum solution.

No new Newton iteration follows this diagnosis. The stationary candidate at \(\tau=124\) remains numerical, the \(122\) proposal remains rejected, and no actual contact saddle or original-cycle incidence has been established. In particular, the two sampled parameters do not exclude an intervening loss of regularity or another topology before a central contact of the exact force solution. The result supplied here is the actual preimage topology of the recorded proposal and the precise singular boundary that a continuation method must handle next.
