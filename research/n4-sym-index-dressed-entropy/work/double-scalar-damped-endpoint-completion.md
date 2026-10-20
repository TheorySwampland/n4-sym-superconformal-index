# Damped endpoint completion

Date: 2026-10-20. A contour crossing at the mixed endpoint ladder need not produce exponentially growing Fourier terms. Moving raw contours in the Fourier damping direction gives an exact completion by roofs, endpoint curtains and crossed-pole fibers supported in the same damping half-plane. For the simple return, the endpoint fiber is explicit and decays as \(1/|\ell|\), rather than at the exponential rate of the roof. Its source is the inherited source evaluated on the captured chain. This resolves the Fourier sign of that local completion, but not its complete external coefficient norm or its real-trace estimate. The deduction awaits independent review.

The obstruction to a pole-free prescribed-side bow is [double-scalar-mixed-endpoint-ladder.md](double-scalar-mixed-endpoint-ladder.md). The present construction crosses the indicated divisor and keeps its residue. The complementary full-kernel axis coefficient and its color confluence are in [double-scalar-axis-endpoint-contraction.md](double-scalar-axis-endpoint-contraction.md). The retained analytic-core estimate needed for Fourier reconstruction is [double-scalar-quadratic-endpoint-tail.md](double-scalar-quadratic-endpoint-tail.md). All coordinates below are rotated scaled coordinates, so the original real raw interval is horizontal and its normal is the normal used in the endpoint-ladder note.

## Directed raw sweep

Let \(I=[A,B]\), \(a>0\), and \(\lambda>0\). For a meromorphic raw integrand

$$
f(z;X)=e^{-i\lambda z}F(z;X),
\tag{1}
$$

hold every auxiliary parameter \(X\) fixed. Let \(V_A,V_B\) be the vertical segments oriented downward from \(A,B\) to \(A-ia,B-ia\), and define the completed lower path

$$
C_a=V_A+(I-ia)-V_B.
\tag{2}
$$

The clockwise rectangle formula is

$$
\boxed{
\int_I f(z;X)\,dz
=\int_{C_a}f(z;X)\,dz
-2\pi i\sum_{\substack{A<\operatorname{Re}p<B\\-a<\operatorname{Im}p<0}}
\operatorname*{Res}_{z=p}f(z;X).
}
\tag{3}
$$

First read this formula when no pole lies on the rectangle boundary. Its continuation to a boundary contact is the joint current obtained from (3), with the same small detuning or indentation in every term. The endpoint curtains and the residue fibers are not independent boundary prescriptions.

Every roof, curtain and captured raw point in (3) has nonpositive imaginary part. Consequently

$$
|e^{-i\lambda z}|=e^{\lambda\operatorname{Im}z}\le1.
\tag{4}
$$

At a pole of order \(r\), write \(F(z)=\phi(z)/(z-p)^r\). The exact residue is

$$
\operatorname*{Res}_{p} e^{-i\lambda z}F(z)
=e^{-i\lambda p}
\sum_{j=0}^{r-1}
\frac{(-i\lambda)^j}{j!}
\frac{\phi^{(r-1-j)}(p)}{(r-1-j)!}.
\tag{5}
$$

Thus multiplicity adds normalized source derivatives and polynomial Fourier powers; it does not change the damping sign. Equation (5) does not bound the external coefficients inside \(\phi\), especially when opposite-prescription poles approach one another.

For the physical raw determinants on the top mean arc, the inner negative nodes and all terminal outer nodes are below the raw line; the inner positive nodes are above it. For large \(N\), their first-layer normal distances are \(O(D\delta_{\max}/\beta)\), so a small fixed scaled depth \(a\) contains the lower nodes while remaining below the nonzero-layer and source margins. The downward sweep crosses precisely the lower nodes. Repeating (3) in the exposed raw variables preserves (4) for their complete Fourier phase. The reflection of this construction handles \(\ell<0\), using upward contours and upper captures.

