# Full-bath outlier force across a vector-zero circle

Date: 2026-10-25. For the ungapped first-mode reference density, the complete higher-mode bath has zero averaged force only inside the first nome annulus. Crossing a physical vector-zero circle adds an explicit residue. In the whole chiral-pole-free range $1<|z|<e^\theta$, the complete force is

$$
\boxed{
F_{g,K}(z)=(K+1)+g\left(\sum_{n=0}^Kp^n\right)
\left(z+\frac{p^{-K}}z\right),
\qquad
|p|^{-K}<|z|<|p|^{-(K+1)},\quad 0\le K\le16.
}
\tag{1}
$$

All physical factors are included before this simplification. The result supplies an exact averaged force and candidate outlier critical points. The reference density is a complex measure, and is not the actual gapped saddle or a proven component of the physical cycle. Equation (1) therefore supplies geometry for a continuation problem; it is not a contribution or a large-rank pressure estimate.

The entry was reread in full. The new analytic derivation awaits separate review. No numerical root scan, independent review, report edit, or commit was used.

## Hubbard--Stratonovich split and reference density

Keep the physical source

$$
p=e^{-\theta/17-5\pi i/102},\qquad q=p^{50},\qquad
\xi=ie^{-\theta},\qquad \xi^3=pq,
$$
$$
f_m=1-\frac{(1-\xi^m)^3}{(1-p^m)(1-q^m)}.
\tag{2}
$$

In the exact first-mode auxiliary-field representation, take an external source $Ng(z+z^{-1})$ and leave the pair interaction from modes $m\ge2$ intact. Its pair weight is

$$
W_b(x)=W(x)e^{-f_1(x+x^{-1})}
=H(x)\exp\left[\sum_{m\ge2}\frac{f_m}{m}(x^m+x^{-m})\right],
\quad H(x)=(1-x)(1-x^{-1}).
\tag{3}
$$

The second expression initially holds in the Fourier annulus; the first expression and the physical products below give its continuation.

Use the normalized complex circle measure

$$
d\rho_g(w)=\bigl[1+g(w+w^{-1})\bigr]\frac{dw}{2\pi iw},
\qquad |w|=1.
\tag{4}
$$

Its only nonzero positive and negative moments are $\rho_{\pm1}=g$. Consequently (4) is the ungapped planar stationary branch near the circle for the single-trace source and the higher-mode bath. This algebraic statement does not require (4) to be a positive density. For complex $g$, it generally is not positive.

For an exterior test point $z$, define the fixed-circle averaged force

$$
F_g(z)=g(z-z^{-1})
+\oint_{|w|=1}
\bigl[1+g(w+w^{-1})\bigr]
\,z\partial_z\log W_b(z/w)\,\frac{dw}{2\pi iw}.
\tag{5}
$$

The logarithmic derivative in (5) is branch independent. It is evaluated away from parameter values at which one of its poles lies on the $w$ circle. It should be distinguished from a force evaluated on a self-consistently deformed many-particle support.

## One factor and its exact crossing residue

For $q_0\notin\{|w|=1\}$, set

$$
D_g(q_0)=\oint_{|w|=1}
\bigl[1+g(w+w^{-1})\bigr]
\frac{-q_0}{w-q_0}\,\frac{dw}{2\pi iw}.
$$

Geometric expansion inside and outside the circle gives

$$
\boxed{
D_g(q_0)=
\begin{cases}
-gq_0,&|q_0|<1,\\
1+g/q_0,&|q_0|>1.
\end{cases}}
\tag{6}
$$

Thus the paired factor $(1-Az/w)(1-Aw/z)$ contributes
$D_g(Az)-D_g(A/z)$ to (5). For $|A|<1$ and $|z|>1$, its second argument always stays inside the circle. When $|Az|$ crosses one, the change from the inner expression is exactly

$$
\boxed{1+g\bigl(Az+(Az)^{-1}\bigr).}
\tag{7}
$$

This is the reference density evaluated at the crossing point $w=Az$. It is an exact residue of the logarithmic derivative, not an estimate from the size of a discarded Fourier coefficient.

## Complete physical product

The continued product from [batch 31](one-nome-gww-full-bath-31.md) is

$$
\frac{W(x)}{H(x)}
=\prod_{n\ge1}(1-p^nx)(1-p^n/x)(1-q^nx)(1-q^n/x)
$$
$$
\hspace{8mm}\times
\prod_{a,b\ge0}
\left[
\frac{(1-\xi^2p^aq^bx)(1-\xi^2p^aq^b/x)}
{(1-\xi p^aq^bx)(1-\xi p^aq^b/x)}
\right]^3.
\tag{8}
$$

Regard its paired factors as a multiset of $(A,c_A)$:

| $A$ | Multiplicity $c_A$ |
|---|---:|
| $p^n$, $n\ge1$ | $1$ |
| $q^n$, $n\ge1$ | $1$ |
| $\xi^2p^aq^b$, $a,b\ge0$ | $3$ |
| $\xi p^aq^b$, $a,b\ge0$ | $-3$ |

