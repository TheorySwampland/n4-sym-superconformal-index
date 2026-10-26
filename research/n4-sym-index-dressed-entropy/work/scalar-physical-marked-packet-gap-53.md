# Physical marked-packet pressure gap

Date: 2026-10-27. Batch 53. A compatible packet of marks of the actual two-scalar index has positive quadratic pressure after the full gauge kernel has been applied, while its physical zero mark has zero pressure. The marks have total gauge degree \(O(N^2)\), are Weyl invariant, and have modulus at most one on the gauge torus. The positive marked pressure can already be retained in a fixed \(O(N^2)\) window of the original scalar and transverse charges.

This strengthens the [source-to-index obstruction](scalar-crossing-current-coefficient-norm-52.md): the loss here occurs between actual post-kernel marked values and the physical zero mark, not merely between an unprojected Fock source and its gauge integral. Every mark is pulled back compatibly through the complete signed string formula. Thus completing the partition sum does not provide a general subexponential comparison from a full marked packet to its zero mark.

The example uses an exact face of the original source. It is not a failure of pressure capture on that face, whose zero pressure is already captured, and it does not prove a marked-pressure gap at the interior transverse benchmark. A more restricted packet or a comparison using additional information about the actual interior source remains possible.

The [entry](../ENTRY.md) was reread in full. The Markdown style skill is used. The inputs are the original SU gauge integral, the exact two-scalar formula in [scalar-module.md](scalar-module.md), and the [complete scalar string identity](scalar-chain-continuation.md). The argument below is a direct asymptotic construction; no numerical scan or independent verification is used.

## Actual source and compatible mark

Take the physical semigroup face \(v=p=q=0\), equivalently the original coefficient sector \(a_3=a_4=0\). Keep \(x=x_1\) and \(u=x_2\) independent. The exact single-letter function is

\[
f=x+u-xu,
\qquad f_m=x^m+u^m-(xu)^m.
\tag{1}
\]

Put \(n=N^2\), \(D_N(x)=\prod_{j=2}^N(1-x^j)\), and write the normalized gauge integrand as

\[
\mathscr K_N(x,u;z)
=\frac{D_N(x)}{N!}
\prod_{i\ne j}(1-z_i/z_j)
\operatorname{PE}[f\chi_{\rm adj}(z)].
\tag{2}
\]

It is a symmetric function of \(z_1,\ldots,z_N\) and is invariant under their common rescaling. Ratio-invariant Haar integration agrees between \(U(N)\) and \(SU(N)\), so

\[
M_{N,0}(x,u)=\operatorname{CT}_z\mathscr K_N(x,u;z)
=P_N^{SU}(x,u).
\tag{3}
\]

For a balanced integer vector \(\nu\in\mathbb Z^N\), \(\sum_i\nu_i=0\), set

\[
M_{N,\nu}(x,u)
=\operatorname{CT}_z[z^{-\nu}\mathscr K_N(x,u;z)].
\tag{4}
\]

The same value results from the Weyl-invariant mark

\[
W_\nu(z)=\frac1{N!}\sum_{\sigma\in S_N}z^{-\sigma\nu},
\qquad |W_\nu(z)|\le1\quad(z\in\mathbb T^N).
\tag{5}
\]

Thus no large normalization of the insertion is responsible for a large marked value. This is a mark of the unchanged physical source, not a different matrix model. The complete string identity applies to the common symmetric insertion \(W_\nu\operatorname{PE}[g\chi_{\rm adj}]\). Its value on every string composition is the pullback of that same insertion. Equation (4) therefore includes the full signed composition assembly, rather than an independently chosen mark in one residue term.

## Positive rate after the gauge kernel

Choose strict complex fugacities

\[
x_0=\frac{1+i}{2},
\qquad u_0=\frac{3(1+i)}5.
\tag{6}
\]

Their moduli are \(a=1/\sqrt2\) and \(b=3\sqrt2/5\), both below one. Since \(x_0u_0=3i/5\),

\[
f_1(x_0,u_0)=\frac{11}{10}+\frac i2,
\qquad \operatorname{Re}(f_1-1)=\frac1{10}.
\tag{7}
\]

Let

\[
\rho(\theta)=\frac{1+\tfrac12\cos\theta}{2\pi}.
\tag{8}
\]

