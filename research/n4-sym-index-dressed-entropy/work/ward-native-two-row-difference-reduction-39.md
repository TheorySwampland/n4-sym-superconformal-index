# Two-row difference reduction

Date: 2026-10-25. Batch 39. The complete native two-row derivative difference is a first-column removal of the native Hilbert polynomial, with an explicit two-factor hook ratio. The proof below retains the integral-form normalization and uses only adjunction and the finite-variable determinant shift. It also establishes the exact native transpose identity needed to import two-column Hilbert formulas.

## Statement

Use
\[
\mathsf H_\lambda[X;h,u]
=J_\lambda[X/(1-u);h,u]
=c_\lambda P_\lambda[X/(1-u);h,u],
\]
\[
c_\lambda=\prod_{s\in\lambda}(1-h^{a(s)}u^{\ell(s)+1}),
\qquad
c'_\lambda=\prod_{s\in\lambda}(1-h^{a(s)+1}u^{\ell(s)}).
\]
For \(d=|\lambda|\), put
\[
F_\lambda=\partial_{p_1}^{d}\mathsf H_\lambda,
\qquad
\partial_{p_1}^{d-2}\mathsf H_\lambda
=A_\lambda s_2+B_\lambda s_{11}.
\tag{1}
\]
Thus \(F_\lambda=A_\lambda+B_\lambda\), with no division by a factorial, and \(F_\varnothing=1\).