This is a geometric identity for the actual raw meromorphic expression, including its full external kernel and coupled source. It does not require replacing that source by a coefficient independent of the other raw variables. When a captured pole reaches \(\operatorname{Re}p=A\) or \(B\), the capture fiber ends on the corresponding curtain. Keeping that shared boundary is essential.

## Simple return with its source

The local chain of a positive raw pole, an outgoing external pole, and a negative raw pole has the rational normal form

$$
\frac{1}
{(x-p-i\alpha)(p-m-r-i\beta)(y-m+i\gamma)},
\qquad \alpha,\beta,\gamma>0,
\tag{6}
$$

with

$$
\varepsilon=\alpha+\beta+\gamma.
\tag{7}
$$

The signs and analytic conversion factors between (6) and the physical light arguments belong to the inherited coefficient. For the \(t\)-return at the inner top mean level,

$$
\alpha=\epsilon_t+\eta_b,\qquad
\beta=\epsilon_t,\qquad
\gamma=\epsilon_t-\eta_b,\qquad
\varepsilon=3\epsilon_t.
\tag{8}
$$

The two auxiliary integrations on the full real lines give

$$
\int_{\mathbb R^2}
\frac{dp\,dm}
{(x-p-i\alpha)(p-m-r-i\beta)(y-m+i\gamma)}
=\frac{4\pi^2}{x-y-r-i\varepsilon}.
\tag{9}
$$

For example, the first integration closes above at \(p=m+r+i\beta\), and the second closes above at \(m=y+i\gamma\). Their residues give the displayed sign and coefficient.

For compact auxiliary contours, (9) identifies the local polar term when the other auxiliary sides have fixed clearance. Their remaining terms are retained in the full current. With a coupled source, the polar coefficient is its value on the captured chain, together with the undisplayed kernel factors. In particular, on \(x-y-r-i\varepsilon=0\),

$$
p=x-i\alpha,\qquad
m=x-r-i(\alpha+\beta),\qquad
y=x-r-i\varepsilon.
\tag{10}
$$

This is evaluation of the original source, not a new smaller-rank source. If additional divisors meet (10), their current must be kept; they cannot be absorbed into an assumed holomorphic amplitude.

The remaining calculation therefore concerns

$$
J(r,\varepsilon;\lambda)
=\int_I\int_I
\frac{e^{-i\lambda(x+y)}H(x,y)}
{x-y-r-i\varepsilon}\,dy\,dx,
\tag{11}
$$

where \(H\) is the inherited holomorphic amplitude on the indicated deformation rectangle. Other coordinates and the original source fields may remain as parameters throughout.

## Exact finite endpoint capture

Put \(L=B-A\), and write

$$
r=L-h,\qquad 0<h<L,\qquad 0<\varepsilon<a.
\tag{12}
$$

Apply (3) first to \(y\), then to \(x\), keeping every residue. Let \(J_{C_a}\) denote (11) with both intervals replaced by \(C_a\), with the inherited common prescription at a crossing. Then

$$
\boxed{
\begin{aligned}
J(r,\varepsilon;\lambda)
={}&J_{C_a}(r,\varepsilon;\lambda)\\
&-2\pi e^{-i\lambda(A+B+h)}
\int_0^{a-\varepsilon}
e^{-\lambda(2s+\varepsilon)}
H\bigl(B-is,A+h-i(s+\varepsilon)\bigr)\,ds.
\end{aligned}
}
\tag{13}
$$

The second line is the endpoint capture. Both captured raw coordinates remain in the lower half-plane.

For a direct derivation, define

$$
G(y)=e^{-i\lambda(2y+r+i\varepsilon)}
H(y+r+i\varepsilon,y).
\tag{14}
$$

The first \(y\)-shift captures the pole for \(x\in[B-h,B]\). The subsequent \(x\)-shift captures it along the lower horizontal part and the left curtain of the \(y\)-path. The three residue legs are

$$
\begin{aligned}
&2\pi i\int_{A-i\varepsilon}^{A+h-i\varepsilon}G(y)\,dy,\\
&-2\pi i\int_{A-ia}^{A+h-ia}G(y)\,dy,\\
&-2\pi i\int_{A-i\varepsilon}^{A-ia}G(y)\,dy.
\end{aligned}
\tag{15}
$$

