# Complete signed standard character near the column

Date: 2026-10-20. The complete Hall character for the unbounded family \(\mu=(2,1^{d-2})\), \(d\ge2\), obeys

$$
\boxed{
\|X_{(2,1^{d-2})}(\xi;0,u)\|_{\rho,U}
\le C_{\rho,U}\,p(d),
\qquad 0\le\rho,U<1.
}
\tag{1}
$$

The norm is the joint absolute Taylor coefficient norm in \((\xi,u)\). Thus this family has tail base one, with a bound stronger than \(C_{\rho,U}p(d)\dim(2,1^{d-2})\). The proof retains the complete grand factor and all Hall degrees. It differentiates the exact column source once and then telescopes the resulting native Macdonald Pieri coefficient before taking its norm. The auxiliary partition has only \(O(\sqrt n)\) distinct row lengths at size \(n\); summing its full thermal weight costs \(\exp[O_U(\log^2(1/(1-Y)))]\), below the column partition pressure. These are new deductions awaiting review.

## Complete source derivative

Use the complete source identity from [the affine source note](ward-hall-affine-source-domain.md), with virtual alphabet

$$
A=x-v,\qquad A_m=x^m-v^m,
$$

and write

$$
\begin{aligned}
F(x,v)
&=\operatorname{Tr}\bigl(\Psi_{x-v}\mathsf R_\xi(0,u)\bigr)\\
&=Z_{x-v}R_\infty
\sum_{N\ge0}\xi^N
\mathbb E_{U(N)}
\exp\left[
\sum_{m\ge1}\frac1m
\left(1-\frac{1-u^m}{1+v^m-x^m}\right)
|p_m(Z)|^2
\right],\\
Z_{x-v}&=\prod_{m\ge1}(1+v^m-x^m)^{-1},
\qquad R_\infty=(\xi;u)_\infty.
\end{aligned}
\tag{2}
$$

Here \(Z=z_1+\cdots+z_N\) and \(I_0=1\). Define

$$
C(v)=F(0,v)
=1+\sum_{d\ge1}(-v)^dX_{(1^d)},
\qquad F_1(v)=[x]F(x,v).
\tag{3}
$$

For a cycle partition \(\nu\), let \(N_1(\nu)\) be its number of one-cycles. The usual standard character is \(N_1(\nu)-1\), and tensoring it with sign gives the character of \((2,1^{d-2})\). On degree \(d\), \(\Psi_{-v}\) multiplies \(p_\nu\) by \((-v)^d\operatorname{sgn}(\nu)\). Since only \(A_1\) has a nonzero \(x\)-derivative at zero,

$$
-vF_1(v)=
\operatorname{Tr}\bigl(\Psi_{-v}N_1\mathsf R_\xi\bigr).
$$

The degree-zero contribution of \(N_1-1\) is \(-1\), while the degree-one contribution is zero. Consequently

$$
\boxed{
H(v):=\sum_{d\ge2}(-v)^dX_{(2,1^{d-2})}
=1-C(v)-vF_1(v).
}
\tag{4}
$$

Differentiate (2) formally in \(x\). The scalar derivative is \(1/(1+v)\), and the activity derivative is \(-(1-u)/(1+v)^2\). Thus

$$
\boxed{
F_1(v)=\frac{C(v)}{1+v}
-\frac{1-u}{(1+v)^2}M(v),
}
\tag{5}
$$

where \(M\) is the complete column source with one insertion \(p_1(Z)p_1(Z^{-1})\). This identity is degreewise in the source and grand variables; the bounds below justify its convergent joint coefficient interpretation. No individual Ward spectral projector appears.

## Native one-box insertion

Use ordinary Macdonald polynomials at

$$
(q_{\mathrm M},t_{\mathrm M})=(v^2,v),
\qquad Q_\lambda=b_\lambda P_\lambda.
$$

The column source calculation gives the finite norm multiplier

$$
D_{N,\lambda}
=\prod_{i=1}^N
\frac{(v^{N-i+1};v^2)_{\lambda_i}}
{(v^{N-i+2};v^2)_{\lambda_i}},
\qquad
E_{N,\lambda}
=(v^{N+1};v^2)_\infty D_{N,\lambda}.
\tag{6}
$$

For every \(\ell(\lambda)\le N\), the exact cancellation in [the column note](ward-hall-column-macdonald.md), equation (13), is

$$
E_{N,\lambda}=\prod_{k\in S_{N,\lambda}}(1-v^k),
\qquad S_{N,\lambda}\subseteq\mathbb Z_{>0}.
\tag{7}
$$

In particular, with

$$
\mathcal Q(Y)=\prod_{k\ge1}(1+Y^k),
$$

one has \(\|E_{N,\lambda}\|_Y\le\mathcal Q(Y)\), uniformly in \(N,\lambda\).