**Theorem.** For every \(a\ge b\ge1\), with zero parts omitted from \((a-1,b-1)\),
\[
\boxed{
B_{(a,b)}-hA_{(a,b)}
=[b]_h(1-u h^a)F_{(a-1,b-1)}.
}
\tag{2}
\]
Moreover, for every partition,
\[
\boxed{
F_\lambda(h,u)=F_{\lambda'}(u,h).
}
\tag{3}
\]
In particular the right-hand side of (3) for \(\lambda=(a,b)\) is the native Hilbert polynomial of \((2^b,1^{a-b})\), with its parameters exchanged.

## Adjoint normalization

Let \(\langle\ ,\ \rangle_{h,u}\) be the ordinary Macdonald scalar product, and define the native scalar product by
\[
\langle p_\rho,p_\sigma\rangle_*
=\delta_{\rho\sigma}z_\rho
\prod_i(1-h^{\rho_i})(1-u^{\rho_i}).
\tag{4}
\]
Plethystic substitution by \(X/(1-u)\) is an isometry from the ordinary product to (4). Hence
\[
\langle\mathsf H_\lambda,\mathsf H_\mu\rangle_*
=\delta_{\lambda\mu}c_\lambda c'_\lambda,
\qquad
p_1^*=(1-h)(1-u)\partial_{p_1}.
\tag{5}
\]

Set \(r=d-2\) and write
\[
\partial_{p_1}^r\mathsf H_\lambda
=\alpha\mathsf H_2+\beta\mathsf H_{11},
\qquad
w_\lambda=[P_\lambda]\bigl(p_1^rP_{11}\bigr).
\]
Here \([P_\lambda]\) denotes a coefficient in the stable Macdonald basis. Since
\[
p_1^r\mathsf H_{11}
=c_{11}(1-u)^r
\bigl(p_1^rP_{11}\bigr)[X/(1-u)],
\]
equation (5) gives the exact coefficient
\[
\boxed{
\beta=\frac{c'_\lambda}{c'_{11}(1-h)^r}\,w_\lambda.
}
\tag{6}
\]
There is no factorial in this adjunction. The factors \((1-u)^r\) cancel against those in \((p_1^*)^r\), while \(c_{11}\) cancels against the native norm of \(\mathsf H_{11}\).

For later use, expanding \(p_1^r\) in the ordinary Macdonald basis gives
\[
\boxed{
[P_\mu]p_1^r
=\frac{(1-h)^r}{c'_\mu}F_\mu
\qquad(|\mu|=r).
}
\tag{7}
\]
Indeed the ordinary norm of \(P_\mu\) is \(c'_\mu/c_\mu\), and
\[
F_\mu
=\frac{r!c_\mu}{(1-u)^r}[p_1^r]P_\mu.
\]
Taking the ordinary inner product with \(p_1^r\) contributes exactly
\(r!((1-h)/(1-u))^r\), yielding (7).

## Two-variable shift

Specialize the stable product \(e_2p_1^r=P_{11}p_1^r\) to two variables. Terms indexed by partitions of length greater than two vanish. This follows already from triangularity: every monomial partition dominated by such a partition also has more than two parts. The remaining specialized \(P\)'s form a basis, so their stable coefficients are unchanged by the specialization.

In two variables,
\[
e_2=x_1x_2,
\qquad
(x_1x_2)P_{(c,d)}(x_1,x_2;h,u)
=P_{(c+1,d+1)}(x_1,x_2;h,u).
\tag{8}
\]
For completeness, the determinant shift follows from the finite Macdonald difference operator: multiplication by \(x_1x_2\) multiplies each shift term by \(h\), so it sends the eigenvalue \(u h^c+h^d\) to \(u h^{c+1}+h^{d+1}\). Its monic leading term has the shifted partition, and eigenfunction uniqueness gives (8).

Consequently, for \(\lambda=(a,b)\) and \(\mu=(a-1,b-1)\),
\[
w_\lambda=[P_\mu]p_1^r
=\frac{(1-h)^r}{c'_\mu}F_\mu.
\tag{9}
\]
This step keeps the full stable coefficient. It does not assume that the stable product itself has only two-row terms.

Finally,
\[
\mathsf H_2=s_2+h s_{11},
\qquad
\mathsf H_{11}=u s_2+s_{11},
\qquad
c'_{11}=(1-h)(1-hu).
\]
Thus \(B_\lambda-hA_\lambda=(1-hu)\beta\). Substituting (6) and (9) gives
\[
B_\lambda-hA_\lambda
=\frac{c'_\lambda}{(1-h)c'_\mu}F_\mu.
\tag{10}
\]
Removing the first column preserves the arm and leg of every remaining cell, after translation. The two removed cells contribute
\[
\frac{c'_{(a,b)}}{c'_{(a-1,b-1)}}
=(1-h^a u)(1-h^b).
\tag{11}
\]
Equations (10)--(11) prove (2), including \((a,b)=(1,1)\).

## Native transpose

The Macdonald duality automorphism is
\[
\omega_{h,u}p_m=(-1)^{m-1}\frac{1-h^m}{1-u^m}p_m,
\qquad
\omega_{h,u}P_\lambda(h,u)=Q_{\lambda'}(u,h).
\]
This is [Macdonald's duality theorem, §3, Theorem (3.5)](https://www.mat.univie.ac.at/~slc/opapers/s20macdonald.pdf). Since
\(c_{\lambda'}(u,h)=c'_\lambda(h,u)\) and
\(c'_{\lambda'}(u,h)=c_\lambda(h,u)\), it implies
\(\omega_{h,u}J_\lambda(h,u)=J_{\lambda'}(u,h)\).

Writing \(\omega p_m=(-1)^{m-1}p_m\) for the ordinary involution, the factors in the plethystic substitution give
\[
\boxed{
\omega\mathsf H_\lambda[X;h,u]
=\mathsf H_{\lambda'}[X;u,h].
}
\tag{12}
\]
Indeed \(\omega_{h,u}\) followed by substitution \(X/(1-h)\) multiplies \(p_m\) by \((-1)^{m-1}/(1-u^m)\), exactly as \(\omega\mathsf H_\lambda\) does. Since \(\omega p_1=p_1\), applying all \(d\) derivatives proves (3). At degree two, (12) also yields
\[
A_{\lambda'}(u,h)=B_\lambda(h,u),
\qquad
B_{\lambda'}(u,h)=A_\lambda(h,u).
\tag{13}
\]
The involution in (12) is essential; only the full Hilbert polynomial is unchanged by it.

## First-column extension

The same argument works for a partition with exactly \(k\) positive parts. Let \(\mu=\lambda-(1^k)\), and expand
\(\partial_{p_1}^{|\lambda|-k}\mathsf H_\lambda\) in the native degree-\(k\) Macdonald basis. The coefficient of \(\mathsf H_{(1^k)}\) is
\[
\boxed{
[\mathsf H_{(1^k)}]\,
\partial_{p_1}^{|\lambda|-k}\mathsf H_\lambda
=
\frac{\displaystyle\prod_{i=1}^{k}(1-h^{\lambda_i}u^{k-i})}
{\displaystyle\prod_{j=0}^{k-1}(1-hu^j)}F_\mu.
}
\tag{14}
\]
Here \(e_k=x_1\cdots x_k\) supplies the determinant shift in \(k\) variables, and the numerator is precisely the first-column factor in \(c'_\lambda/c'_\mu\). Equation (14) is an exact coefficient identity over \(\mathbb Q(h,u)\); no positivity of its rational prefactor is asserted. Its \(k=2\) specialization is the normalized projection used in (6)--(11).
