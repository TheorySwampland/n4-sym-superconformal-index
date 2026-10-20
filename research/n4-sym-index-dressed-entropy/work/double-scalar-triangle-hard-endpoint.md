# Triangle hard endpoint

Date: 2026-10-20. The smallest joint triangle–spectator period has a signed hard-endpoint divergence. With one triangle, one bare original root, and the original trace constraint, a confluent cubic return placed at the endpoint gives a nonzero \(\delta^{-3}\) term. The full triangle activity and both original-root attachment assignments are included. For the constant analytic test source, the leading signed coefficient is positive real.

The theorem concerns a matched finite hard interval of width \(L=O(\beta)\), with \(\delta\downarrow0\) at fixed \(L,\beta\). It does not place the return at a global original endpoint \(L_0\) fixed independently of \(\beta\) as \(\beta\downarrow0\). Applying it to a physical interval cut of size \(O(\beta)\) also requires that cut to be an actual inherited face; cancellation against its neighboring cut current remains a separate question.

For a general symmetric analytic source, the leading term contains its exact endpoint evaluation. Thus the calculation is source-preserving. Taking the source to be \(1\) is an operator test, not a replacement of the physical \(F_N\). The result rules out a regulator-uniform hard-endpoint operator bound. A fixed finite example with exponent three does not by itself rule out a \(\delta^{-O(D)}\) growing-deficit bound or decide the original physical proposition. The deduction awaits independent review.

## Exact finite physical pairing

Take \(p=2,q=3\), with two original roots. The total physical slot count is seven. Let

$$
v=e^{2\pi i x},\qquad w=e^{2\pi i y},
\qquad (x,y)\in[-L,L]^2.
\tag{1}
$$

The original hard trace slice is

$$
T_0^{(2)}
=\{(x,y)\in[-L,L]^2:x+y=0\}.
\tag{2}
$$

Choose \(0<L<L_*\), with \(L_*\) sufficiently small, and put

$$
\boxed{
a_\delta
=\exp\!\left(
\delta+\frac{2\pi i}{3}-\frac{4\pi iL}{3}
\right),
\qquad t=u=a_\delta,\qquad \delta>0.
}
\tag{3}
$$

Write \(a_0=a_\delta|_{\delta=0}\). Its angular detuning is \(O(L)\), so it is within an \(O(\beta)\) phase allowance when \(L=O(\beta)\). The endpoint relation is

$$
a_0^3=e^{-4\pi iL}.
\tag{4}
$$

In the admissible small-temperature interpretation, first choose \(L\le c\beta\) and then let \(\delta\) tend to zero. Setting \(L=L_0\) for a positive global width independent of \(\beta\) would eventually violate that angular allowance. The finite theorem below does not make that substitution.

The exact top-family formula is [top outgoing triangle](double-scalar-outgoing-top-triangle.md). At equal colours its complete triangle activity simplifies to

$$
\boxed{
\mathcal A(a)
=\frac{(a-1)^5(a+1)(a^2+1)^3(a^2+a+1)^2}{a^8}.
}
\tag{5}
$$

The full triangle–spectator kernel, including the original-original pair interaction, is

$$
\boxed{
K_a(U)=
-\frac{
(a^2-U)(U-1)(Ua^2-1)^3(Ua^4-1)^3}
{a^2(Ua-1)^4(Ua^3-1)^4}.
}
\tag{6}
$$

Thus all four cubic-return poles remain in \((Ua^3-1)^4\). The other denominator in (6) is separated from the central original-root phase.

Define the exact source evaluation for the triangle attached to \(v\):

$$
\Phi_\delta(x,y)
=F_7\!\left(
v,w;\,
a_\delta v,a_\delta v;\,
a_\delta^2v,a_\delta^2v,a_\delta^2v
\right).
\tag{7}
$$

If the full source has other fixed physical arguments, retain them in (7). The source for the triangle attached to \(w\) is \(\Phi_\delta(y,x)\), by physical permutation symmetry.

The signed trace pairing considered below is exactly

$$
\boxed{
\begin{aligned}
\mathcal T_\delta[F]
=\int_{T_0^{(2)}}\mathcal A(a_\delta)
\big[
&K_{a_\delta}(v/w)\Phi_\delta(x,y)\\
&+K_{a_\delta}(w/v)\Phi_\delta(y,x)
\big]\,dH_1(x,y).
\end{aligned}
}
\tag{8}
$$

There is no additional raw factor \(Q(v/w)\): it is already included in (6). Equation (8) is the complete normalized auxiliary residue sum, multiplied by the original pair density. The original global prefactors multiply (8) unchanged; a prefactor with a finite nonzero regulator limit does not alter the conclusion.

