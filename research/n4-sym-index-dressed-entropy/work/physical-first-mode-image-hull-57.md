# Physical first mode image hull

At fixed physical \(p\)-phase and total chiral phase, the complete complex first-mode image is a real-affine image of the filled three-cusped deltoid. Its convex hull is exactly the triangle formed by three equal-phase configurations. Consequently every linear support bound, and every convex objective on the image, reduces to these three values. The full physical image also stays a uniformly positive distance from the real ray \([1,\infty)\). These are image constraints; they do not establish a pressure bound for the exceptional-region index.

## Physical parameter

Throughout, let

\[
1\le c\le\frac{13}{10},\qquad
X=e^{-c},\quad P=e^{-c/17},\quad Q=e^{-50c/17},\quad R=X^3=PQ,
\]

\[
x_j=Xe^{i\beta_j},\qquad z=x_1x_2x_3=Re^{i\sigma},\qquad
p=Pe^{i\alpha},\qquad q=z/p,
\]

\[
A=\prod_{j=1}^3(1-x_j),\qquad D=(1-p)(1-q),\qquad f_1=1-A/D.
\tag{1}
\]

All four original phases remain independent, with the phase of \(q\) determined by (1). In this note a fixed-product fiber means that \((\alpha,\sigma)\) are fixed while the three chiral phases range subject to their sum \(\sigma\) modulo \(2\pi\). The denominator \(D\) is then fixed and nonzero.

Choose any cube root \(v=e^{i\sigma/3}\), and write

\[
x_j=Xv u_j,\qquad |u_j|=1,\qquad u_1u_2u_3=1,\qquad
S=u_1+u_2+u_3.
\]

The exact numerator is the real-affine function

\[
A=A_0-XvS+X^2v^2\overline S,\qquad
A_0=1-Re^{i\sigma}.
\tag{2}
\]

The real determinant of the linear part is \(X^2(1-X^2)>0\), so (2) is invertible.

## Exact convex hull and positive decomposition

Put \(\omega=e^{2\pi i/3}\). The trace \(S\) belongs to the triangle

\[
T=\operatorname{conv}\{3,3\omega,3\omega^2\}.
\tag{3}
\]

Indeed, for \(k=0,1,2\), set \(w_j=\omega^{-k}u_j\). Their product is still one, and

\[
3+2\operatorname{Re}(\omega^{-k}S)
=|1+w_1+\overline w_2|^2\ge0.
\tag{4}
\]

These are exactly the three half-plane inequalities defining \(T\). More explicitly,

\[
\lambda_k=\frac13+\frac29\operatorname{Re}(\omega^{-k}S)
=\frac19|1+\omega^{-k}u_1+\omega^k\overline u_2|^2,
\]

\[
\lambda_k\ge0,\qquad \sum_{k=0}^2\lambda_k=1,\qquad
S=\sum_{k=0}^2\lambda_k\,3\omega^k.
\tag{5}
\]

Each vertex is attained, by \(u_1=u_2=u_3=\omega^k\). Therefore (3) is the exact convex hull of the full trace image.

Applying (2), define the three physical equal-phase values

\[
A_k=(1-Xv\omega^k)^3,\qquad f^{(k)}=1-A_k/D,\qquad k=0,1,2.
\]

Then every point on the full fixed-product fiber satisfies the exact positive decomposition

\[
\boxed{\quad A=\sum_{k=0}^2\lambda_k A_k,\qquad
f_1=\sum_{k=0}^2\lambda_k f^{(k)}.\quad}
\tag{6}
\]

In particular,

\[
\operatorname{conv}\{f_1:\text{fixed }(\alpha,\sigma)\}
=\operatorname{conv}\{f^{(0)},f^{(1)},f^{(2)}\}.
\tag{7}
\]

For any direction \(\theta\), the exact support formula is

\[
\max_{\sum\beta_j=\sigma}\operatorname{Re}(e^{-i\theta}f_1)
=\max_{k=0,1,2}\operatorname{Re}(e^{-i\theta}f^{(k)}).
\tag{8}
\]

More generally, if \(J:\mathbb C\to\mathbb R\) is convex on a set containing this triangle, Jensen's inequality gives

\[
J(f_1)\le\sum_k\lambda_kJ(f^{(k)})
\le\max_kJ(f^{(k)}).
\tag{9}
\]

Equality of the maximum follows because every vertex is itself physical. Examples include \(|f_1-b|\), \(|f_1-b|^2\), and every real linear functional. After maximizing also over \((\alpha,\sigma)\), the convex hull of the complete four-phase image is exactly the convex hull of the equal-flavor two-phase image

\[
x_1=x_2=x_3=Xe^{i\beta},\qquad p=Pe^{i\alpha},
\qquad q=X^3e^{3i\beta}/p.
\tag{10}
\]

A change of cube-root branch permutes the three vertices and their weights. It changes none of these statements.

## Exact image and boundary

The complete trace image, before taking its convex hull, is

\[
\mathcal D=\{S\in\mathbb C:\Delta(S)\le0\},\qquad
\Delta(S)=|S|^4-8\operatorname{Re}(S^3)+18|S|^2-27.
\tag{11}
\]

For the forward inclusion, the polynomial with roots \(u_j\) is

\[
P_S(t)=t^3-St^2+\overline S\,t-1.
\]

Its discriminant is