This smooth density is strictly positive. Its Fourier coefficients satisfy \(\rho_1=\rho_{-1}=1/4\) and \(\rho_m=0\) for \(|m|\ge2\). Choose \(N\) gauge angles at its equally spaced quantiles, and denote the resulting torus point by \(z^{(N)}\).

The exact plethystic exponent in (2) gives

\[
\frac1n\log\left|
\operatorname{PE}[f\chi_{\rm adj}](z^{(N)})\right|
\longrightarrow
\sum_{m\ge1}\frac{\operatorname{Re}f_m}{m}|\rho_m|^2.
\tag{9}
\]

The sum converges absolutely at (6). The adjoint singlet subtraction contributes only \(O(1)\) to its logarithm. For the Haar factor,

\[
\frac1n\log\prod_{i\ne j}|1-z_i^{(N)}/z_j^{(N)}|
\longrightarrow-\sum_{m\ge1}\frac{|\rho_m|^2}{m}.
\tag{10}
\]

Here the quantile spacings are uniformly comparable to \(|i-j|/N\). After truncating the logarithmic kernel near the diagonal, ordinary Riemann convergence applies. The discarded near-diagonal sum is bounded uniformly by \(C\epsilon(1+|\log\epsilon|)+O(\log N/N)\), which tends to zero after \(N\to\infty\) and then \(\epsilon\downarrow0\). This proves (10) without assuming convergence of a singular Riemann sum. The limiting logarithmic kernel has Fourier coefficients \(-1/m\), giving the displayed expression.

The factor \(D_N(x_0)\) tends to a nonzero limit, and \(\log N!=o(n)\). Combining (7)–(10) yields the positive rate of the full normalized kernel:

\[
\boxed{
\lim_{N\to\infty}\frac1n
\log|\mathscr K_N(x_0,u_0;z^{(N)})|
=\frac1{10}\left(\frac14\right)^2
=\frac1{160}.
}
\tag{11}
\]

The Haar factor, scalar factor, and complete signed matter source are all present in (11).

The mechanism exists at any prescribed strict transverse modulus \(t\in(0,1)\). For example, take

\[
x_t=1-\frac{3t^2}{4}+it\sqrt{1-\frac{9t^2}{16}},
\qquad u_t=1-\overline{x_t}.
\tag{11a}
\]

Then \(|x_t|^2=1-t^2/2<1\), \(|u_t|=t\), and \(\operatorname{Re}(f_1-1)=t^2/4\). The same density gives rate \(t^2/64>0\). The fixed values (6) are used below only to keep one explicit constant throughout.

## A compact gauge-mark packet captures this rate

Choose a fixed \(\eta>0\) sufficiently small that

\[
e^{2\eta}\max\{|x_0|,|u_0|,|x_0u_0|\}<1.
\]

The exact product in (2) is holomorphic on the product annulus \(e^{-\eta}\le|z_i|\le e^\eta\). Every root factor has a uniform nonzero denominator there. Consequently

\[
\sup_{e^{-\eta}\le|z_i|\le e^\eta}
|\mathscr K_N(x_0,u_0;z)|\le e^{C_0 n}
\tag{12}
\]

for a fixed \(C_0\) and all sufficiently large \(N\). Cauchy's estimate on the separately chosen inner or outer circles gives

\[
|M_{N,\nu}(x_0,u_0)|\le e^{C_0n-\eta\|\nu\|_1}.
\tag{13}
\]

For any fixed \(R\), the sum of these bounds over \(\|\nu\|_1>Rn\) is at most

\[
e^{(C_0-\eta R/2)n}
\left(\sum_{m\in\mathbb Z}e^{-\eta|m|/2}\right)^N.
\tag{14}
\]

Choose \(R>2(C_0+1)/\eta\). Then this tail is exponentially negligible relative to (11). The number of integer vectors with \(\|\nu\|_1\le Rn\) is at most \(\exp[O_R(N\log N)]\); unbalanced vectors have zero coefficient. Fourier reconstruction at \(z^{(N)}\), followed by the triangle inequality, proves

\[
\boxed{
\liminf_{N\to\infty}\frac1n
\log\max_{\substack{\sum_i\nu_i=0\\\|\nu\|_1\le Rn}}
|M_{N,\nu}(x_0,u_0)|
\ge\frac1{160}.
}
\tag{15}
\]

This is a statement about the post-kernel marked values themselves. It is not inferred from a large unprojected source norm. It holds through every sufficiently large rank, with a possibly rank-dependent mark in the one fixed intensive packet.

## Original-charge window for the marked coefficient

