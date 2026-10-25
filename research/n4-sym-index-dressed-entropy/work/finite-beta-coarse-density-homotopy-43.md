# A protected homotopy to the exact coarse contour

Date: 2026-10-25. Convex interpolation of the complex cumulative density gives an explicit configuration path from the real stage grid to the exact coarse quantiles. The path retains the complete-source strip and avoids every translated vector divisor. It therefore transports a coherent finite-rank logarithm from the positive rigid-tilt boundary prescription to the coarse array.

This is a path of specified configurations. It is not a homotopy of the original product integration cycle, and it does not yet connect the finite optical cells to that cycle. The deduction awaits separate independent review.

## Density interpolation on one fixed domain

Fix the stage \(M\), write \(\epsilon=M^{-1}\), and keep the original regulator \(\delta_N\). Use the density \(\rho\), cumulative function \(X\), and parallelogram \(P_\epsilon\) of [the exact coarse construction](finite-beta-exact-coarse-contour-correction-34.md). Its vertices are
\[
0,\quad z_+=1+\epsilon/4+i\epsilon,\quad1,
\quad z_-=-\epsilon/4-i\epsilon.
\tag{1}
\]
For \(0\le s\le1\), define
\[
\rho_s(z)=(1-s)+s\rho(z),
\qquad X_s(z)=(1-s)z+sX(z).
\tag{2}
\]
Mass one and reflection are preserved:
\[
X_s(0)=0,\qquad X_s(1)=1,
\qquad X_s(1-z)=1-X_s(z).
\tag{3}
\]

The cone estimate from equation (29) of the coarse construction gives, on this same fixed parallelogram,
\[
\operatorname{Re}(e^{-i\pi/4}\rho_s(z))
\ge\frac{1-s}{\sqrt2}+\frac s3
+\frac{s\epsilon}{8}L_-(z)>0,
\qquad
L_-(z)=\max\{-\operatorname{Re}\log(2\sin\pi z),0\}.
\tag{4}
\]
Integrating along any segment in the convex domain proves that every \(X_s\) is injective, including its integrable endpoint limits. The boundary signs also persist by convexity. Equation (30) of that construction and \(\operatorname{Im}z_+=\epsilon\), \(\operatorname{Im}z_-=-\epsilon\) imply
\[
\operatorname{Im}(z_+\rho_s(z))\ge\epsilon/3,
\qquad
\operatorname{Im}(z_-\rho_s(z))\le-2\epsilon/3.
\tag{5}
\]
Reflection gives the signs on the other two sides. Thus \(X_s(\partial P_\epsilon)\) has an upper and a lower arc joining zero to one, and its interior contains \((0,1)\). The same injectivity and argument-principle argument supplies
\[
\boxed{
Y_s(t)=X_s^{-1}(t),\qquad 0\le t\le1,
\qquad Y_0(t)=t,\quad Y_1(t)=Y(t).
}
\tag{6}
\]
The inverse depends continuously on \((s,t)\), including the endpoints, and smoothly on \(s\) and analytically on the open target interval. No shrinking parallelogram or estimate dividing by \(s\) is needed at \(s=0\).

## Translated divisor guard

