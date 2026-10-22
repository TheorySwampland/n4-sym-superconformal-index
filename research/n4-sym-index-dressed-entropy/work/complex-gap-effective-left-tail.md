# Explicit exclusion on the full left strip tail

Date: 2026-10-22. The actual marked \(\chi_2\) branch has no opposite-pair contact on

$$
\boxed{\operatorname{Re}w\le-8,\qquad -\pi<\operatorname{Im}w\le\pi,\qquad
w=\Log\frac{m}{1-m}.}
\tag{1}
$$

It has no canonical bundle jump on the corresponding closed strip tail, including both boundary lips. Contacts on the lower lip are allowed and include the known accumulating Sturm sequence. Reflection gives the interior exclusion for \(\chi_1\) as well.

This is an explicit estimate for the actual anchored branch, independent of a large-accessory cutoff. It uses the exact spinor flow, the proved real negative-axis continuation, and elementary rational inequalities. No new ODE integration or contour count is used.

## Actual branch and boundary size

Use the [marked strip lift](complex-gap-schlesinger-strip-flow.md)

$$
a_w=mbu,\qquad b_w=(m-1)au,\qquad u_w=ab,
\qquad m=(1+e^{-w})^{-1},\qquad a^2=b^2+u^2,
\tag{2}
$$
$$
\Sigma=a^2-mu^2.
\tag{3}
$$

The initial condition is the actual first lower negative-lip Sturm anchor. By [negative-axis control](complex-gap-negative-axis-spinor-control.md), this branch continues along \(w=x-i\pi\), \(x<0\), with no canonical jump and with \(a>0\), \(b,u\in\mathbb R\). Write there

$$
b=a\cos\theta,\qquad u=a\sin\theta.
$$

Equation (2) gives

$$
\left|\frac d{dx}\frac1a\right|
=|m\cos\theta\sin\theta|
\le\frac{|m|}{2},
\qquad m=-\frac{e^x}{1-e^x}.
\tag{4}
$$

The [boundary Sturm sequence](complex-gap-negative-modulus-boundary-spectrum.md) lies on this same marked continuation. At its points \(x_n\to-\infty\),

$$
a(x_n)=\sqrt{r(\mu_n)}\longrightarrow
\gamma:=\frac{\operatorname{arsinh}(1/2)}\pi.
$$

Integrate (4) from \(x_n\) to a fixed \(x<0\), and let \(n\to\infty\). Since the majorant is integrable, this proves

$$
\boxed{
\left|\frac1{a(x-i\pi)}-\frac1\gamma\right|
\le-\frac12\log(1-e^x).}
\tag{5}
$$

For \(x\le-8\), use the elementary inequalities

$$
e^8>2901,\qquad
\frac{153}{1000}<\gamma<\frac{383}{2500},\qquad
2\pi<\frac{44}{7}.
\tag{6}
$$

In particular,

$$
\delta_x:=\frac{e^x}{1-e^x}<\frac1{2900},\qquad
-\log(1-e^x)\le\delta_x.
\tag{7}
$$

Combining (5)–(7) gives the convenient rational boundary bracket

$$
\boxed{\frac{19}{125}<a_0:=a(x-i\pi)<\frac{77}{500}.}
\tag{8}
$$

For completeness, (6) needs no floating assumption. The partial sum \(\sum_{j=0}^{21}8^j/j!\) exceeds \(2901\). The classical bounds \(333/106<\pi<22/7\), together with
\(0.4812<\operatorname{arsinh}(1/2)<0.48122\), imply the displayed \(\gamma\) bounds. The last interval follows from the positive Taylor series for \(\sinh\): at \(0.4812\), retain through degree eleven and bound the tail by its first term divided by \(1-0.4812^2/(14\cdot15)\); at \(0.48122\), the partial sum through degree nine already exceeds \(1/2\). All comparisons are rational.

## Uniform vertical continuation

Fix \(x\le-8\), and continue from \(w_0=x-i\pi\) along

