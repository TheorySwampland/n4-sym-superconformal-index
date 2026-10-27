# Grand canonical particle–hole identity and the scalar tail

Date: 2026-10-27. Batch 64. The dressed finite-head packet from [batch 63](scalar-physical-particle-hole-duality-63.md) has an exact grand chemical duality. Dividing by the grand vacuum factor removes its particle–hole prefactor, but this division mixes canonical ranks. Keeping a finite whole-level cutoff instead gives the exact rank change \(N\mapsto M-N\). A scalar-vacuum coefficient shows why that cutoff cannot be imposed using the transverse truncation alone.

All source identities below are through original degree \(H\le K\le L\). The head is \(\{0,\ldots,L-1\}\), and
\[
\mathscr T:(x,u,v,p,q)\mapsto(x^{-1},p,q,u,v),
\qquad
pq=xuv,
\qquad E_j=\frac{j(j-1)}2.
\]
The chemical variable \(z\) is independent of the original physical fugacities.

## Head and tail factor

Use the exact Euler-dressed packet
\[
\widehat{\mathscr O}_S
=(u;u)_\infty(v;v)_\infty\,\mathscr B_S(h),
\qquad
\widehat{\mathscr O}_S
=\mathscr T\widehat{\mathscr O}_{S^c}.
\tag{1}
\]
Define the head polynomial
\[
\mathcal H_L(z;\mathbf f)
=\sum_{S\subseteq\{0,\ldots,L-1\}}
z^{|S|}x^{\sum_{j\in S}j}\,
\widehat{\mathscr O}_S(\mathbf f),
\qquad \mathbf f=(x,u,v,p,q).
\tag{2}
\]
Complementing the occupied head gives
\[
\boxed{
\mathcal H_L(z;\mathbf f)
=z^Lx^{E_L}
\mathcal H_L(z^{-1};\mathscr T\mathbf f).
}
\tag{3}
\]
Every source coefficient is retained before this finite sum.

On the original interior scalar domain \(|x|<1\), the complete grand trace is
\[
\boxed{
\widehat{\mathcal G}_\infty(z;\mathbf f)
=\mathcal H_L(z;\mathbf f)
\prod_{j=L}^\infty(1+zx^j).
}
\tag{4}
\]
The tail has no source insertion after finite-head localization. It is still needed for canonical coefficient extraction.

If \(\mathcal G=(u;u)_\infty(v;v)_\infty\operatorname{PE}[g]\) is the dressing of batch 63 and \(P_n\) is the original scalar-normalized numerator, the same grand trace is
\[
\widehat{\mathcal G}_\infty(z;\mathbf f)
=
\sum_{n\ge0}
\frac{z^n x^{E_n}}{(x;x)_n}\,
\mathcal G P_n.
\tag{5}
\]
For this algebraic grand sum, extend the zero-rank term by
\(P_0=\operatorname{PE}[-g]\); this keeps the common SU subtraction. Thus its dressed zero-rank term is \((u;u)_\infty(v;v)_\infty\). No zero-rank convention affects the positive-rank coefficient sought here.

## Exact vacuum-normalized identity

Let
\[
V_L(z;x)=\prod_{j=0}^{L-1}(1+zx^j),
\qquad
\mathcal F_L(z;\mathbf f)
=\frac{\mathcal H_L(z;\mathbf f)}{V_L(z;x)}.
\tag{6}
\]
The vacuum head has the same prefactor as (3), so
\[
\boxed{
\mathcal F_L(z;\mathbf f)
=\mathcal F_L(z^{-1};\mathscr T\mathbf f).
}
\tag{7}
\]
This is an exact meromorphic identity in the chemical variable, coefficientwise in the source prefix. It is independent of how many uninvolved tail levels are retained.

In the interior domain, (4) can therefore be written
\[
\widehat{\mathcal G}_\infty(z;\mathbf f)
=
\left[\prod_{j=0}^\infty(1+zx^j)\right]
\mathcal F_L(z;\mathbf f).
\tag{8}
\]
Equation (7) is the form in which the grand particle–hole prefactor cancels. However, the original rank-\(N\) numerator uses the coefficient of the product in (8), not the coefficient of \(\mathcal F_L\). Dividing out the grand vacuum has convolved canonical ranks.

The transformed scalar has modulus greater than one when the original scalar is interior. The infinite tail product on that side cannot be substituted as the same convergent product. Equation (7) uses only a finite rational head denominator and makes no such continuation claim.

## A finite whole-level cutoff

For a cutoff \(M\ge L\), retain levels \(0,\ldots,M-1\):
\[
\widehat{\mathcal G}_{M,L}(z;\mathbf f)
=\mathcal H_L(z;\mathbf f)
\prod_{j=L}^{M-1}(1+zx^j).
\tag{9}
\]
Complementing the tail as well as the head gives the polynomial identity
\[
\boxed{
\widehat{\mathcal G}_{M,L}(z;\mathbf f)
=z^Mx^{E_M}
\widehat{\mathcal G}_{M,L}(z^{-1};\mathscr T\mathbf f).
}
\tag{10}
\]
Consequently
\[
[z^N]\widehat{\mathcal G}_{M,L}(z;\mathbf f)
=
x^{E_M}\,
\mathscr T\!\left(
[z^{M-N}]\widehat{\mathcal G}_{M,L}(z;\mathbf f)
\right).
\tag{11}
\]
Changing the chemical fugacity by a nonzero scalar monomial changes scalar weights but not the exchange of the two chemical degrees. Choosing a self-dual chemical value likewise evaluates a sum of ranks rather than isolating rank \(N\).

To preserve the canonical rank under (11), one needs \(M=2N\). At macroscopic source degree, the requirements
\[
M\ge L\ge K\asymp N^2
\]
exclude that choice. Vacuum normalization cancels the grand prefactor only by the rank convolution in (8); a finite cutoff keeps canonical coefficients but retains the rank displacement.

## The cutoff already changes the scalar vacuum

The failure of a finite whole-level cutoff is visible at original transverse degree zero. Then every dressed packet equals one, and
\[
\left.\widehat{\mathcal G}_{M,L}(z)\right|_{H=0}
=\prod_{j=0}^{M-1}(1+zx^j).
\]
For \(1\le N\le M\), the finite \(q\)-binomial identity gives
\[
\boxed{
(x;x)_Nx^{-E_N}
[z^N]\left.\widehat{\mathcal G}_{M,L}(z)\right|_{H=0}
=
\frac{(x;x)_M}{(x;x)_{M-N}}
=
\prod_{j=M-N+1}^{M}(1-x^j).
}
\tag{12}
\]
The original scalar-normalized vacuum is one. In contrast, the right side of (12) has coefficient \(-1\) at \(x^{M-N+1}\). Thus a finite whole-level cutoff changes the original coefficient array already at \(H=0\), regardless of how large the source head is.

Agreement even on the vacuum scalar window \(0\le a\le A\) requires
\(M-N+1>A\). In particular, the choice \(M=2N\) cannot preserve a quadratic scalar window. This is a concrete boundary obstruction, not an estimate of the physical entropy.

Equations (3), (7), and (10) provide exact grand chemical identities. They leave two distinct canonical requirements: the tail bath in (8) and the rank exchange in (11). Neither is removed by choosing a chemical fugacity while retaining the original fixed-rank coefficient problem.