The auxiliary contour computation giving (8) retains the complete positive and negative annular boundaries and their angular sides. The endpoint analyzed here is the original real-root boundary in (2), not an auxiliary face omitted from that computation.

## Endpoint coefficient

Remove only the displayed cubic denominator:

$$
B_a(U)=(Ua^3-1)^4K_a(U).
\tag{9}
$$

This is holomorphic near \((a,U)=(a_0,a_0^{-3})\), and direct evaluation gives

$$
B_a(a^{-3})
=-
\frac{
(a-1)^4(a^2+a+1)(a^4+a^3+a^2+a+1)}
{a^3(a+1)^4}.
\tag{10}
$$

The complete activity-times-unit coefficient is therefore

$$
\boxed{
C_L
=\mathcal A(a_0)B_{a_0}(a_0^{-3})
=-
\frac{
(a_0-1)^9(a_0^2+1)^3(a_0^2+a_0+1)^3
(a_0^4+a_0^3+a_0^2+a_0+1)}
{a_0^{11}(a_0+1)^3}.
}
\tag{11}
$$

For every sufficiently small fixed \(L>0\), \(C_L\ne0\). In particular, the activity has not been dropped: its two small cubic-resonance factors are nonzero at this detuned endpoint. The kernel numerator contributes a third such factor.

Let

$$
v_0=e^{2\pi iL},\qquad
w_0=e^{-2\pi iL}=a_0^3v_0.
\tag{12}
$$

The actual endpoint source value is

$$
\boxed{
\Phi_0=
F_7\!\left(
v_0,w_0;\,
a_0v_0,a_0v_0;\,
a_0^2v_0,a_0^2v_0,a_0^2v_0
\right).
}
\tag{13}
$$

For the source-preserving asymptotic, assume the family in (7) has a controlled holomorphic continuation near the endpoint configuration and a \(C^1\) limit there as \(\delta\downarrow0\). No source factorization is required. The nonvanishing conclusion requires \(\Phi_0\ne0\). The constant analytic test source has \(\Phi_0=1\).

## Signed trace asymptotic

On (2), write \(y=-x\). Then \(dH_1=\sqrt2\,dx\), \(v/w=e^{4\pi ix}\), and the two attachment integrals are exactly equal by \(x\mapsto-x\). Consequently,

$$
\mathcal T_\delta[F]
=2\sqrt2\int_{-L}^{L}
\mathcal A(a_\delta)
K_{a_\delta}(e^{4\pi ix})
\Phi_\delta(x,-x)\,dx.
\tag{14}
$$

At the right endpoint set \(x=L-s\), \(s\ge0\). Equations (3)–(4) give the exact return factor

$$
e^{4\pi ix}a_\delta^3-1
=e^{3\delta-4\pi is}-1.
\tag{15}
$$

The other factors in the one-assignment integrand are

$$
C_L\Phi_0+O(\delta+s).
\tag{16}
$$

The elementary signed half-line integral is

$$
\boxed{
\int_0^\infty(3\delta-4\pi is)^{-4}\,ds
=\frac{i}{324\pi}\,\delta^{-3}.
}
\tag{17}
$$

The sign follows from the antiderivative
\((3\delta-4\pi is)^{-3}/(12\pi i)\), evaluated from \(0\) to infinity.

For \(0\le s\le2L\), the exact denominator in (15) is comparable to \(\delta+s\). Replacing its fourth inverse power by the linear denominator in (17) has an integrated error \(O(\delta^{-2})\). The coefficient error in (16) has the same bound, and extending the linear tail beyond \(2L\) changes the result by \(O(1)\). Therefore

$$
\int_{-L}^{L}
\mathcal A(a_\delta)
K_{a_\delta}(e^{4\pi ix})
\Phi_\delta(x,-x)\,dx
=
\frac{iC_L\Phi_0}{324\pi}\delta^{-3}
+O(\delta^{-2}).
\tag{18}
$$

Combining both anchor assignments and the exact coarea gives

$$
\boxed{
\mathcal T_\delta[F]
=
\frac{i\sqrt2\,C_L\Phi_0}{162\pi}\delta^{-3}
+O(\delta^{-2}).
}
\tag{19}
$$

The constants in the remainder may depend on the fixed \(L\) and the stated source neighborhood. This is a signed asymptotic, not a lower bound inferred from an absolute kernel.

At the corner \((x,y)=(L,-L)\), the triangle-at-\(v\) assignment is singular. The triangle-at-\(w\) assignment is regular there: its cubic phase tends to \(e^{-8\pi iL}\ne1\). Its singularity occurs instead at the opposite corner. The symmetry in (14) shows that the two contributions add, rather than cancel.

## Nonzero constant-source sign

For \(F_7=1\), write

$$
\theta=\frac{2\pi}{3}-\frac{4\pi L}{3}.
\tag{20}
$$