Write the one-box Pieri rule as

$$
p_1P_\lambda
=\sum_{\kappa:\,\kappa/\lambda=\square}
\psi'_{\kappa/\lambda}P_\kappa,
\qquad
S_{\kappa\lambda}
:=(\psi'_{\kappa/\lambda})^2\frac{b_\lambda}{b_\kappa}.
\tag{8}
$$

Native Cauchy expands the thermal factor as
\(\sum_\lambda u^{|\lambda|}P_\lambda(Z)Q_\lambda(Z^{-1})\). Multiply both sides of the finite pairing by \(p_1\) and use finite orthogonality. Retaining the scalar together with the finite norm gives the exact complete expression

$$
\boxed{
M(v)=R_\infty\sum_{N\ge1}\xi^N
\sum_{\ell(\lambda)\le N}u^{|\lambda|}
\sum_{\substack{\kappa/\lambda=\square\\\ell(\kappa)\le N}}
S_{\kappa\lambda}(v)\,E_{N,\kappa}(v).
}
\tag{9}
$$

The finite norm occurs at the upper shape \(\kappa\). Its stable factor \(b_\kappa^{-1}\) combines with \(b_\lambda\), as required in (8). The \(N=0\) insertion is zero. At \(N=1\), \(\lambda=(n)\) and \(\kappa=(n+1)\), and the formula below gives

$$
S_{(n+1),(n)}
=\frac{1-v^{2n+2}}{1-v^{2n+1}},
\qquad
S_{(n+1),(n)}D_{1,(n+1)}=D_{1,(n)}.
\tag{10}
$$

This recovers \(p_1(Z)p_1(Z^{-1})=1\) in one variable.

## Boundary factor cancellation

For a cell \(s\) of \(\lambda\), put

$$
k_\lambda(s)=2a_\lambda(s)+\ell_\lambda(s)+1,
\qquad
b_\lambda(s)=\frac{1-v^{k_\lambda(s)}}{1-v^{k_\lambda(s)+1}},
\qquad b_\lambda=\prod_{s\in\lambda}b_\lambda(s).
\tag{11}
$$

Suppose \(\kappa/\lambda\) is the cell \((i,c)\). Let \(R\) be the old cells of row \(i\), and \(C\) the old cells of column \(c\). The ordinary \(e_1=p_1\) Pieri formula is

$$
\psi'_{\kappa/\lambda}
=\prod_{s\in C}\frac{b_\kappa(s)}{b_\lambda(s)}.
\tag{12}
$$

For the convention in (11)–(12), see [Matveev, equations (2.1), (2.3), and (2.8)](https://annals.math.princeton.edu/wp-content/uploads/annals-v189-n1-p05-s.pdf). These standard identities are the only Pieri input below.

The new cell contributes \(b_\kappa(i,c)=1/(1+v)\). A cell in \(C\) gains one leg, while a cell in \(R\) gains one arm. Inserting those changes into (8) gives

$$
\boxed{
S_{\kappa\lambda}
=(1+v)
\prod_{s\in C}
\frac{(1-v^{k_\lambda(s)+1})^2}
{(1-v^{k_\lambda(s)})(1-v^{k_\lambda(s)+2})}
\prod_{s\in R}
\frac{(1-v^{k_\lambda(s)+3})(1-v^{k_\lambda(s)})}
{(1-v^{k_\lambda(s)+2})(1-v^{k_\lambda(s)+1})}.
}
\tag{13}
$$

All exponents are positive. This product is not estimated cell by cell.

Let \(r(\lambda)\) be the number of distinct positive row lengths of \(\lambda\). Partition \(C\) into blocks on which the row length \(\lambda_j\) is constant. On each block, the values of \(k_\lambda(j,c)\) are consecutive integers. For the interval \(a,\ldots,b\), its product telescopes to

$$
\prod_{k=a}^b
\frac{(1-v^{k+1})^2}{(1-v^k)(1-v^{k+2})}
=\frac{(1-v^{a+1})(1-v^{b+1})}
{(1-v^a)(1-v^{b+2})}.
\tag{14}
$$

There are at most \(r(\lambda)\) such blocks. Partition \(R\) into blocks on which the column length \(\lambda'_j\) is constant. The corresponding \(k\)-values differ by two, so

$$
\prod_{\substack{k=a,a+2,\ldots,b}}
\frac{(1-v^{k+3})(1-v^k)}
{(1-v^{k+2})(1-v^{k+1})}
=\frac{(1-v^a)(1-v^{b+3})}
{(1-v^{a+1})(1-v^{b+2})}.
\tag{15}
$$

The number of distinct positive column lengths equals \(r(\lambda)\), so there are again at most \(r(\lambda)\) blocks. Every remaining numerator has coefficient norm at most \(2\), and every denominator inverse has norm at most \((1-Y)^{-1}\). With \(\delta=1-Y\), (13)–(15) prove

$$
\boxed{
\|S_{\kappa\lambda}\|_Y
\le2\left(\frac2\delta\right)^{4r(\lambda)}
\le2\left(\frac2\delta\right)^{4\sqrt{2|\lambda|}}.
}
\tag{16}
$$

The last inequality follows from
\(|\lambda|\ge r(\lambda)(r(\lambda)+1)/2\). It also holds for the empty partition, for which \(S_{(1),\varnothing}=1+v\). Thus the insertion cost is governed by the boundary complexity of the thermal partition, rather than its row or column length.

## Full thermal and grand norm

A partition of size \(n\) has at most \(n+1\) addable cells. Equations (7), (9), and (16) give

$$
\|M\|_{\rho,U,Y}
\le
\frac{(-\rho;U)_\infty}{1-\rho}
\mathcal Q(Y)\,T_U(\delta),
\tag{17}
$$

where

$$
T_U(\delta)
=2\sum_{n\ge0}p(n)(n+1)U^n
\left(\frac2\delta\right)^{4\sqrt{2n}}.
\tag{18}
$$

The bound includes all \(N,n\). For \(U=0\), \(T_0=2\). For \(0<U<1\), put \(a=-\log U\) and

$$
L_\delta
=4\sqrt2\log(2/\delta)+\pi\sqrt{2/3}+2.
$$

The elementary partition bound \(p(n)\le\exp(\pi\sqrt{2n/3})\), together with \(n+1\le e^{2\sqrt n}\), implies

$$
\begin{aligned}
T_U(\delta)
&\le2\sum_{n\ge0}\exp(-an+L_\delta\sqrt n)\\
&\le\frac2{1-\sqrt U}
\exp\left(\frac{L_\delta^2}{2a}\right).
\end{aligned}
\tag{19}
$$

Here \(L_\delta\sqrt n\le an/2+L_\delta^2/(2a)\). In particular,
\(\log T_U(\delta)=O_U(1+\log^2(2/\delta))\). The partition bound used above follows directly from \(\prod_{m\ge1}(1-e^{-\varepsilon m})^{-1}\le\exp(\pi^2/(6\varepsilon))\) and optimization in \(\varepsilon\).

The complete column bound is

$$
\|C\|_{\rho,U,Y}
\le K(\rho,U)\mathcal Q(Y),
\qquad
K(\rho,U)=\frac{(-\rho;U)_\infty}{(\rho;U)_\infty}.
\tag{20}
$$

Apply (5) and (4), using
\(\|(1+v)^{-1}\|_Y=\delta^{-1}\),
\(\|(1+v)^{-2}\|_Y=\delta^{-2}\), and
\(\|1-u\|_U=1+U\). It follows that

$$
\boxed{
\|H\|_{\rho,U,Y}
\le C_{\rho,U}\,\mathcal Q(Y)
\exp\!\left[
C_U\bigl(1+\log^2(2/(1-Y))\bigr)
\right],
\qquad \tfrac12\le Y<1.
}
\tag{21}
$$

The fixed power \(\delta^{-2}\) has been absorbed into the displayed exponential. Constants may depend on the fixed strict radii; none depends on \(d\).

## Coefficient pressure

For \(Y=e^{-\varepsilon}\),

$$
\log\mathcal Q(e^{-\varepsilon})
\le\frac1\varepsilon
\int_0^\infty\log(1+e^{-x})\,dx
=\frac{\pi^2}{12\varepsilon}.
\tag{22}
$$

Choose \(\varepsilon=\pi/\sqrt{12d}\). Extracting the coefficient of \(v^d\) from (21) proves

$$
\boxed{
\|X_{(2,1^{d-2})}\|_{\rho,U}
\le
\exp\left[
\pi\sqrt{d/3}
+O_{\rho,U}\bigl(1+\log^2(d+2)\bigr)
\right].
}
\tag{23}
$$

The unrestricted partition asymptotic is
\(p(d)\sim e^{\pi\sqrt{2d/3}}/(4\sqrt3\,d)\); see [Hardy–Ramanujan, *Asymptotic formulæ in combinatory analysis*](https://www.imsc.res.in/~rao/ramanujan/collectedpapers/combinatory/images/paper36.pdf). Its leading exponent is strictly larger than the exponent in (23). Hence the ratio of the left side of (23) to \(p(d)\) tends to zero exponentially in \(\sqrt d\). Enlarging a fixed constant to cover finitely many small degrees proves (1).

This result controls the full complex-Hall joint coefficient norm for one new unbounded family. It does not establish a uniform estimate for a growing number of boxes outside the first column, nor a bound for arbitrary character shapes. The proof suggests studying finitely many native Pieri insertions, but no such extension is asserted here.