The convergent coefficient identity is $\sum_Ac_AA=-f_1$. Before any circle has been crossed, (6) therefore makes the product's averaged force equal to $g f_1(z-z^{-1})$. This cancels exactly against the subtraction of the first pair mode in (3). The Haar factor contributes $1+2g/z$, and the external source contributes $g(z-z^{-1})$. Hence the initial force is $1+g(z+z^{-1})$.

For any exterior radius away from a zero or pole circle, the complete result is the finite sum

$$
\boxed{
F_g(z)=1+g(z+z^{-1})
+\sum_{A:\,|Az|>1}c_A
\left[1+g\bigl(Az+(Az)^{-1}\bigr)\right].
}
\tag{9}
$$

Only finitely many physical factors satisfy $|Az|>1$ at a fixed finite radius. All other factors have already been summed in the exact first-mode cancellation. Thus (9) retains the infinite bath without evaluating a divergent Fourier series beyond its annulus. Inversion gives $F_g(1/z)=-F_g(z)$ for the corresponding interior formula.

Equation (9) uses the original fixed $w$ circle. If that contour is instead deformed while $z$ moves so that a logarithmic-derivative pole stays on its former side, the continuation differs by the corresponding residue (7). The original pair integrand has a zero at a vector crossing, so such a zero is not itself a pole barrier for the full finite-dimensional integrand. Which continuation is attached to a transported saddle must therefore be determined from the complete contour, rather than from (9) alone.

## Pole-free radial interval

Put $\epsilon=\theta/17$ and $P=|p|=e^{-\epsilon}$. In $1<|z|<e^\theta=P^{-17}$, neither a chiral denominator nor numerator has crossed. The $q$-vector factors start only at radius $P^{-50}$. The only crossings are therefore $A=p^n$, $1\le n\le K$, where $P^{-K}<|z|<P^{-(K+1)}$ and $0\le K\le16$.

Substitution into (9) gives (1), since

$$
S_K(p):=\sum_{n=0}^Kp^n=\frac{1-p^{K+1}}{1-p},
\qquad \sum_{n=0}^Kp^{-n}=p^{-K}S_K(p).
$$

The candidate exterior critical point in this radial interval solves the explicit quadratic

$$
\boxed{
gS_K(p)z^2+(K+1)z+g p^{-K}S_K(p)=0,
\qquad P^{-K}<|z|<P^{-(K+1)}.
}
\tag{10}
$$

The interval condition is essential. The product of the two algebraic roots is $p^{-K}$, but an algebraic root outside this radial interval belongs to a different force formula. For $K=0$, (10) reduces to the usual ungapped first-mode equation $gz^2+z+g=0$. The new terms for $K\ge1$ have order one in the averaged force, hence order $N$ in a dilute-outlier action. They are not small higher-mode corrections after their zero circles have been crossed.

## Finite shell formula beyond the first chiral circle

The torsion relation makes the remaining radial bookkeeping explicit as well. Let $\zeta=e^{2\pi i/3}$, so $\xi=\zeta^2p^{17}$. Define

$$
d_h=\begin{cases}1+\lfloor(h-17)/50\rfloor,&h\ge17,\\0,&h<17,\end{cases}
\qquad
n_h=\begin{cases}1+\lfloor(h-34)/50\rfloor,&h\ge34,\\0,&h<34.\end{cases}
$$

For $P^{-K}<|z|<P^{-(K+1)}$, put

$$
C_K=1+\sum_{h=1}^K\left(1+\mathbf1_{50\mid h}-3d_h+3n_h\right),
$$
$$
A_K^+=1+\sum_{h=1}^Kp^h
\left(1+\mathbf1_{50\mid h}-3\zeta^2d_h+3\zeta n_h\right),
$$
$$
A_K^-=1+\sum_{h=1}^Kp^{-h}
\left(1+\mathbf1_{50\mid h}-3\zeta d_h+3\zeta^2n_h\right).
$$

Equation (9) becomes

$$
\boxed{F_g(z)=C_K+g(A_K^+z+A_K^-/z).}
\tag{11}
$$

These coefficients retain the physical cube-root phases. The net multiplicity satisfies $C_{K+50}=C_K$: the summand is periodic with period $50$, and its sum over one period is $51-3\cdot34+3\cdot17=0$. The complex coefficients $A_K^\pm$ need not have that period.

Beyond $K=16$, actual chiral poles enter the crossing set. Formula (11) remains an identity for the fixed-circle logarithmic-derivative average off the crossing circles. Transporting a physical integration cycle through these circles requires its pole prescription and residues; (11) does not supply that transport.

## Role in the remaining signed tail

The [first-mode reduction](one-nome-first-mode-bath-reduction-42.md) and [Ward identity](one-nome-first-mode-ward-tail-42.md) retain the full integral but leave a nonuniform macroscopic auxiliary-field tail. On the fixed-circle prescription, the argument that an outlier sees no higher bath because the reference moments $\rho_m$, $m\ge2$, vanish is valid only before crossing the first vector-zero circle. Equations (7)--(10) give its exact correction on the continued physical kernel.

This calculation does not select an outlier cycle, establish a finite-density saddle, or give its additive action constant. The logarithmic-derivative formula alone does not fix those global data. Its useful output is the complete force on each radial interval and its consistency condition, which a proposed outlier or finite-density continuation must satisfy before its signed contribution can be assessed.