Equation (11) becomes

$$
\begin{aligned}
C_L
={}&-512i\,
\frac{\sin^9(\theta/2)}{\cos^3(\theta/2)}
\cos^3\theta\,
(1+2\cos\theta)^3\\
&\hspace{25mm}\times
(1+2\cos\theta+2\cos2\theta).
\end{aligned}
\tag{21}
$$

For sufficiently small \(L>0\), \(\theta\) lies just below \(2\pi/3\). Then \(\cos^3\theta<0\), \(1+2\cos\theta>0\), and \(1+2\cos\theta+2\cos2\theta<0\). Hence

$$
\boxed{iC_L>0.}
\tag{22}
$$

The leading term in (19) is therefore positive real for the constant source. In particular, neither activity phases nor the complete attachment sum remove the endpoint divergence.

## Original real Fourier representation

The original Fourier phase before imposing the trace is

$$
e^{2\pi i\lambda(x+y)}.
\tag{23}
$$

No captured triangle slot is added to this phase. On the trace slice it is exactly one.

There is also a fixed-real-\(\lambda\) signed hard-corner asymptotic. Define \(\mathcal B_\delta(\lambda;F)\) by integrating the bracketed full density in (8) over \([-L,L]^2\), with Lebesgue measure and the factor (23). At the first corner, put

$$
x=L-P,\qquad y=-L+Q,\qquad P,Q\ge0.
\tag{24}
$$

Then

$$
Ua_\delta^3-1
=e^{3\delta-2\pi i(P+Q)}-1,
\qquad
e^{2\pi i\lambda(x+y)}
=e^{2\pi i\lambda(Q-P)}.
\tag{25}
$$

At fixed \(\lambda\), this phase has corner value one. The leading integral is

$$
\begin{aligned}
\int_0^\infty\!\!\int_0^\infty
(3\delta-2\pi i(P+Q))^{-4}\,dP\,dQ
&=
\int_0^\infty s(3\delta-2\pi is)^{-4}\,ds\\
&=-\frac1{216\pi^2}\delta^{-2}.
\end{aligned}
\tag{26}
$$

Both attachment corners again add, yielding

$$
\boxed{
\mathcal B_\delta(\lambda;F)
=-\frac{C_L\Phi_0}{108\pi^2}\delta^{-2}
+O_{\lambda,L}(\delta^{-1}).
}
\tag{27}
$$

This expansion is at fixed real \(\lambda\); it is not uniform in \(\lambda\). It must not be Fourier-integrated termwise to obtain (19). The trace result was derived directly from the original coarea in (14).

## Small colour splitting

The divergence is not confined to a formal equal-colour substitution. For a fixed sufficiently small real \(\sigma\), take

$$
t_\delta=a_\delta e^{i\sigma\delta},
\qquad
u_\delta=a_\delta e^{-i\sigma\delta}.
\tag{28}
$$

The four endpoint-scaled denominators are

$$
3+i j\sigma-4\pi ir,\qquad
j\in\{-3,-1,1,3\},
\tag{29}
$$

after \(s=\delta r\). Their signed half-line integral is continuous in \(\sigma\), and at \(\sigma=0\) equals \(i/(324\pi)\). It remains nonzero for sufficiently small \(\sigma\). The activity, regular unit and physical endpoint source converge to the same quantities in (11) and (13). Thus a nonzero \(\delta^{-3}\) leading term persists along distinct-colour paths.

## Meaning for the joint period

This finite example retains the four cubic-return factors, the full activity, the original root-pair interaction, the two attachment assignments and the original trace. There is only one triangle, so no triangle–triangle factor is absent from the calculation.

The detuning in (3) is fixed on the hard-interval scale as \(\delta\) tends to zero. In a multi-triangle extension, the shifted triangle–triangle zeros would lie at \(U=a_0^3,a_0^{-3}=e^{\mp4\pi iL}\), while anchors near the same endpoint have ratio near one. One therefore cannot use the aligned cubic-resonance scaling in which those shifted zeros also approach the equality scale. Establishing a growing-cluster statement requires retaining those exact factors separately.

For an analytic physical source with finite nonzero endpoint value (13), equation (19) supplies its actual leading coefficient. If that value vanishes, the relevant endpoint source jet must be analyzed instead. No nonvanishing assertion for an unspecified collective filter is made.

The constant-source result proves that the matched finite hard endpoint prevents a regulator-uniform bound even for the smallest joint signed period. It also shows why an interior distributional limit or an estimate on a smoothly supported test source is insufficient at that endpoint. It does not establish an obstruction at the fixed global original endpoint in the small-\(\beta\) regime, or after adjoining currents at a physical clipped interface have been summed. The growing-deficit power, cross-cut incidence and complete physical signed-core estimate remain separate arguments.