Holomorphy of \(G\) on this small rectangle combines them exactly into

$$
-2\pi i\int_{A+h-i\varepsilon}^{A+h-ia}G(y)\,dy.
\tag{16}
$$

Parameterizing \(y=A+h-i(s+\varepsilon)\) gives (13). Every raw coordinate on each of the three separate legs already has nonpositive imaginary part. The combination does not cancel an exponentially growing Fourier contribution.

If \(G\) has further divisors in this rectangle, formula (15) remains the relevant residue-chain expression. Replacing it by (16) then requires the additional crossed residues. The source and the full kernel determine whether that extra continuation is allowed.

## Curtain jump at the resonant endpoint

For \(h<0\), equivalently \(r>L\), the same lower sweep crosses no divisor, so \(J=J_{C_a}\). At \(h=0\), the right \(x\)-curtain and left \(y\)-curtain meet the pole. Their contribution, including their chain orientations, is

$$
T_h=e^{-i\lambda(A+B)}
\int_0^a\int_0^a
\frac{e^{-\lambda(s+t)}
H(B-is,A-it)}
{h+i(t-s-\varepsilon)}\,ds\,dt.
\tag{17}
$$

The two boundary values obey

$$
\boxed{
\begin{aligned}
T_{0+}-T_{0-}
={}&2\pi e^{-i\lambda(A+B)}
\int_0^{a-\varepsilon}
e^{-\lambda(2s+\varepsilon)}\\
&\hspace{27mm}\times
H\bigl(B-is,A-i(s+\varepsilon)\bigr)\,ds.
\end{aligned}
}
\tag{18}
$$

Indeed, \(1/(h+iv)\) has jump \(2\pi\delta(v)\) as \(h\) passes through zero. The other product-path terms have continuous limits: their possible contacts are locally integrable \(1/z\) singularities in two real parameters. The limit of the capture in (13) is precisely the opposite of (18). Thus the completed formula specifies the resonant endpoint current without choosing an arbitrary half-residue on the curtain.

For a bounded \(H\), its captured-line modulus is at most

$$
\frac{\pi\|H\|_\infty}{\lambda}
\left(e^{-\lambda\varepsilon}
-e^{-\lambda(2a-\varepsilon)}\right)
\le\frac{\pi\|H\|_\infty}{\lambda}.
\tag{19}
$$

For \(H=1\), the first expression is exact up to its phase and orientation. In contrast, the roof–roof phase is bounded by \(e^{-2a\lambda}\). The endpoint capture therefore has algebraic damping that cannot be replaced by the roof's fixed exponential rate.

## Uniform simple-corner Fourier bound

At \(r=L\), set \(P=B-x\), \(Q=y-A\). Apart from the phase and sign in (11), the constant-amplitude corner integral is

$$
F_\varepsilon(\lambda)
=\int_0^L\int_0^L
\frac{e^{i\lambda(P-Q)}}{P+Q+i\varepsilon}\,dP\,dQ.
\tag{20}
$$

Its exact Laplace representation is

$$
F_\varepsilon(\lambda)
=\int_0^\infty e^{-i\varepsilon\tau}
\frac{1-2e^{-\tau L}\cos(\lambda L)+e^{-2\tau L}}
{\tau^2+\lambda^2}\,d\tau.
\tag{21}
$$

Fubini is justified by the integrability of \(1/(P+Q)\) on the square. The numerator in (21) is between zero and four, hence

$$
\boxed{
|F_\varepsilon(\lambda)|
\le \min\left\{2L\log2,\frac{2\pi}{\lambda}\right\},
\qquad \varepsilon\ge0,\quad \lambda>0.
}
\tag{22}
$$

At zero regulator,

$$
F_0(\lambda)=\frac{\pi}{2\lambda}+O_L(\lambda^{-2})
\qquad(\lambda\longrightarrow\infty).
\tag{23}
$$

Thus the algebraic endpoint tail is present in the completed simple current itself.

