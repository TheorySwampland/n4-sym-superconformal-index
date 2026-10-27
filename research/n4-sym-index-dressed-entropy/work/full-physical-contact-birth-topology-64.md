# Contact birth and the boundary of the positive panel chart

Date: 2026-10-27. Batch 64, baseline `74733d0`. The exploration entry was read in full. This note supplies a finite geometric classification for the first vector contact of an inversion-symmetric angular graph. It gives the actual tests needed to choose a contact chart, rather than presuming that a five-panel perpendicular cubic junction is a regular continuation coordinate. It performs no numerical run, source scan, saddle solve, or old certificate rerun.

The statements about a first contact are conditional on the indicated minimum and regularity hypotheses. The separate Batch 64 diagnostic finds the central-minimum pattern on the two stored positive curves and resolves four distinct, straddling contact preimages on the rejected \(\tau=122\) proposal. Their tangent angle is only about \(2.43^\circ\), so the positional five-panel pairing is supported while its perpendicular positive-cubic geometry is absent. A rejected analytic continuation curve is not promoted to a stationary physical measure.

## Contact function and exact tangent test

Write

\[
a=\log p=-\alpha-i\beta,
\qquad \alpha=\frac1{17},\quad \beta=\frac1{10},
\qquad U(\theta)=H(\theta)+i\theta,
\quad -\Theta\le\theta\le\Theta,
\tag{1}
\]

where \(H\) is real and odd. Assume \(\Theta>\beta/2\), so the angular overlap has nonempty interior. The vector relation
\(U(\theta-\beta)-U(\theta)=a\) is equivalent to

\[
D(\theta)=\alpha+H(\theta-\beta)-H(\theta)=0,
\qquad \beta-\Theta\le\theta\le\Theta.
\tag{2}
\]

Inversion acts on this contact parameter by

\[
\boxed{D(\beta-\theta)=D(\theta).}
\tag{3}
\]

A root and its reflected root therefore describe inversion-companion contacts. The fixed point \(\theta_0=\beta/2\) is the self-dual case, not two independent contacts.

Let \(h_L=H'(\theta-\beta)\) and \(h_U=H'(\theta)\) at a root. The translated logarithmic tangents are \(h_L+i\) and \(h_U+i\), giving the exact tests