Expand the actual marked numerator in the two active original charges:

\[
M_{N,\nu}(x,u)=\sum_{A,B\ge0}m_{N,\nu}(A,B)x^A u^B.
\tag{16}
\]

Choose fixed radii \(a<a_1<1\), \(b<b_1<1\). The Haar integral representation, \(|z^{-\nu}|=1\) on its torus, and the absolute plethystic bound give

\[
\sup_{|x|\le a_1,\ |u|\le b_1}
|M_{N,\nu}(x,u)|\le e^{C_1n},
\tag{17}
\]

uniformly in every \(\nu\). Hence

\[
|m_{N,\nu}(A,B)|a^A b^B
\le e^{C_1n}(a/a_1)^A(b/b_1)^B.
\tag{18}
\]

A sufficiently large fixed \(S\) makes the sum of (18) over \(A+B>Sn\) exponentially negligible relative to (15), uniformly in the mark. Only polynomially many \((A,B)\) remain. Thus, for fixed finite \(R,S\),

\[
\boxed{
\liminf_{N\to\infty}\frac1n
\log\max_{\substack{\sum_i\nu_i=0,\ \|\nu\|_1\le Rn\\
                    A,B\ge0,\ A+B\le Sn}}
|m_{N,\nu}(A,B)|a^A b^B
\ge\frac1{160}.
}
\tag{19}
\]

No charge is reindexed: these are \((a_1,a_2,a_3,a_4)=(A,B,0,0)\), with an auxiliary gauge mark recorded separately. At a scalar boundary regulator \(r_N=e^{-\kappa/n}\), eventually \(r_N>a\). Replacing the scalar coefficient weight \(a^A\) in (19) by \(r_N^A\) only increases the norm. Thus the same marked lower rate holds in that fixed original-charge window at the boundary radius and transverse radius \(b\).

## The physical zero mark has zero rate

The exact face formula gives

\[
P_N^U(x,u)
=\sum_{\ell=0}^N
\frac{u^\ell\prod_{j=N-\ell+1}^N(1-x^j)}{(u;u)_\ell},
\qquad
P_N^{SU}=\frac{1-u}{1-xu}P_N^U.
\tag{20}
\]

At scalar radius \(r_N=e^{-\kappa/n}\) and the fixed transverse radius \(b<1\), its full coefficient norm satisfies

\[
\|M_{N,0}\|_{r_N,b}
\le\frac{1+b}{1-r_Nb}\frac1{(b;b)_\infty}
\sum_{\ell=0}^N(2b)^\ell
=\exp[O_b(N)].
\tag{21}
\]

The scalar denominator inverse costs at most \(e^{O(N\log N)}\) at this regulator, so the original unnormalized physical index also has zero quadratic rate on this face. Its vacuum gives the matching zero lower rate. The comparison in (19)–(21) therefore contains a strictly positive quadratic gap between a compatible marked packet, already restricted to an original-charge window, and its physical zero mark.

The marked lower rate is not created by numerator normalization either. On the same prefix \(A+B\le Sn\), multiplication by \(D_N\) has coefficient norm at most \(2^{N-1}\) and only nonnegative scalar shifts. Hence the positive marked-prefix rate in (19) also forces a positive rate for the corresponding unnormalized marked index on that prefix. This observation preserves the original charge labels and costs \(o(n)\).

## Consequence for the proposed comparison

There cannot be a uniform estimate that bounds this full bounded-degree compatible marked packet by the physical zero-mark coefficient norm with only \(e^{o(N^2)}\) loss, even after the complete signed string assembly. Nor can such an estimate hold merely because all marks are Weyl invariant, come from one common insertion on every composition, or have modulus at most one on the unit gauge torus: all those properties hold here.

The companion [exact non-descent calculation](scalar-completed-packet-non-descent-53.md) isolates the corresponding algebraic issue for the actual long-string factor. The present argument adds a quadratic pressure gap for a concrete full marked packet; it does not claim that its maximizing mark is generated by one specified long-string factor at the interior benchmark.

The original pressure-capture problem remains narrower. It concerns the zero-mark index at the specified interior transverse radii, and this example has no escaping physical mass. A successful proof must identify a packet or a cancellation-preserving physical relation more restrictive than the complete bounded-degree marked family used above. The \(N!\) kernel upper bound and the \(e^{O(N^2/L)}\) long-factor bound remain valid, but neither supplies that missing post-projection relation.
