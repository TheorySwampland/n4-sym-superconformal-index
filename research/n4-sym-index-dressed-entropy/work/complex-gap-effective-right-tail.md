# Effective exclusion on the entire right strip tail

Date: 2026-10-22. The actual marked \(\chi_2\) branch has no opposite-pair contact and no canonical bundle jump anywhere in

$$
\boxed{\operatorname{Re}w\geq8,\qquad
|\operatorname{Im}w|<\pi,\qquad
w=\Log\frac{m}{1-m}.}
\tag{1}
$$

This is an unbounded analytic tail exclusion, obtained from one certified initial point and explicit differential inequalities. It does not enlarge or repeat the earlier rectangle count. The proof also applies to the continued finite-lip germs at \(\operatorname{Im}w=\pm\pi\).

The exact marked reflection exchanges \(\chi_1\) and \(\chi_2\) and preserves the region (1). Hence both higher characters are excluded there. In particular the explicit collision collar

$$
\boxed{
0<|1-m|\leq\frac1{e^8+1},\qquad m\in\mathcal D,
}
\tag{2}
$$

contains no higher target, with no bound on the accessory parameter. Indeed \(|m|\geq1-|1-m|\) implies \(|m/(1-m)|\geq e^8\) in (2).

## Actual branch and certified seed

Use the exact [Schlesinger lift](complex-gap-schlesinger-strip-flow.md)

$$
a_w=mbu,\qquad b_w=(m-1)au,\qquad u_w=ab,\qquad
m=\frac1{1+e^{-w}},
\tag{3}
$$

with \(a^2=b^2+u^2\). The branch is fixed by the actual first lower negative-slit Sturm anchor. Put

$$
P=a+u,\qquad Q=a-u,\qquad \beta=\frac16.
\tag{4}
$$

The new [seed certificate](complex-gap-right-tail-seed.json), produced by [the fixed-point transfer script](complex_gap_right_tail_seed.py), proves at

$$
w_{\rm R}=8-i\pi
\tag{5}
$$

the strict rational inequalities

$$
\boxed{
|b+\beta|<\frac1{10000},\qquad
|P|<\frac1{20},\qquad
\frac35<|Q|<\frac23.
}
\tag{6}
$$

For reference, the certified magnitudes are approximately \(4.78155\,10^{-5}\), \(0.044972258\), and \(0.617310378\). Only the outward interval assertions (6) enter the proof.

This transfer starts from the [certified anchor enclosure](complex-gap-boundary-anchor-ball.json), keeps the initial point \(-L-i\pi\) as a ball, and follows

$$
-L-i\pi\longrightarrow-L-3i
\longrightarrow8-3i\longrightarrow8-i\pi.
\tag{7}
$$

It uses the frozen Picard–Cauchy Taylor engine from [the rectangle certificate](complex-gap-schlesinger-ball-count.md), with 512-bit Arb arithmetic and degree \(80\). There are \(706\) validated steps. The largest final coordinate radius is less than \(5.730\,10^{-47}\). No rectangle loop or search grid is run.

## Uniform coefficient bound

For \(w=x+iy\), \(x\geq8\), set \(\eta=m-1\). Since \(e^8>2901\),

$$
|\eta|
=\left|\frac{-e^{-w}}{1+e^{-w}}\right|
\leq\frac{e^{-x}}{1-e^{-x}}
\leq\delta e^{-(x-8)},\qquad
\delta=\frac1{2900}.
\tag{8}
$$

The equations for \(P,Q,b\) are exactly

$$
\begin{aligned}
P_w&=bP+\frac{\eta b}{2}(P-Q),\\
Q_w&=-bQ+\frac{\eta b}{2}(P-Q),\\
b_w&=\frac{\eta}{4}(P^2-Q^2).
\end{aligned}
\tag{9}
$$

Their coefficients have no pole in the closed half-strip \(x\geq8\), \(|y|\leq\pi\).

## Vertical initialization of the whole edge

Starting from (5), write \(w=8+i(-\pi+s)\), \(0\leq s\leq2\pi<44/7\). Bootstrap

$$
|b+\beta|\leq\epsilon_{\rm v}:=\frac1{1000},
\qquad
M:=\max(|P|,|Q|)\leq\frac7{10}.
\tag{10}
$$

Then \(|b|<17/100\), \(|\operatorname{Im}b|\leq\epsilon_{\rm v}\), and the upper right derivative of \(M\) satisfies

$$
D^+M\leq
\left(\epsilon_{\rm v}+\frac{17}{100}\delta\right)M.
\tag{11}
$$

The real part of \(ib\) or \(-ib\), rather than \(|b|\), controls the diagonal terms on this vertical path. Since

$$
\left(\frac1{1000}+\frac{17}{290000}\right)\frac{44}{7}<\frac1{100},
\qquad e^{1/100}<\frac{100}{99},
$$

the initial bound \(M<2/3\) gives

$$
M<\frac{200}{297}<\frac7{10}.
\tag{12}
$$

Moreover, (9) gives

$$
|b(s)+\beta|
<
\frac1{10000}
+\frac{\delta}{2}\left(\frac7{10}\right)^2\frac{44}{7}
<\frac1{1000}.
\tag{13}
$$

