# Mixed scalar node identity

Date: 2026-10-18. Assigning the two hyperbolic periods oppositely to the two external orientations places the first mixed pole-node collision at the scalar product $tu$. The third chiral factor cancels one order of the resulting double node divisor exactly. The vector-quotient/third-chiral combination reduces to one hyperbolic light factor involving only external variables. The other two outgoing external light factors remain, as made explicit in [double-scalar-mixed-external-wall.md](double-scalar-mixed-external-wall.md). This is an algebraic reduction, not a bound for the mixed external current.

The one-orientation determinant and signed core estimate are proved in [double-scalar-one-direction.md](double-scalar-one-direction.md). The present note identifies the additional factor that appears when that algebra is applied with both orientations.

## Period assignment

Use the conventions

$$
s^2=\sigma\tau,\qquad b^2=\sigma/\tau,\qquad
\omega=\frac i2(b+b^{-1}),\qquad
\lambda_v=\frac{i\Delta_v}{s},\quad v=t,u,
\tag{1}
$$

and the exact light factor

$$
\Psi_b(y)=e^{\pi i(b^2+b^{-2})/24}
e^{\pi i(y-\omega)^2/2}\Gamma_h(y;ib,i/b).
\tag{2}
$$

Its two difference equations are

$$
\Psi_b(y+ib)=(1-e^{-2\pi by})\Psi_b(y),\qquad
\Psi_b(y+i/b)=(1-e^{-2\pi y/b})\Psi_b(y).
\tag{3}
$$

Let $x=i\xi/s$ be a centered core coordinate. For the positive and negative external groups, write their additive displacements from the same core mean as $X_e^+$ and $X_f^-$, and set

$$
a_e^+=\frac{iX_e^+}{s},\qquad
a_f^-=\frac{iX_f^-}{s},\qquad
z=e^{2\pi bx},\qquad w=e^{2\pi x/b}.
\tag{4}
$$

The displacements may be complex; the identities below are meromorphic identities. The physical outgoing light arguments are $\lambda_v+x-a_e^+$ for the positive group and $\lambda_v+a_f^--x$ for the negative group.

Assign the $ib$ shift to the positive $t$ factor and the negative $u$ factor. Assign the $i/b$ shift to the positive $u$ factor and the negative $t$ factor. The two pole-node alphabets are then

$$
\begin{aligned}
B_e^+&=e^{2\pi b(a_e^+-\lambda_t)},&
B_f^-&=e^{2\pi b(a_f^-+\lambda_u)},\\
C_e^+&=e^{2\pi(a_e^+-\lambda_u)/b},&
C_f^-&=e^{2\pi(a_f^-+\lambda_t)/b}.
\end{aligned}
\tag{5}
$$

Equation (3) gives the exact clearing factors

$$
\begin{aligned}
\Psi_b(\lambda_t+x-a_e^+)
&=\frac{z}{z-B_e^+}\Psi_b(\lambda_t+x-a_e^++ib),\\
\Psi_b(\lambda_u+a_f^--x)
&=-\frac{B_f^-}{z-B_f^-}\Psi_b(\lambda_u+a_f^--x+ib),\\
\Psi_b(\lambda_u+x-a_e^+)
&=\frac{w}{w-C_e^+}\Psi_b(\lambda_u+x-a_e^++i/b),\\
\Psi_b(\lambda_t+a_f^--x)
&=-\frac{C_f^-}{w-C_f^-}\Psi_b(\lambda_t+a_f^--x+i/b).
\end{aligned}
\tag{6}
$$

With $p$ positive and $q$ negative external roots, the complete elementary multiplier for each core coordinate is therefore

$$
\frac{z^p w^p\prod_{f=1}^q B_f^-C_f^-}
{\displaystyle
\prod_{e=1}^p(z-B_e^+)(w-C_e^+)
\prod_{f=1}^q(z-B_f^-)(w-C_f^-)}.
\tag{7}
$$

The two negative signs per negative external root cancel. The monomials in (7), including their full core multiplicity, belong to the exact scalar bookkeeping. No bare-gamma contact is introduced.

## External vector quotient

For a list $a=(a_1,\ldots,a_h)$, write

$$
V_b(a)=\prod_{j<k}2\sinh\bigl(\pi b(a_k-a_j)\bigr),\qquad
v_b(y)=4\sinh(\pi by)\sinh(\pi y/b).
\tag{8}
$$

Order all positive labels before all negative labels. The additive node lists underlying (5) are

$$
\alpha=(a^+-\lambda_t,\ a^-+\lambda_u),\qquad
\gamma=(a^+-\lambda_u,\ a^-+\lambda_t).
\tag{9}
$$

