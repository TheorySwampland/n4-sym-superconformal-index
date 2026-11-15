# Mixed background and normal extension

The mixed TT background has a useful property beyond its vanishing scalar RR Gram term: **its local rest-frame value is independent of every smooth off-shell extension of the polarization section that agrees on the massive shell**. This removes the normal-derivative ambiguity from that particular local coefficient. It does not remove the directional RR derivatives or determine a covariant mass from one momentum value.

The calculation uses the specified raw differential operator in [the covariant-background note](konishi-covariant-background.md), with its TT ordering. It introduces no new string-field prescription or spectral input.

## Shell defect

Let $q=-p^2$, $m^2=4/\alpha'$, and $\chi=q-m^2$. Write

\[
\mathsf U=A^{PQ}\partial_P\partial_Q+B^Q\partial_Q+W,
\qquad
A_{PQ}=\frac{k}{70}\left[p^2J_{PQ}+29T\eta_{PQ}
-5\bigl(p_P(Jp)_Q+p_Q(Jp)_P\bigr)\right],
\tag{1}
\]

where $k=f^2/16$, $T=p\cdot Jp$, $J=\operatorname{diag}(0,1_4,-1_4,0)$, and $W$ contains no momentum derivative. The spin coefficient is

\[
B_Q=-H_{PQMN}p^N\mathsf J^{PM},
\qquad \mathsf J=\mathsf J_L+\mathsf J_R.
\tag{2}
\]

For any smooth state-valued $v(p)$, the product rule gives the exact defect of restriction to the shell:

\[
\left.\mathsf U(\chi v)\right|_{\chi=0}
=\left[-2\operatorname{tr}_{\eta}A-2B\cdot p\right]v
-4(Ap)^P\partial_Pv.
\tag{3}
\]

This identity retains the derivative of $\chi$ twice. Merely observing that $\chi=0$ would incorrectly discard all three terms.

The explicit contractions are

\[
Ap=\frac{k}{35}\left[2qJp+12Tp\right],
\qquad
\operatorname{tr}_{\eta}A=4kT,
\qquad
B\cdot p=-\frac{4k}{5}p_P(Jp)_M\mathsf J^{PM}.
\tag{4}
\]

At $p_*=(m,\mathbf0)$ one has $T=0$ and $Jp_*=0$, so all terms in (3) vanish:

\[
\boxed{\left.\mathsf U(\chi v)\right|_{p_*}=0.}
\tag{5}
\]

Any two smooth sections that agree on $q=m^2$ differ locally by $\chi v$: $d\chi$ is nonzero near the massive rest point, so the elementary smooth division lemma applies componentwise. Consequently (5) proves equality of their local background images at rest, before taking a scalar matrix element. Multiplication by a common canonical dual does not change this conclusion. The zeroth-order $W$ term also vanishes on their difference.

This statement is stronger than checking the particular factor $s=m^2/q$. It covers matrix-valued normal frame changes and normal derivatives of the inverse-picture representative, provided the two representatives agree on the shell and the same raw operator (1)–(2) is being transformed.

## Tangential evaluation

Directly at rest,

\[
A^{0P}=0,\qquad B^0=0,\qquad
A^{ij}=-\frac{km^2}{70}J_{ij}.
\tag{6}
\]

The identity $B^0=0$ follows because $H_{P0M0}$ is symmetric in the two current indices $P,M$. The second derivative of a shell-restricted section is related to its fixed-$p^0$ second derivative by

\[
\partial_i\partial_j u\bigl(E(\mathbf p),\mathbf p\bigr)\big|_0
=\partial_i\partial_j u(p_*)
+\frac{\delta_{ij}}m\partial_0u(p_*),
\qquad E(\mathbf p)=\sqrt{m^2+\mathbf p^2}.
\tag{7}
\]

The extra term contracts to zero because $\sum_iA^{ii}=0$. Thus the local mixed coefficient may be evaluated entirely from the on-shell rotationless-boost section, including its physical momentum-dependent reflection. No separate normal derivative is needed for that evaluation.

For the RR scalar canonical factor $s=m^2/q$, $s=1$ on the shell. Equation (5) therefore recovers the already calculated zero mixed scalar-Gram correction without selecting that radial extension as physically preferred. The self-null background does not obey the traceless condition in (6); the conclusion cannot be transferred to it.

## Radial action away from rest

The normal defect does not vanish at a generic massive momentum. On a scalar radial coefficient $F(q)$ multiplying a fixed internal vector,

\[
\boxed{
\mathsf U_{\rm CM+spin}F(q)
=-\frac{8k}{7}qT F''(q)
+\left[-8kT+\frac{8k}{5}p_P(Jp)_M\mathsf J^{PM}\right]F'(q).
}
\tag{8}
\]

Here $A(p,p)=-2kqT/7$ supplies the second derivative. Substituting $F=m^2/q$ reproduces the orbital and spin terms in the existing [Gram-conjugation result](konishi-gram-conjugation.md). Equation (8) also gives a direct obstruction to treating the uncompressed background as an intrinsic differential operator on the flat mass shell: a section vanishing on that shell can have a nonzero image at generic momentum.

The rest-point simplification is therefore local. A covariant scalar kinetic extraction still needs the full canonical field dictionary and wavefunction operator, including the off-diagonal polarization image. It cannot be inferred by discarding (8) throughout momentum space or by adding a fitted curvature constant.

## Result boundary

The normal extension is no longer an independent gap in the **local mixed rest coefficient**. The companion [directional RR calculation](rr-directional-frame.md) evaluates the remaining boost and canonical-dual contraction and finds a nonzero term $-44k/135$. The global scalar-field identification, the self-null dictionary, and the relation to a thermal response remain separate steps. Nothing here supplies a bound for the continued thermal correlator.
