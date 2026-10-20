# Linear rank cutoff for the complete Macdonald source

Date: 2026-10-20. The factorial-free source estimate in [ward-sublinear-tail-pairing.md, equation (18)](ward-sublinear-tail-pairing.md#joint-coefficient-norm), combined with the strict thermal-pressure estimate already used in [ward-macdonald-high-rank-source.md](ward-macdonald-high-rank-source.md), improves the high-rank cutoff from \(O_{\rm rad}(r\log(r+1))\) to \(O_{\rm rad}(r)\). The thermal factor remains exactly \((1-H)^{-r}Z(H)\); the new input's extra factor \((1-H)^{-2}\) is absorbed by using the two estimates in complementary thermal ranges. This extension inherits the cited inputs' awaiting-review status.

The notation \(\mathcal C_{N,\eta}\), \(\mathcal S_\eta\), \(R_\infty\), \(Z\), and the joint coefficient norm are those of the high-rank note. Here \(r=|\eta|\ge1\), \(\delta=1-H\), and \(0<Q,U<1\). All source and bath factors remain complete.

## Two source bounds

Use the fixed radii from [the high-rank note, equation (11)](ward-macdonald-high-rank-source.md#explicit-radius-choice):

$$
Q_1=\frac{1+Q}{2},\qquad
Q_2=\frac{1+Q_1}{2},\qquad
U_1=\frac{1+U}{2},
$$
$$
\tau=\max(Q/Q_1,U/U_1),\qquad
\sigma=\frac{1+\tau}{2},\qquad
\alpha=\frac{\tau}{\sigma}<1,
$$
$$
c=(1-Q_2)(1-U_1),\qquad
V=1-c,\qquad
Z_V(H)=(VH;H)_\infty^{-1}.
\tag{1}
$$

Apply the new factorial-free estimate at the fixed radii \((\sigma,Q_1,U_1)\). Since

$$
\left\|R_\infty^{-1}\right\|_{\sigma,Q_1,U_1}
=\frac1{(\sigma;Q_1)_\infty(\sigma U_1;U_1)_\infty}<\infty,
$$

division by the complete prefactor and extraction of the \(N\)-th rank coefficient give constants \(A_{\rm new}<\infty\), \(C\ge1\), independent of \(H,N,r,\eta\), such that

$$
\|\mathcal C_{N,\eta}\|_{H,Q_1,U_1}
\le A_{\rm new}\sigma^{-N}C^r
f^\eta\delta^{-r-2}Z(H).
\tag{2}
$$

The old retained-insertion estimate, equation (13) of the high-rank note, independently gives

$$
\|\mathcal C_{N,\eta}\|_{H,Q_1,U_1}
\le A_{\rm bath}\sigma^{-N}F_r
f^\eta\delta^{-3r}Z_V(H),
\qquad
F_r=(r!)^5r^r\le r^{6r}.
\tag{3}
$$

Both bounds concern the same complete native source and the same joint coefficient norm. The established pressure gap is

$$
\frac{Z_V(H)}{Z(H)}
\le e^c e^{-c/\delta}.
\tag{4}
$$

## Uniform thermal combination

Set

$$
a=\frac2c,\qquad
D=\max\left\{
16a^2C,\;
e^ca^2(5/e)^{10}
\right\}.
\tag{5}
$$

For \(t=\delta^{-1}\ge1\), the following elementary estimate holds uniformly in every integer \(r\ge1\):

$$
\boxed{
\min\left(C^rt^2,\ e^cF_rt^{2r}e^{-ct}\right)
\le D^r.
}
\tag{6}
$$

Indeed, if \(t\le ar^2\), then

$$
C^rt^2\le C^ra^2r^4
\le(16a^2C)^r,
$$

using \(a\ge1\) and \(r\le2^r\). If \(t\ge ar^2\), the function \(t^{2r}e^{-ct}\) is decreasing because \(ar^2\ge2r/c\). Consequently

$$
\begin{aligned}
e^cF_rt^{2r}e^{-ct}
&\le e^cr^{6r}(ar^2)^{2r}e^{-car^2}\\
&=e^c\left(a^2r^{10}e^{-2r}\right)^r\\
&\le\left(e^ca^2(5/e)^{10}\right)^r.
\end{aligned}
$$

The last step uses \(\sup_{x>0}x^{10}e^{-2x}=(5/e)^{10}\) and \(e^c\le e^{cr}\).

Let

$$
A=\max\left(A_{\rm new},A_{\rm bath},Z(Q_1)Z(U_1)\right).
$$

Taking the smaller of (2) and (3), and then applying (4)--(6), proves

$$
\boxed{
\|\mathcal C_{N,\eta}\|_{H,Q_1,U_1}
\le A\sigma^{-N}D^r f^\eta\delta^{-r}Z(H).
}
\tag{7}
$$

Thus the joint thermal coefficient conversion has introduced no permanent extra power of \(\delta^{-1}\). The source base \(D\) still depends on the fixed tangential radii at this stage.

## Linear cutoff and complete grand group

The stable trace and the joint defect valuation from the high-rank note give

$$
\|\mathcal S_\eta\|_{H,Q_1,U_1}
\le Z(Q_1)Z(U_1)p(r)f^\eta\delta^{-r},
$$
$$
\|\mathcal C_{N,\eta}-\mathcal S_\eta\|_{H,Q,U}
\le\tau^{N-r}
\|\mathcal C_{N,\eta}-\mathcal S_\eta\|_{H,Q_1,U_1},
\qquad N>r.
$$

Put \(M_r=D^r+p(r)\). Equation (7), together with \(\tau^N\le\alpha^N\) and \(Z(H)\ge1\), yields

$$
\|\mathcal C_{N,\eta}-\mathcal S_\eta\|_{H,Q,U}
\le A\tau^{-r}\alpha^NM_r
f^\eta\delta^{-r}Z(H).
\tag{8}
$$

Therefore the exact integer cutoff

$$
\boxed{
N_{\rm lin}(r;Q,U)=
\max\left\{
r+1,\;
\left\lceil
\frac{r\log(1/\tau)+\log\!\left(D^r+p(r)\right)}
{\log(1/\alpha)}
\right\rceil
\right\}
}
\tag{9}
$$

has the implication

$$
\boxed{
N\ge N_{\rm lin}
\quad\Longrightarrow\quad
\|\mathcal C_{N,\eta}\|_{H,Q,U}
\le A(p(r)+1)f^\eta\delta^{-r}Z(H).
}
\tag{10}
$$

The cutoff is independent of \(H\) and of the final grand radius \(\rho\). Since \(D\ge64\) and \(p(r)\le2^{r-1}\le D^r\),

$$
N_{\rm lin}
\le
\max\left\{
r+1,\;
\left\lceil
\frac{r\log(D/\tau)+\log2}{\log(\sigma/\tau)}
\right\rceil
\right\}
=O_{Q,U}(r).
\tag{11}
$$

For \(0\le\rho<1\), retain the full Ward prefactor and put
\(J(\rho,Q,U)=(-\rho;Q)_\infty(-\rho U;U)_\infty\). Summing the whole high-rank group gives

$$
\boxed{
\left\|
R_\infty\sum_{N\ge N_{\rm lin}}\xi^N\mathcal C_{N,\eta}
\right\|_{\rho,H,Q,U}
\le
\frac{\rho^{N_{\rm lin}}}{1-\rho}
J(\rho,Q,U)\,
A(p(r)+1)f^\eta\delta^{-r}Z(H).
}
\tag{12}
$$

The source factor is subexponential in \(r\), and \(p(r)+1\le2^r\) gives a universal exponential source base. Equation (12) reduces the remaining finite-rank range to \(N<N_{\rm lin}=O_{Q,U}(r)\). It does not give a universal source base for that lower group, or an all-rank universal character-tail estimate.
