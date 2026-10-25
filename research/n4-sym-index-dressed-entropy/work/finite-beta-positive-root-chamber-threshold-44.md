# Exact positive-root chamber threshold

Date: 2026-10-25. Batch 44. For every fixed ordered two-color word, the stationary equation has exactly one positive-real-root configuration up to common scaling if and only if an explicit finite set of prefix inequalities holds. The adjacent word minimizes the resulting coupling threshold, but other words can attain the same threshold. This gives a reusable large-real-coupling chamber construction without eliminating the other stationary branches. It does not identify continuation from a zero-coupling word across the intervening exceptional locus or prove nonzero-frequency Bloch stability.

The proof is a direct strict-concavity argument for the complete \(l\)-particle force. It uses no computation or scan.

## Ordered force and gap variable

Fix \(n\) labels of color \(A\), \(k\) labels of color \(B\), and \(l=n+k\). Give them the ordered positions

\[
w_i=e^{x_i},\qquad x_1<\cdots<x_l,
\qquad \sum_{i=1}^l x_i=0,
\tag{1}
\]

where the centering fixes common root scaling. Let

\[
h_i=\begin{cases}k,&i\text{ has color }A,\\-n,&i\text{ has color }B,\end{cases}
\qquad
H_m=\sum_{i=1}^m h_i,
\qquad g_m=x_{m+1}-x_m>0.
\tag{2}
\]

The complete stationary force is

\[
\sum_{j\ne i}\coth\frac{x_i-x_j}{2}=-\lambda h_i.
\tag{3}
\]

No interaction has been dropped in passing from the polynomial equation to (3). For real \(\lambda\), define

\[
\Phi_\lambda(x)=
2\sum_{i<j}\log\left(2\sinh\frac{x_j-x_i}{2}\right)
+\lambda\sum_i h_i x_i.
\tag{4}
\]

Its gradient is the left side of (3) plus \(\lambda h\). On the centered hyperplane, its Hessian satisfies

\[
\delta^2\Phi_\lambda[x](v,v)
=-\frac12\sum_{i<j}
\operatorname{csch}^2\frac{x_j-x_i}{2}
(v_j-v_i)^2<0
\tag{5}
\]

for every nonzero centered real vector \(v\). Thus \(\Phi_\lambda\) is strictly concave in each ordered chamber.

## Necessary and sufficient prefix inequality

Sum (3) over the first \(m\) indices. All interactions internal to that prefix cancel. The remaining terms are strictly smaller than minus one, giving the necessary inequalities

\[
\boxed{\lambda H_m>m(l-m),\qquad 1\le m<l.}
\tag{6}
\]

For sufficiency, use
\(2\log(2\sinh(d/2))=d+2\log(1-e^{-d})\). The exact gap form of (4) is

\[
\Phi_\lambda(g)=
\sum_{m=1}^{l-1}\bigl[m(l-m)-\lambda H_m\bigr]g_m
+2\sum_{i<j}\log\left(1-
e^{-(g_i+\cdots+g_{j-1})}\right).
\tag{7}
\]

If (6) holds, every coefficient in the first sum is strictly negative. The second sum is nonpositive. Hence \(\Phi_\lambda\to-\infty\) whenever the total gap tends to infinity. It also tends to \(-\infty\) at every finite collision boundary because a logarithmic pair term diverges there. Therefore it attains its maximum at an interior point. Strict concavity makes that maximum unique; its gradient vanishes and gives (3).

Conversely, if any inequality in (6) fails, the summed force already rules out a stationary point. Equivalently, the derivative of (7) in that gap direction is positive: the corresponding sum of \(\coth\) terms is strictly larger than \(m(l-m)\). Equality in (6) therefore does not supply a missing limiting interior solution.

For positive \(\lambda\), a chamber can contain a solution only if all \(H_m>0\). In that case define

\[
\boxed{
\Lambda_{\rm word}=
\max_{1\le m<l}\frac{m(l-m)}{H_m}.
}
\tag{8}
\]

The complete conclusion is

\[
\boxed{
\text{A positive-root solution in the specified ordered chamber exists}
\iff\lambda>\Lambda_{\rm word},
}
\tag{9}
\]

and it is unique up to common scaling. A word with some \(H_m\le0\) has no such solution for positive \(\lambda\). The nondegenerate real Hessian also gives real-analytic dependence of this chamber solution on \(\lambda\) throughout \((\Lambda_{\rm word},\infty)\).

## Adjacent word

For the adjacent ordering \(A^nB^k\),

\[
H_m=\begin{cases}km,&m\le n,\\n(l-m),&m\ge n.\end{cases}
\tag{10}
\]

Consequently

\[
\boxed{
\Lambda_{\rm adj}=
\max\left\{\frac{l-1}{k},\frac{l-1}{n}\right\}
=\frac{l-1}{\min(n,k)}.
}
\tag{11}
\]

If a different word has \(a_m\) minority labels among its first \(m\) positions, then \(H_m=l a_m-nm\). Since \(a_m\le\min(m,n)\), the adjacent word maximizes every prefix value. It therefore minimizes the threshold among ordered words for which all prefixes are positive.

This extremality is not an exclusive characterization. For \((n,k)=(3,5)\), the adjacent threshold is \(7/3\), and the different ordered word \(AABABBBB\) also attains \(7/3\). Its prefix sums are \(5,10,7,12,9,6,3\); their ratios in (8) are all at most \(7/3\). The theorem asserts one solution in each such chamber, not one solution across all words.

## Scope for the cell problem

The root configuration remains real and positive only in the large-real-coupling domain just specified. Its centered stationary Hessian has no kernel there, by (5). These conclusions supply an exact chamber anchor and an explicit threshold for every population pair.

They do not connect that anchor to a particular branch at \(\lambda=0\), where the roots lie on a regular polygon rather than on the positive ray. They also do not cross \(\lambda=1\) in general: the adjacent threshold (11) is usually strictly larger than one. Finally, a nondegenerate stationary Hessian is the zero-frequency statement; the full Bloch pencil at nonzero frequency remains an additional spectral problem.