Both bootstrap inequalities improve strictly, so they hold on the entire vertical edge.

The separate component estimates are

$$
|P(s)|
<
\frac{100}{99}
\left(
\frac1{20}
+\frac{17}{100}\delta\frac7{10}\frac{44}{7}
\right)
<\frac{51}{1000},
\tag{14}
$$

and

$$
|Q(s)|
>
\frac{99}{100}\frac35
-\frac{17}{100}\delta\frac7{10}\frac{44}{7}
>\frac{59}{100}.
\tag{15}
$$

Here (15) follows from \(D^-|Q|\geq-\epsilon_{\rm v}|Q|-(17/100)\delta M\); its positive lower comparison also prevents a zero of \(Q\). Thus every point of the full edge \(x=8\), \(-\pi\leq y\leq\pi\), satisfies

$$
\boxed{
|b+\beta|<\frac1{1000},\qquad
\frac{59}{100}<|Q|<\frac7{10},\qquad
\left|\frac P Q\right|<\frac1{10}.
}
\tag{16}
$$

## Horizontal invariant disk

Fix any \(y\in[-\pi,\pi]\), set \(t=x-8\geq0\), and write \(z=P/Q\). As long as \(Q\ne0\), (9) becomes

$$
\begin{aligned}
z_x&=2bz-\frac{\eta b}{2}(z-1)^2,\\
\frac{Q_x}{Q}&=-b+\frac{\eta b}{2}(z-1),\\
b_x&=\frac{\eta Q^2}{4}(z^2-1).
\end{aligned}
\tag{17}
$$

Bootstrap

$$
|z|\leq r_*:=\frac1{10},
\qquad
|b+\beta|\leq\epsilon_{\rm h}:=\frac1{500}.
\tag{18}
$$

Again \(|b|<17/100\). On \(|z|=r_*\), the outward radial derivative satisfies

$$
D^+|z|
\leq
-2\left(\frac16-\frac1{500}\right)\frac1{10}
+\delta\frac{17}{100}\frac{(11/10)^2}{2}
<0.
\tag{19}
$$

Thus the disk \(|z|\leq1/10\) is strictly invariant while the second bootstrap condition holds.

The logarithmic growth rate of \(Q\) obeys

$$
\frac4{25}
<
\operatorname{Re}\frac{Q_x}{Q}
<
\frac{17}{100}.
\tag{20}
$$

Indeed its lower and upper bounds are
\(\beta-\epsilon_{\rm h}-\delta(17/100)(11/10)/2\) and
\(\beta+\epsilon_{\rm h}+\delta(17/100)(11/10)/2\), respectively. Consequently

$$
\frac{59}{100}e^{4t/25}
<|Q(8+t+iy)|
<\frac7{10}e^{17t/100}.
\tag{21}
$$

The total variation of \(b\) is now bounded over the entire infinite ray:

$$
\begin{aligned}
|b(8+t+iy)-b(8+iy)|
&\leq
\frac{\delta}{4}\left(\frac7{10}\right)^2
\left(1+\frac1{100}\right)
\int_0^\infty e^{-(1-34/100)s}\,ds\\
&=
\frac{\delta(49/100)(101/100)}{4(66/100)}
<\frac1{10000}.
\end{aligned}
\tag{22}
$$

Hence \(|b+\beta|<11/10000<1/500\), a strict improvement of (18). The invariant disk and both growth bounds therefore hold for every \(t\geq0\).

No finite continuation endpoint is lost in this argument. The scalar linear equation for \(Q\) has bounded coefficients on every finite ray segment and preserves \(Q\ne0\); the bounds on \(Q,z,b\) keep \(P,Q,b\), and hence \(a,b,u\), finite there. The analytic polynomial system consequently extends through every finite point of the half-strip.

## Contact and bundle consequence

Since \(u=(P-Q)/2=Q(z-1)/2\), equations (18) and (21) give the explicit global lower bound

$$
\boxed{
|u(x+iy)|
>\frac{531}{2000}
\exp\left(\frac4{25}(x-8)\right),
\qquad x\geq8,\quad |y|\leq\pi.
}
\tag{23}
$$

Thus \(u\) has no zero in this region. The [contact-divisor theorem](complex-gap-tau-contact-count.md) identifies its ordinary zeros with actual opposite-pair contacts. Also \(\Sigma=a^2-mu^2\) stays finite at every finite point, whereas a canonical bundle jump would produce a simple pole of \(\Sigma\). Hence no bundle jump occurs either. This proves (1) and the collision collar (2).

## Reproduction and remaining region

The single seed certificate can be reproduced from the repository root by

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/complex_gap_right_tail_seed.py
~~~

The script pins python-flint 0.9.0, consumes the frozen rigorous anchor, imports the frozen Taylor engine, and asserts exactly (6) before writing a successful result. All infinite-tail estimates (8)–(23) are analytic inequalities; no extrapolated numerical trajectory is used.

This theorem removes the full right strip tail. Combining it with a left-tail theorem and the fixed rectangle count still leaves the finite-width boundary bands near \(\operatorname{Im}w=\pm\pi\). Their control, including the infinite-modulus point at \(w=\pm i\pi\), is a separate remaining task.