Within each orientation, these lists are common translates of the physical external list. For a mixed pair define

$$
y_{ef}=a_e^+-a_f^--\lambda_t-\lambda_u
=\frac{i(X_e^+-X_f^--\Delta_t-\Delta_u)}s.
\tag{10}
$$

The first collision is $y_{ef}=0$, or $e^{2\pi i(X_e^+-X_f^-)}=tu$. Other zeros of the individual node factors occur at $y_{ef}=ik/b$ or $ikb$ and correspond to nome translates. In a tube whose physical normal width is much smaller than the nome scale, only the first collision can approach the physical external domain.

The mixed difference in either node list is $-y_{ef}$. Both signs cancel after multiplying the two period Vandermondes. Thus the exact quotient is

$$
\boxed{
\frac{V_b(a^+,a^-)V_{1/b}(a^+,a^-)}
{V_b(\alpha)V_{1/b}(\gamma)}
=\prod_{e=1}^p\prod_{f=1}^q
\frac{v_b(a_e^+-a_f^-)}{v_b(y_{ef})}.
}
\tag{11}
$$

As usual, the quotient form is first read away from its divisors and then as a meromorphic identity. Applying the two rectangular Cauchy–Vandermonde identities consumes the node vectors in its denominator. In the one-orientation case the corresponding quotient is one. Equation (11) is the precise additional external factor in the mixed case; there is no additional inverse core Vandermonde.

The exponential half-monomials converting polynomial to hyperbolic Vandermondes are evaluated using the explicit exponentials (5). They neither change (11) nor remove its mixed divisor. Any determinant expansion and affine-trace scalar must still retain the monomials (7).

## Third chiral cancellation

Balance gives $\Delta_3=1+\sigma+\tau-\Delta_t-\Delta_u$. The third chiral argument for a mixed pair obeys

$$
\Delta_3+X_e^+-X_f^-
=1+\sigma+\tau+X_e^+-X_f^--\Delta_t-\Delta_u.
\tag{12}
$$

After removing its integer period, its hyperbolic argument is $y_{ef}+2\omega$. The exact modular split therefore retains the light factor $\Psi_b(y_{ef}+2\omega)$, together with its original modular polynomial and analytic remainder. Those latter factors are not altered by the following identity.

Applying both difference equations (3), and using $e^{-2\pi i}=1$, gives

$$
\Psi_b(y+2\omega)
=(1-e^{-2\pi by})(1-e^{-2\pi y/b})\Psi_b(y)
=e^{-\pi(b+b^{-1})y}v_b(y)\Psi_b(y).
\tag{13}
$$

Consequently,

$$
\boxed{
\frac{\Psi_b(y+2\omega)}{v_b(y)}
=e^{-\pi(b+b^{-1})y}\Psi_b(y).
}
\tag{14}
$$

Combining (11) and (14), the mixed part of the external vector quotient and these third chiral light factors becomes exactly

$$
\boxed{
\prod_{e,f}
v_b(a_e^+-a_f^-)
e^{-\pi(b+b^{-1})y_{ef}}\Psi_b(y_{ef}).
}
\tag{15}
$$

Every other external factor, the modular polynomial, the analytic modular remainder and both raw Cauchy determinants remain in the full integrand. Equation (15) does not authorize separating their norms.

At a generic period point, $\Psi_b$ has a simple pole at zero and a simple zero at $2\omega$, whereas $v_b(y)$ has a double zero at zero. Thus (14) removes one order of the double node divisor and leaves a genuine simple external pole. The identity also holds through period coalescence. It does not become a holomorphic bounded multiplier there.

The rational scalar kernel displays the same local order. With

$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-uz)(1-t/z)(1-u/z)},
\tag{16}
$$

the point $z=tu$ is a simple zero at generic $t,u$. Dividing by two first-layer factors vanishing there leaves a simple pole. This rational observation is only a local-order check; (14) is the exact hyperbolic identity used in the modular integrand.

## Scope

The new singular interaction in (15) involves only the external variables. In particular, the artificial mixed node quotient does not create a new denominator for every core–external pair. The original core can still be reduced by two rectangular determinants, with at most twice the external count exposed in core variables, provided the external current is retained jointly.

An absolute estimate of the isolated factors in (15) is not supplied. A mixed external pole can meet an auxiliary contour, and the raw determinants carry zeros and antisymmetries needed for the resulting signed current. The sector representation in [double-scalar-sector-support.md](double-scalar-sector-support.md) supplies a generic exact integration current; it does not itself give a uniform norm of (15). Establishing that joint external norm, or an exact further determinant reduction that preserves its residues, remains necessary for the mixed sparse complement.
