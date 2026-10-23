# Continued full-bath diagnostic on the one-nome GWW cut

Date: 2026-10-23. Batch 31. Direct evaluation of the complete continued pair kernel changes the proposed first-mode GWW reference action from \(0.81260\ldots\) to approximately \(-0.02827\) in real part. The omitted-mode force on that reference cut is large. Thus the complete bath cannot presently be treated as a small perturbation of this particular GWW saddle.

This is a diagnostic of a reference density, not a certified full saddle or an upper bound on the index. A stationary density of the complete kernel may move away from the GWW family. The calculation supplies neither a contributing cycle nor a noncancellation argument.

## Physical parameter and reference density

Use the one-nome candidate

\[
\vartheta=1.3,\qquad L=50,\qquad
\epsilon=\frac{3\vartheta}{L+1},\qquad
t=\frac{\pi/2+2\pi}{3\vartheta},
\]
\[
p=e^{-\epsilon(1+it)},\qquad q=p^{50},\qquad
\xi=i e^{-\vartheta},\qquad pq=\xi^3.
\tag{1}
\]

Numerically,

\[
p=0.915416888492259-0.142098985844931i,\qquad
q=0.003351691268260-0.021591954184147i.
\]

The full letter coefficients are

\[
f_m=1-\frac{(1-\xi^m)^3}{(1-p^m)(1-q^m)}.
\tag{2}
\]

The first-mode double-trace reference uses

\[
f_1=2.885777491936454+6.485674099511635i,
\qquad
g=\frac{f_1+\sqrt{f_1^2-f_1}}2
=2.632665413037598+6.494156334063968i.
\tag{3}
\]

For the convention in which the single-trace source is \(Ng(z+z^{-1})\), its positive-density GWW cut has the explicit parameterization

\[
\theta(s)=2\arcsin\!\left(\frac{s}{\sqrt{2g}}\right),
\qquad
z(s)=e^{i\theta(s)},\qquad -1\le s\le1,
\]
\[
d\mu(s)=\frac2\pi\sqrt{1-s^2}\,ds.
\tag{4}
\]

The branch is continued from positive large \(g\). Its endpoint and first moment are

\[
\theta(1)=0.441561996939847-0.304726722994719i,
\]
\[
\mu_1=\int z(s)\,d\mu(s)
=1-\frac1{4g}
=0.986596753118314+0.033062606513788i.
\tag{5}
\]

In particular the logarithmic radial span is \(0.609453445989439\ldots\). It exceeds the original Fourier annulus width \(\epsilon=0.076470588235294\ldots\). Since \(f_m\sim-p^m\), the original Fourier bath cannot be evaluated on this cut.

The first-mode reference action is

\[
\mathcal S_1
=-\frac{g^2}{f_1}+2g-\frac12\log(2g)-\frac34,
\qquad
\operatorname{Re}\mathcal S_1=0.812601639340873.
\tag{6}
\]

The stationary relation \(g=f_1\mu_1\) makes (6) equal to the Haar logarithmic energy plus \(f_1\mu_1^2\).

## Complete continued kernel

For a pair ratio \(x=e^{iy}\), write the Haar pair as
\(H(x)=(1-x)(1-x^{-1})\). The exact vector reflection identity and \(pq=\xi^3\) give

\[
\boxed{
\frac{W(x)}{H(x)}
=
\prod_{n\ge1}(1-p^nx)(1-p^n/x)(1-q^nx)(1-q^n/x)
\prod_{a,b\ge0}
\left[
\frac{(1-\xi^2p^aq^bx)(1-\xi^2p^aq^b/x)}
{(1-\xi p^aq^bx)(1-\xi p^aq^b/x)}
\right]^3.
}
\tag{7}
\]

The theta factors are evaluated through this continued product. No continuation of the divergent Fourier series is used. The chiral products are absolutely convergent on the full reference pair set: \(|\xi|e^{0.609454}<0.502\), and the first chiral-pole radial cost is \(1.3\). The vector zeros are retained in (7), rather than removed or replaced by a Gaussian approximation.

Let \(\mathcal L(y)\) denote the logarithm of (7), with the factors grouped as displayed. Its real part is unambiguous:

\[
\operatorname{Re}\mathcal L(y)=\log|W(e^{iy})/H(e^{iy})|.
\]

The correction to (6) is

\[
\Delta\mathcal S
=\frac12\iint
\left[\mathcal L(\theta(s)-\theta(r))
-f_1\left(\frac{z(s)}{z(r)}+\frac{z(r)}{z(s)}\right)\right]
d\mu(s)d\mu(r).
\tag{8}
\]

