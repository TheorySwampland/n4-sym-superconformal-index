# Amplification of a finite paired Pieri loop

Date: 2026-10-20. Keeping the finite Macdonald norm inside a one-box up/down loop cancels its one-body factor exactly, but the remaining row interactions can still have exponential size near the parameter boundary. A middle row of a staircase gives an explicit loop of modulus \(\exp[\pi^2/(2(\beta_1+\beta_2))+O(\log(\beta_1+\beta_2)^{-1})]\) at \(h=i e^{-\beta_1}\), \(u=-i e^{-\beta_2}\). This excludes a uniform polynomial bound in rank and inverse parameter gaps for the absolute local paired transfer. It does not bound or obstruct the complete signed thermal coefficient in [the positive-pressure criterion, equation (30)](corner-positive-pressure-criterion.md#a-sufficient-signed-thermal-estimate). The derivation awaits independent review.

## Finite normalization

Use ordinary Macdonald polynomials \(P_\lambda(h,u)\), \(Q_\lambda=b_\lambda P_\lambda\), with at most \(N\) rows. Their normalized finite Gram coefficient is

\[
g_{N,\lambda}=\frac{D_{N,\lambda}}{b_\lambda},
\qquad
D_{N,\lambda}
=\prod_{j=1}^N
\frac{(u^{N-j+1};h)_{\lambda_j}}
     {(hu^{N-j};h)_{\lambda_j}}.
\tag{1}
\]

The finite norm formula is recorded in [the finite thermal pairing](ward-hall-thermal-source.md). Write \(a^P_{\kappa\nu}\), \(a^Q_{\kappa\nu}\) for multiplication by \(p_1\) in the two bases. For an allowed addition \(\kappa=\nu+\mathbf1_i\), the one-box specializations of the Pieri formulas in [the Ward boundary estimate](ward-bound.md#elementary-multiplication-in-the-q-basis) are

\[
\begin{aligned}
a^P_{\kappa\nu}
&=\prod_{j<i}F(\nu_j-\nu_i,i-j),\\
a^Q_{\kappa\nu}
&=H_i(\nu_i)
\prod_{j>i}F(\nu_i-\nu_j+1,j-i),\\
F(a,d)
&=\frac{(1-h^a u^{d-1})(1-h^{a-1}u^{d+1})}
        {(1-h^a u^d)(1-h^{a-1}u^d)},\\
H_i(n)
&=\frac{1-h^{n+1}u^{N-i}}{1-h^n u^{N-i+1}}.
\end{aligned}
\tag{2}
\]

Let \(M_N\) be multiplication by \(p_1\), followed by specialization to \(N\) variables, and let \(A_N\) be its degree-lowering adjoint for the finite bilinear Gram form (1). This is the usual adjoint at positive real parameters and its rational continuation elsewhere. Its reverse-edge coefficient is

\[
(A_N)_{\nu\kappa}
=a^P_{\kappa\nu}\frac{g_{N,\kappa}}{g_{N,\nu}}
=a^Q_{\kappa\nu}\frac{D_{N,\kappa}}{D_{N,\nu}}.
\tag{3}
\]

Thus the selected closed history \(\nu\to\kappa\to\nu\) in \(A_NM_N\) has weight

\[
w_{N,i}(\nu)
=\frac{D_{N,\kappa}}{D_{N,\nu}}
  a^P_{\kappa\nu}a^Q_{\kappa\nu}.
\tag{4}
\]

The exact ratio

\[
\frac{D_{N,\kappa}}{D_{N,\nu}}
=\frac{1-h^{\nu_i}u^{N-i+1}}
       {1-h^{\nu_i+1}u^{N-i}}
=H_i(\nu_i)^{-1}
\]

cancels the one-body factor before any estimate. Consequently

\[
\boxed{
w_{N,i}(\nu)
=\prod_{j<i}F(\nu_j-\nu_i,i-j)
 \prod_{j>i}F(\nu_i-\nu_j+1,j-i).
}
\tag{5}
\]

Equivalently, the unnormalized insertion is \(D_{N,\kappa}a^P_{\kappa\nu}a^Q_{\kappa\nu}=D_{N,\nu}w_{N,i}(\nu)\). For \(N=1\), both products in (5) are empty and the loop weight is exactly one.

## Staircase evaluation

Take

\[
N=2L+1,\qquad
\nu=(N,N-1,\ldots,1),\qquad i=L+1.
\tag{6}
\]

The chosen addition is legal. All row gaps equal their distances, so

\[
w_L=\prod_{d=1}^L F(d,d)F(d+1,d).
\tag{7}
\]

Put

\[
h=iA,\quad u=-iB,\quad
A=e^{-\beta_1},\quad B=e^{-\beta_2},\quad
x=AB=e^{-s},\quad s=\beta_1+\beta_2.
\]

Direct substitution gives

\[
\begin{aligned}
F(d,d)
&=\frac{(1-iA x^{d-1})(1+B^2x^{d-1})}
        {(1-x^d)(1+iB x^{d-1})},\\
F(d+1,d)
&=\frac{(1+A^2x^{d-1})(1+iB x^d)}
        {(1-x^d)(1-iA x^d)}.
\end{aligned}
\tag{8}
\]

The complex factors telescope over \(d\). Hence

\[
\boxed{
w_L
=E_L\frac{(-A^2;x)_L(-B^2;x)_L}{(x;x)_L^2},
\qquad
E_L=\frac{1-iA}{1-iA x^L}
    \frac{1+iB x^L}{1+iB}.
}
\tag{9}
\]

The endpoint factor obeys \(1/2\le |E_L|\le2\), uniformly in \(A,B,L\). In the equal-radius case \(A=B=R=e^{-\beta}\), it has modulus one, and (9) becomes the exact identity

\[
\boxed{
|w_L|=\prod_{d=1}^L\coth^2(d\beta).
}
\tag{10}
\]

No absolute value has been taken inside an individual Pieri factor in deriving (9) or (10).

## Quantitative lower bound

As \(s\downarrow0\), choose

\[
L=\left\lceil s^{-1}\log s^{-1}\right\rceil.
\tag{11}
\]

Uniformly for \(\beta_1,\beta_2>0\) with sum \(s\),

\[
\boxed{
\log|w_L|=\frac{\pi^2}{2s}
 +O\!\left(\log s^{-1}\right).
}
\tag{12}
\]

To prove this, write \(a_j=2\beta_j/s\in(0,2)\). Each numerator logarithm in (9) is a sum of
\(\log(1+e^{-s(n+a_j)})\), \(0\le n<L\). Integral comparison, uniform for \(0\le a_j\le2\), gives

\[
\sum_{n=0}^{L-1}\log(1+e^{-s(n+a_j)})
=\frac1s\int_0^\infty\log(1+e^{-t})\,dt+O(1).
\]

The denominator satisfies

\[
-\sum_{d=1}^L\log(1-e^{-sd})
=\frac1s\int_0^\infty-\log(1-e^{-t})\,dt
 +O(\log s^{-1}).
\]

The truncation tails are \(O(e^{-sL}/s)=O(1)\). The two integrals are respectively \(\pi^2/12\) and \(\pi^2/6\), as follows by integrating their geometric expansions. Together with the bounded endpoint factor, these estimates prove (12). In particular, (10) yields

\[
\beta\log|w_L|\longrightarrow\frac{\pi^2}{4}
\qquad (s=2\beta).
\tag{13}
\]

Let \(\|\cdot\|_{A,B}\) denote the joint Taylor coefficient norm in \(h,u\). The denominators in (5) have strictly positive total monomial degree, so these rational functions are holomorphic on the strict bidisk. Evaluation therefore gives

\[
\|w_L\|_{A,B}\ge |w_L(iA,-iB)|.
\tag{14}
\]

The rank in (11) is only \(O(s^{-1}\log s^{-1})\). Thus (12)–(14) exclude every bound of the form

\[
\|w_{N,i}(\nu)\|_{A,B}
\le C N^a(1-A)^{-b}(1-B)^{-c}
\tag{15}
\]

with fixed constants and exponents, uniformly in rank, partition, and strict radii. The equal-radius sequence already suffices for this conclusion. The same contradiction holds along any unequal-radius sequence for which both inverse gaps grow polynomially in \(s^{-1}\).

For fixed parameters, repeating the same selected edge in the alternating word \((A_NM_N)^k\) gives the individual closed-history weight \(w_L^k\). Any majorant that takes absolute values of these histories separately consequently includes \(|w_L|^k\). This statement concerns the specified alternating word; it does not identify its histories or their combinatorial coefficients with those of a normally ordered thermal expansion. In a normally ordered \(p_1^r\) insertion, all additions occur before all removals, so the same edge cannot be bounced repeatedly as in \((A_NM_N)^k\). A complete horizontal or column packet may cancel the exceptional local edge; no complete finite packet was tested here.

## Physical scale and scope

The unequal-radius witness is compatible with the native parameters on the radius tuple of [the positive-pressure criterion](corner-positive-pressure-criterion.md). With \(\eta=\theta^{-\kappa}\), \(\kappa>1\), choose

\[
\beta_1=\frac c\theta,\qquad
\beta_2=\frac\eta2.
\]

Use the native convention \((h,u)=(t_{\rm orig}u_{\rm orig}w,t_{\rm orig})\). The original variables
\[
t_{\rm orig}=-iB,\qquad
u_{\rm orig}=B,\qquad
w=-A/B^2
\]
give exactly \((h,u)=(iA,-iB)\). Their radii are \(Q=U=B\) and \(|w|=e^{\eta-c/\theta}=W<1\), as required. Formula (12) then gives

\[
\log|w_L|
=\frac{\pi^2}{2(c/\theta+\eta/2)}+O(\log\theta)
=\frac{\pi^2}{2c}\theta+o(\theta).
\tag{16}
\]

The conclusion is limited to the absolute local paired up/down transfer after the finite normalization has been retained. A commutator subtraction, normal ordering, or a sum over base partitions can cancel this local contribution. No lower bound for the actual covariant Ward generator on its prescribed orbit is established.

In particular, this does **not** contradict equation (30) of the positive-pressure criterion. Its prefactor \(A_{\theta,N}\) is allowed to depend on the fixed radii and rank; at fixed \(\theta\), the local amplification is finite, and its existence alone says nothing about the large-rank quadratic pressure. The complete signed coefficients \(H_{N,r}\), including their thermal trace and source combinatorics, remain unbounded by this argument.