$$
w=w_0+is,\qquad 0\le s\le2\pi.
$$

On the entire vertical segment,

$$
|m(w)|\le\delta:=\frac1{2900},\qquad
|m(w)-1|\le1+\delta.
\tag{9}
$$

Let \(M(s)=\max(|a|,|b|,|u|)\). Initially \(M(0)=a_0< A:=77/500\), because the initial spinors are real and satisfy the quadratic constraint. The upper right derivative of the maximum obeys

$$
D^+M\le(1+\delta)M^2.
$$

Hence, as long as the solution exists,

$$
M(s)\le B(s):=\frac{A}{1-(1+\delta)As}.
\tag{10}
$$

The denominator remains positive for \(s\le2\pi<44/7\). Direct rational evaluation gives

$$
B(44/7)=\frac{55825}{11479}<5.
\tag{11}
$$

Thus the solution stays bounded and the analytic ODE continuation reaches the whole closed vertical segment. In particular it cannot meet a canonical bundle jump: such a jump would be a pole of \(\Sigma\), whereas (3), (9), and (10) keep \(\Sigma\) bounded.

The first equation in (2) also gives a sharper estimate for the distinguished spinor:

$$
|a(s)-a_0|
\le\delta\int_0^s B(v)^2\,dv
=\frac{\delta}{1+\delta}\bigl(B(s)-A\bigr)
<\frac1{580}.
\tag{12}
$$

Consequently

$$
\boxed{\operatorname{Re}a>\frac{19}{125}-\frac1{580}>
\frac3{20},\qquad |a|>\frac3{20},\qquad |u|<5.}
\tag{13}
$$

These bounds hold uniformly in \(x\le-8\) and in the full vertical range. They also remove the possible \(a=0\) obstruction to the projective ratio used next.

## Strict projective contraction

Set

$$
z=b+iu,\qquad \widetilde z=b-iu.
$$

Their product is \(z\widetilde z=a^2\), which is nonzero by (13). The exact flow gives

$$
\frac d{dw}\log\frac z{\widetilde z}=2i\frac\Sigma a,
\qquad
\frac d{ds}\log\left|\frac z{\widetilde z}\right|
=-2\operatorname{Re}\frac\Sigma a.
\tag{14}
$$

Equations (3), (9), and (13) imply

$$
\boxed{
\operatorname{Re}\frac\Sigma a
\ge\operatorname{Re}a-\frac{|m|\,|u|^2}{|a|}
>\frac3{20}-\frac{25}{2900(3/20)}
=\frac{161}{1740}>0.}
\tag{15}
$$

At the starting point \(b,u\) are real, so \(|z/\widetilde z|=1\). Integration of (14) therefore gives the explicit contraction

$$
\boxed{
\left|\frac{b+iu}{b-iu}\right|
\le \exp\left(-\frac{161}{870}s\right)<1,
\qquad 0<s\le2\pi.}
\tag{16}
$$

A contact would have \(u=0\), hence ratio one, contradicting (16). This proves (1). The sign bound in (15) is confined to the left tail; it makes no global positivity claim near the center of the strip, where the retained numerical data show that such a claim is false.

## Explicit modulus collar and remaining region

If

$$
0<|m|\le\frac1{e^8+1},
$$

then \(|m/(1-m)|\le e^{-8}\). Thus (1) and marked reflection give an explicit all-accessory exclusion of both higher characters in this interior zero-modulus collar.

Together with [the full right-tail exclusion](complex-gap-effective-right-tail.md) and [the certified rectangle](complex-gap-schlesinger-ball-count.md), the theorem leaves possible principal contacts only in

$$
\boxed{
-8<\operatorname{Re}w<8,\qquad
3.05<|\operatorname{Im}w|<\pi.}
\tag{17}
$$

The boundary points \(w=\pm i\pi\) correspond to \(m=\infty\); their neighborhoods remain part of this explicit unresolved region. No global exclusion of these two finite-width bands is asserted here.