The reciprocal form of (4) gives
\[
\operatorname{Re}(e^{i\pi/4}Y_s'(t))
=\frac{\operatorname{Re}(e^{-i\pi/4}\rho_s(Y_s(t)))}
{|\rho_s(Y_s(t))|^2}>0.
\tag{7}
\]
Consequently the fixed real projection \(p(z)=\operatorname{Re}(e^{i\pi/4}z)\) increases strictly along \(Y_s\), from zero to \(1/\sqrt2\). Extend \(Y_s\) by \(Y_s(t+1)=Y_s(t)+1\), and form the folded contour
\[
\Phi_{M,s}(u)=\frac{p+Y_s(Mu-p)}M,
\qquad p=\lfloor Mu\rfloor,
\qquad \Phi_{M,s}(u+1)=\Phi_{M,s}(u)+1.
\tag{8}
\]
Its same projection is strictly increasing over a full period. If distinct mass parameters \(u,v\pmod1\) obeyed \(\Phi_{M,s}(u)-\Phi_{M,s}(v)\in\mathbb Z\), their projected difference would be an integer multiple of \(1/\sqrt2\). Strict increase between the endpoints excludes every such value. This proves noncollision with all integer translates, not only with the unshifted diagonal.

The quantitative estimate is uniform in \(s\). The coarse density normal form and (4) give
\[
|\rho_s(z)|\le C_M[1+s\epsilon L_-(z)],
\qquad
\operatorname{Re}(e^{-i\pi/4}\rho_s(z))
\ge c_M[1+s\epsilon L_-(z)].
\tag{9}
\]
Near an endpoint, integration yields
\(|X_s(z)|\asymp_M|z|[1+s\epsilon\log(1/|z|)]\), uniformly also at \(s=0\). Substitution into (7), followed by integration over a mass interval, gives the same logarithmic chord modulus as the [all-seam clearance proof](finite-beta-seam-clearance-optical-scale-35.md). In particular, for the fixed nondivisor phase catalog and circular mass-index distance \(m_{ij}\),
\[
\boxed{
\operatorname{dist}(\Phi_{M,s}(u_i)-\Phi_{M,s}(u_j),\mathbb Z)
\ge\frac{c_Mm_{ij}}{N(1+\log N)}
\quad (i\ne j, 0\le s\le1).
}
\tag{10}
\]
Using the sharper local logarithmic weight gives the corresponding refined version; the displayed bound suffices for the configuration path.

Choose the same global mass grid \(u_i\) and integer lift colors \(e_i\) as the coarse array, and set
\[
r_i(s)=\Phi_{M,s}(u_i)-e_i
-\frac1N\sum_j[\Phi_{M,s}(u_j)-e_j].
\tag{11}
\]
The trace is exactly zero. Integer colors and common recentering do not alter (10). Throughout the path, \(|\operatorname{Im}Y_s|\le\epsilon\), so the folded height remains at most \(M^{-2}\). Its pair differences stay in the same fixed protected complete-source strip used in the coarse construction. The full pair density is therefore holomorphic and nonzero on a neighborhood of the finite-rank path, with its original regulator and every source mode retained.

## Coherent logarithm and its scope

At \(s=0\), the centered positions in (11) are real and no pair difference is an integer. A sufficiently small positive rigid tilt \(r_i(0)\mapsto e^{i\eta}r_i(0)\), followed by \(\eta\downarrow0\), is also protected. It selects the established even boundary logarithm \(K_{\delta,+}\) at this real grid. Starting with those values, each pair logarithm has the unique continuous transport along (11), equivalently
\[
\log W_{\delta_N}(p^{r_i(s)-r_j(s)})
=K_{\delta_N,+}(r_i(0)-r_j(0))
+\int_0^s
\partial_q\log W_{\delta_N}(p^q)\big|_{q=r_i(v)-r_j(v)}
[r_i'(v)-r_j'(v)]\,dv.
\tag{12}
\]
Its exponential is exactly the original pair factor. This fixes a coarse finite-rank branch without inferring a phase from the limiting empirical density alone. Formula (12) is not a claim that the terminal logarithm equals an independently chosen pointwise principal logarithm; their difference may be an integer multiple of \(2\pi i\).

There are two separate later steps. A pairwise principal logarithm of the nonzero ratio between an optical pair factor and its coarse pair factor defines a legitimate local branch value at the optical array, but does not itself exhibit a configuration homotopy or a physical integration chain. Once that optical value is fixed, the small protected Newton segment transports it uniquely to the exact critical point; this local step is quantified in [the Morse-chain isotopy note](finite-beta-local-morse-chain-isotopy-43.md).

The path (11) alone makes no statement about all independently varying coordinates on a product contour, its connectors, or the original ordered real cycle. Those require pair-divisor control for every configuration on a middle-dimensional chain, together with its actual boundary. A protected path of centers and a coherent logarithm are useful local data, but do not determine a Lefschetz coefficient or prevent signed cancellation with complementary chains.