\[
\sin\vartheta
=\frac{|D'(\theta)|}{\sqrt{1+h_L^2}\sqrt{1+h_U^2}},
\qquad
\boxed{\vartheta=\frac\pi2\quad\Longleftrightarrow\quad1+h_Lh_U=0.}
\tag{4}
\]

Here \(\vartheta\in[0,\pi/2]\) is the smaller angle between the tangent lines. In particular, a zero at a stationary point of \(D\) is a tangential contact. Two positive slopes cannot form a perpendicular contact. A repaired angular graph with a regular positive cubic crossing must have opposite radial-slope signs on its contacting portions.

This comparison uses logarithmic tangents. The holonomy-plane tangents must first be divided by their respective holonomies, as required by the physical reciprocal-contact equations.

## Central contact normal form

Put \(t=\theta-\theta_0\). Oddness of \(H\) gives

\[
D(\theta_0+t)
=\alpha-H(\theta_0+t)-H(\theta_0-t).
\tag{5}
\]

Thus the contact function is even about its central point. Suppose a smooth family of such graphs has its unique first minimum there, with

\[
\epsilon=-D(\theta_0),\qquad
\kappa=-H''(\theta_0)>0.
\]

For \(H\in C^4\) in a fixed neighborhood, with uniformly controlled derivatives and \(\kappa\) bounded away from zero, the contact normal form is

\[
D(\theta_0+t)=-\epsilon+\kappa t^2+O(t^4).
\tag{6}
\]

When \(\epsilon<0\), there is no contact in that neighborhood. At \(\epsilon=0\), there is one double contact root, and the two physical preimages are

\[
\theta=\pm\theta_0,
\qquad U(\theta_0)=-\frac a2,
\quad U(-\theta_0)=\frac a2.
\tag{7}
\]

They lie in the interior of the support when \(\Theta>\theta_0\). Their tangents coincide because \(H'\) is even. This is a self-dual tangency with two physical preimages. The vector divisor still has multiplicity one: the double zero in (6) is an intersection multiplicity, not a doubled residue of the physical kernel.

For small \(\epsilon>0\), the two nearby roots are

\[
t=\pm s,\qquad
s=\sqrt{\epsilon/\kappa}+O(\epsilon^{3/2}).
\tag{8}
\]

If \(s<\theta_0\), their four ordered physical preimages are

\[
-\theta_0-s< -\theta_0+s<\theta_0-s<\theta_0+s.
\tag{9}
\]

The contact pairs are \((1,3)\) and \((2,4)\). Define the upper vertices

\[
C_-=U(\theta_0-s),\qquad C_+=U(\theta_0+s).
\]

Then the straddling contact constraint and its splitting are

\[
C_-+C_+=-a,\qquad
\frac{C_+-C_-}{2}
=s\bigl(H'(\theta_0)+i\bigr)+O(s^3).
\tag{10}
\]

This is exactly the positional pairing used in the five-panel chart, but it is not its perpendicular-contact geometry. Equations (4) and (6) instead give

\[
\vartheta
=\frac{2\kappa s}{1+H'(\theta_0)^2}+O(s^3)
\longrightarrow0.
\tag{11}
\]

The positive four-half-arc contact theorem at vector strength one requires a perpendicular crossing and a vanishing \(1/3\) density under its stated regularity assumptions. Consequently that chart cannot pass through (7) as a regular \(C^1\) deformation of the finite-density precontact graph. A continuation using it would need a singular geometry and density layer, or a different support topology; the geometric normal form alone chooses neither.

## Mass collapse and a conditional matched scale

Let \(m(\theta)\) be the cumulative positive mass along increasing angle, with
\(m(-\theta)=1-m(\theta)\). Suppose its angular density \(\rho_\theta=m'\) is positive and \(C^2\) near \(\theta_0\). The two short bridge panels between the paired contact vertices have equal mass

\[
q_{\rm br}=m(\theta_0+s)-m(\theta_0-s)
=2\rho_\theta(\theta_0)s+O(s^3).
\tag{12}
\]

Their geometric length is \(\ell=2|H'(\theta_0)+i|s+O(s^3)\). The central and outer panel masses have nonzero limits if the contact preimages stay away from the soft endpoints and the center. Thus the five-panel description reaches a boundary where its two bridge masses vanish and its four contact vertices merge pairwise. At the self-dual event only three nonzero physical panels remain. Initializing a five-panel Newton problem with four separated vertices and fixed positive bridge mass does not describe this limit.

A useful conditional matching scale follows if a hypothetical cubic contact layer is to match a finite nonzero precontact line density \(\rho_\ell\) at distance \(\ell\). Its local law \(d\mu/d|U-C|\sim A|U-C|^{1/3}\) requires

\[
q_{\rm br}\asymp\rho_\ell\ell,
\qquad A\asymp\rho_\ell\ell^{-1/3}.
\tag{13}
\]

This is a matching requirement, not an existence result. In particular \(A\) diverges when the bridge collapses. For the beta-weight chart, the bridge's cubic coefficient
\(|V_{\rm br}|=(140q_{\rm br}/(3A))^{3/4}\) then has the correct scale \(|V_{\rm br}|\asymp\ell\). If \(A\) were held fixed instead, that coefficient would scale as \(\ell^{3/4}\), which is larger than the shrinking geometric separation.

In terms of \(\eta=\sqrt\epsilon\), a matched coordinate would therefore use

\[
C_+-C_-=O(\eta),\qquad
q_{\rm br}=O(\eta),\qquad
A=O(\eta^{-1/3}),
\tag{14}
\]

together with a geometry layer capable of an order-one tangent rotation. This identifies why a fixed-amplitude regular polynomial contact initialization need not track the first transition. It does not establish that the full-force problem admits the matched layer.

## Other first-contact topology

The minimum location must be obtained from the actual positive curve. The following alternatives are distinct, assuming no coincident preimages or simultaneous higher vector contacts.

| Location of the first zero of \(D\) | Generic event | Consequence for a panel chart |
| --- | --- | --- |
| The central point \(\theta_0\) | One double root, two self-dual interior preimages; then two roots and four interior preimages | Two bridge panels collapse at birth; the critical contact is tangent |
| A pair of off-center interior minima | Two inversion-related double roots; then four roots and generically eight interior preimages | A five-panel chart misses the extra contact pair after birth; nine physical panels are generically required |
| The endpoints of the angular-overlap interval | An endpoint/interior contact and its inversion companion | The first event includes the physical soft endpoints; the four-half-arc cubic hypothesis does not apply there |

For an endpoint event, the roots are \(\theta=\Theta\) and \(\theta=\beta-\Theta\), so the physical preimages include the two soft endpoints \(\pm\Theta\) and the two interior points \(\pm(\Theta-\beta)\). At the event there are generically three physical panels. If contact roots subsequently enter the interior, the new outer panels are born with zero mass. Under a nondegenerate root entering linearly with the source parameter and an ordinary square-root endpoint density, that new mass scales as the source displacement to the power \(3/2\). This is a different boundary of the five-panel chart from the central bridge collapse in (12).

The special case \(\Theta=\beta/2\), where the overlap interval itself collapses, is an endpoint-to-endpoint contact and is outside all the interior normal-form hypotheses above. Degenerate minima or simultaneous zeros at several locations likewise require additional local data.

## Application to the recorded positive curve

The [one bounded preimage diagnostic](full-physical-first-contact-preimage-64.json) reads the accepted \(\tau=124\) coefficients and reconstructs the rejected \(122\) proposal once at its saved endpoint, without a new endpoint Newton solve. The new observable is the contact preimage, positive mass, and tangent geometry. Its reported center data are

| Recorded curve | \(D(0.05)\) | \(D''(0.05)\) | Detected contact root |
| --- | ---: | ---: | --- |
| Accepted \(\tau=124\) candidate | \(0.000909662770529\) | \(6.53680016630\) | None |
| Rejected \(\tau=122\) proposal | \(-0.000202712864542\) | \(6.70707869340\) | \(0.0422330811472082,\ 0.0577669188527915\) |

For each curve, the diagnostic detects only the critical point \(\theta_0=0.05\); sampled values of \(D'\) are negative to its left and positive to its right. Endpoint values of \(D\) remain positive, approximately \(0.01446\) and \(0.01416\), respectively. This is finite sampled information, not an interval proof that all critical points have been located.

The rejected curve's four ordered mass preimages are

\[
(0.165086299399,\ 0.239850147588,\
  0.760149852412,\ 0.834913700601),
\tag{15}
\]

and the resolved pairings are exactly \((1,3)\) and \((2,4)\). The corresponding five panel masses are approximately

\[
(0.165086299399,\ 0.074763848190,\ 0.520299704823,\
  0.074763848190,\ 0.165086299399).
\tag{16}
\]

Every detected preimage is more than \(0.05707\) in angle from the nearest support endpoint. Thus these detected contacts are interior and are not endpoint events on the rejected \(122\) curve.

Both reciprocal pairs have translated tangent angle
\(0.0423742076279\) radians, or \(2.42786325729^\circ\). Their positive line densities are approximately \(4.60545244846\) and \(4.05234451838\), both nonzero. They therefore fail the perpendicular, vanishing-density conditions of the regular positive cubic contact. The earlier five-panel calculation used the correct straddling positional pairing for this proposal, but imposed a substantially different local geometry and density.

The same record compares the central normal form with the two observed roots:

| Quantity | Observed | Leading central prediction |
| --- | ---: | ---: |
| Root offset \(s\) | \(0.00776691885279\) | \(0.00777479509925\) |
| Tangent angle | \(0.0423742076279\) | \(0.0422434445342\) |
| Each bridge mass | \(0.0747638481897\) | \(0.0747610064314\) |

This gives a concrete geometric explanation for the four-vertex pattern and its small crossing angle. It supports the central tangency normal form as the local description of these two recorded proposals. It does not certify a transition parameter, a continuous stationary branch between the proposals, or the absence of another event between \(122\) and \(124\).

## Finite conclusion

The newly resolved \(122\) preimages support the four-distinct-vertex straddling pairing, but not the perpendicular positive-cubic contact law. Under the central-first-minimum hypothesis, entering that pairing from the contact-free side occurs at the self-dual tangency (7), where the two bridge panels collapse. Any further construction using the positive cubic chart must resolve that singular boundary and its geometry layer; a regular fixed-amplitude continuation of the existing smooth density is not the relevant limit.

These tests concern the geometry and current of the specified positive curve. They do not repair a failed force equation, establish a continued stationary solution, or determine the original-cycle incidence and pressure.