The same \(1/\lambda\) bound holds for a coupled \(C^1\) amplitude on the real square, with an explicit first-derivative allowance. Write its amplitude as \(H(0,0)+G(P,Q)\). Then \(|G|\le(P+Q)\|\nabla H\|_\infty\), and the differential operator \(\partial_P-\partial_Q\) annihilates the denominator while differentiating the Fourier phase by \(2i\lambda\). Integration by parts gives

$$
\left|
\int_{[0,L]^2}
\frac{e^{i\lambda(P-Q)}H(P,Q)}
{P+Q+i\varepsilon}\,dP\,dQ
\right|
\le
\frac{C}{\lambda}
\left(|H(0,0)|+L\|\nabla H\|_\infty\right),
\tag{24}
$$

uniformly in \(\varepsilon\ge0\). The boundary term is bounded because \(G\) vanishes at the corner. The interior term uses \(\int_{[0,L]^2}(P+Q)^{-1}\,dP\,dQ=2L\log2\). A fixed holomorphic source tube supplies the derivative in (24) by its normalized Cauchy bound; no polynomial coefficient norm of the central filter is needed.

Equation (24) concerns the simple endpoint fiber. Differentiating the effective return can produce its squared denominator, whose corner integral has a logarithmic regulator singularity. The full color pairing, endpoint variation and source derivative must then be retained. Simple-current damping alone does not bound that confluent current.

## Several pure-axis returns

For the resonant \(k\)-return \(t\)-axis ladder, write the scaled return as \(c_t\) and the scalar scaled normal as \(\epsilon_t\). The original raw sites on the captured chain are

$$
x_j=B-jc_t-i(s+3j\epsilon_t),
\qquad 0\le j\le k,\qquad
kc_t=B-A.
\tag{25}
$$

Here \(s\ge0\) is the depth of the first endpoint. If every raw contour has been lowered by \(a\), the endpoint fiber has

$$
0\le s\le a-3k\epsilon_t,
\tag{26}
$$

provided the upper endpoint of this interval is positive. Every original raw root retains coefficient \(+1\) in the Fourier trace. Consequently

$$
\left|
e^{-i\lambda\sum_{j=0}^k x_j}
\right|
=
\exp\left[
-\lambda\left((k+1)s+
\frac32\epsilon_t k(k+1)\right)
\right].
\tag{27}
$$

The total Fourier mass of this fiber is therefore at most

$$
\frac{\exp[-\tfrac32\lambda\epsilon_t k(k+1)]}
{(k+1)\lambda}.
\tag{28}
$$

The exact kernel activity, residue Jacobian, source evaluated at every captured slot, and any additional currents multiply this geometric factor. None has been discarded or bounded by (28). This formula establishes only the Fourier sign and the endpoint integration scale.

## Real trace and scope

The contour operations are performed at fixed real Fourier parameter before reconstructing the original real affine trace. The captured points in (10), (13) and (25) can be complex at positive regulator. They remain evaluations inside that Fourier representation; they are not inserted into a new delta function imposing a complex trace. The original source fields, their diagonal scalar, the exact physical slot count and the collective filter are retained.

The simple endpoint fiber is not absolutely Fourier integrable by itself. For a symmetric interval \(A+B=0\), (23) has a nonoscillatory \(1/|\ell|\) tail. Directly imposing \(x+y=0\) in the isolated endpoint model produces \(\int_0^L(2P+i\varepsilon)^{-1}\,dP\), which diverges logarithmically as the regulator vanishes. The extra analytic core directions, or an additional physical cancellation, are therefore substantive requirements. The quadratic endpoint tail supplies a possible dominating factor only after the complete external coefficient and its source hypotheses have been established.

What is proved here is an exact local endpoint completion with inherited source, its curtain-jump prescription, and the absence of exponential Fourier growth in its directed captures. The full mixed current still requires its complete kernel coefficient, color confluence, other capture strata and endpoint grouping. Those requirements cannot be replaced by a pole-free bow or by the exponential roof estimate alone.