\[
\Delta(S)=\prod_{i<j}(u_i-u_j)^2
=-\prod_{i<j}|u_i-u_j|^2\le0.
\tag{12}
\]

The last equality uses \(\prod_j u_j=1\). For the converse, along \(S=re^{i\vartheta}\),

\[
\frac{\partial\Delta}{\partial r}
=4r\left[(r-3\cos3\vartheta)^2+9\sin^2 3\vartheta\right]\ge0.
\tag{13}
\]

The polynomial starts at \(-27\), tends to \(+\infty\), and is strictly increasing except at isolated radii. Thus \(\Delta<0\) is a connected region containing zero, with each radial segment from zero contained in it. The polynomial \(P_0\) has three distinct unit roots. Along a path in \(\Delta<0\), its roots remain simple. The self-inversive identity

\[
t^3\overline{P_S(1/\overline t)}=-P_S(t)
\]

pairs every root with its reciprocal conjugate. A simple unit root cannot leave the unit circle without meeting another root, which would force \(\Delta=0\). Hence all three roots stay on the unit circle throughout \(\Delta<0\); its boundary follows by continuity. Their product is one, proving (11).

Every boundary point has a repeated unit root, so the exact boundary is

\[
S(\theta)=2e^{i\theta}+e^{-2i\theta}.
\tag{14}
\]

Under (2) and (1), it becomes

\[
\boxed{\quad
f_{\partial}(\theta)
=1-\frac{(1-Xv e^{i\theta})^2(1-Xv e^{-2i\theta})}{D},
\qquad 0\le\theta<2\pi.
\quad}
\tag{15}
\]

Thus the actual boundary corresponds to two equal chiral phases. The three equal-phase values are its cusps, not the entire boundary.

There is also an explicit quartic membership test for any proposed complex value \(f\). Set

\[
b=\frac{A_0-(1-f)D}{Xv},\qquad
S_f=\frac{b+Xv\overline b}{1-X^2}.
\tag{16}
\]

Then

\[
\boxed{\quad f\text{ belongs to the physical fixed-product image}
\iff \Delta(S_f)\le0.\quad}
\tag{17}
\]

This retains both real and imaginary parts of \(f\) exactly. Since the deltoid is not its convex hull, (17) is stronger than the support constraints (8).

A continuous subharmonic function on a neighborhood of the closed image attains its maximum on (15). This gives a two-equal-phase boundary reduction when those hypotheses hold. It gives no three-equal-phase reduction without an additional condition such as convexity.

## Uniform sector and separation from the unstable real ray

For \(0<r<1\), the disk geometry of \(1-re^{it}\) gives

\[
|\arg(1-re^{it})|\le\arcsin r.
\]

Consequently the physical ratio in (1) obeys

\[
|\arg(1-f_1)|\le\Theta(c),\qquad
\Theta(c)=3\arcsin X+\arcsin P+\arcsin Q<\pi.
\tag{18}
\]

Here \(X<3/8<\sin(\pi/8)\) and \(Q<1/16<\sin(\pi/8)\), so \(3\arcsin X+\arcsin Q<\pi/2\); also \(\arcsin P<\pi/2\). The bound on \(Q\) follows, for example, from

\[
e^{25/17}>1+\frac{25}{17}+\frac12\left(\frac{25}{17}\right)^2
+\frac16\left(\frac{25}{17}\right)^3>4.
\]

The sum of the factor arguments therefore stays strictly between \(-\pi\) and \(\pi\), and is the principal argument in (18). No independent choice of the \(q\)-phase is used.

Put

\[
\delta(c)=\pi-\Theta(c)>0,\qquad
m(c)=\frac{(1-X)^3}{(1+P)(1+Q)}.
\]

One has \(|1-f_1|\ge m(c)\). If \(\operatorname{Re}(1-f_1)\le0\), the sector bound gives \(|\operatorname{Im}(1-f_1)|\ge m(c)\sin\delta(c)\); if its real part is nonnegative, its distance to the nonpositive real ray is at least \(m(c)\). Thus

\[
\boxed{\quad
\operatorname{dist}(f_1,[1,\infty))
\ge m(c)\sin\delta(c)>0.
\quad}
\tag{19}
\]

In this scale interval \(\pi/2<\Theta(c)<\pi\). For example \(P\ge e^{-13/170}>157/170>\sqrt3/2\) and \(X>1/4\) already imply \(\Theta(c)>\pi/2\). Hence both \(m(c)\) and \(\sin\delta(c)\) increase with \(c\), and the value at \(c=1\) is a uniform positive lower bound in (19).

In particular, physical \(f_1\) never lies on the real ray \([1,\infty)\). On the exceptional set \(\operatorname{Re}f_1>1\), (18) also gives

\[
|\operatorname{Im}f_1|
\ge\tan\delta(c)\,(\operatorname{Re}f_1-1).
\tag{20}
\]

The exceptional image therefore has separated upper and lower parts, exchanged by conjugating all physical phases.

## Scope

The identities (6), (15), and (17) describe the numerator and first-mode image with every physical phase retained. Formula (9) applies to convex objectives on the containing triangle. It does not justify replacing a nonconvex real part of a formal saddle action by its three vertex values, nor does it identify a contributing saddle of the original index. The sector separation alone supplies no bound on the actual signed exceptional-region integral or its \(L^2\) growth rate.