Only its real part is used as an action diagnostic. Taking principal logarithms factor by factor does not fix the full homotopy branch of its imaginary part.

The regular full-bath force residual on the reference cut is branch independent:

\[
\mathcal R(s)
=\int
\left[\mathcal L'(\theta(s)-\theta(r))
-if_1\left(\frac{z(s)}{z(r)}-\frac{z(r)}{z(s)}\right)\right]d\mu(r).
\tag{9}
\]

The Haar force plus the first-mode force vanishes at the GWW reference. Thus (9) is precisely the force still to be canceled by a deformation of that density. Differentiating every product factor gives rational functions, so the calculation never differentiates a discontinuous numerical logarithm.

## Numerical evaluation

The [script](one-nome-gww-full-bath-31.py) and [saved data](one-nome-gww-full-bath-31.json) use Gauss–Chebyshev quadrature for the semicircle measure in (4). The product retains \(p\)-powers through \(600\) and \(q\)-powers through \(12\). Elementary geometric estimates on the omitted factors and their first derivatives are below \(10^{-15}\) at these parameter magnitudes; quadrature and floating-point error remain unvalidated. No interval certificate is claimed.

| Quadrature order | \(\operatorname{Re}\Delta\mathcal S\) | \(\operatorname{Re}(\mathcal S_1+\Delta\mathcal S)\) | \(\|\mathcal R\|_{L^2(\mu)}\) |
|---:|---:|---:|---:|
| 24 | \(-0.8386575115\) | \(-0.0260558722\) | \(13.06087066\) |
| 48 | \(-0.8410085641\) | \(-0.0284069247\) | \(13.15235479\) |
| 96 | \(-0.8408719879\) | \(-0.0282703486\) | \(13.13879133\) |
| 160 | \(-0.8408710416\) | \(-0.0282694023\) | \(13.13855620\) |

At order \(160\), the full regular-bath action receives the separate real contributions

\[
\begin{array}{c|r}
p\text{-vector factor}&-2.9472008316\\
q\text{-vector factor}&-0.0040462498\\
\text{complete chiral factor}&4.4930414528
\end{array}
\tag{10}
\]

before subtracting the first-mode term in (8). The residual force has maximum \(23.4243170\ldots\), whereas the maximum reference source force \(|2g\sin\theta|\) is \(7.3934189\ldots\). These values do not support an immediate small-bath implicit-function argument.

The nearest sampled \(p\)-vector divisor has logarithmic distance about \(0.023\). This is a grid diagnostic, not a continuous pole- or zero-clearance certificate. The imaginary part of the principal-product-log action varies with quadrature because some logarithms cross their branch cuts; it is deliberately not interpreted as a signed saddle phase.

Reproduction:

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/one-nome-gww-full-bath-31.py
~~~

## What the available matrix theorem does and does not supply

Borot, Guionnet, and Kozlowski prove asymptotic expansions for real analytic mean-field Coulomb gases with analytic many-body interactions under their equilibrium assumptions. Their Section 8.2 also permits complex perturbations of order \(1/N\), including analytic linear-statistic insertions. They explicitly state that applying the theory to an order-one complex leading interaction needs a further generalization. Thus it does not directly validate this complex full-bath saddle. [Primary paper](https://arxiv.org/html/1312.6664#S8.SS2).

The complex-GWW discussion of Copetti, Grassi, Komargodski, and Tizzano provides a useful instanton diagnostic for the reference model, but explicitly does not prove that all competing double-trace saddles have been accounted for. Here that reference instanton action has positive real part \(5.51070\ldots\); this does not control the large residual (9) of the complete physical kernel. [Primary paper, Section 3](https://arxiv.org/abs/2008.04950).

The present calculation therefore changes the next question. One must construct a stationary density for the continued full kernel and establish its cycle contribution. The positive first-mode pressure alone does not survive evaluation of the complete bath on its reference cut.

## Projected shape iteration

A subsequent [projected Newton diagnostic](one-nome-gww-projected-newton-31.py), with [saved output](one-nome-gww-projected-newton-31.json), varies only the complex GWW shape parameter. It uses quadrature order \(48\) and product cutoffs \(400,8\). Over eight recorded points, the parameter moves from \(2.6327+6.4942i\) to \(53.4537+83.9565i\). The projected derivative falls from \(0.25186\) to \(0.00411\), but the complete force residual remains \(11.91\), and the real full action falls to \(-0.96202\). Thus smallness of the projected derivative does not establish a stationary full density. This iteration supplies neither a saddle certificate nor evidence of a positive full action on that shape family.
