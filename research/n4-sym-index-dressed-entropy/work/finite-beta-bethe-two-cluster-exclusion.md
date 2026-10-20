# Excluding a dilute half-period Bethe cluster

Date: 2026-10-20. A noncoincident Bethe solution cannot consist of a large cluster in a thin dual annulus and at most \(N/8\) roots in its half-period translate. The statement is exact at every sufficiently large rank, uniformly for the physical regulator interval \(0\le\delta\le10^{-2}\), and in particular at \(\delta_N=\beta/N^2\).

The mechanism is an integer-label deficit. The interaction with \(k\) roots in the other cluster changes the large cluster's effective exponent from \(N-k\) to \(N-3k\). A uniform contraction makes equal labels modulo this smaller exponent force coincident roots. There are not enough distinct labels for \(N-k\) roots.

This excludes one concrete geometry of dilute complementary Bethe sectors. It does not show that every escaped root belongs to such a half-period annulus, and it does not bound arbitrary complementary residues. The new deduction awaits independent review.

## Exact half-period multiplier

Use the parameters \(Q,X_a,Y_a\), the physical regulator interval, and the exact modular multiplier of [the modular Bethe collar](finite-beta-modular-bethe-collar.md):

$$
\mathscr R(w)=-w\prod_{a=1}^3
\frac{\theta_Q(X_a/w)}{\theta_Q(X_aw)}
=-w e^{h(w)}.
\tag{1}
$$

Choose either square root \(Q^{1/2}\), and put

$$
\eta=Q^{-1/2},\qquad
U_a=X_aQ^{1/2},\qquad
V_a=Q^{1/2}/X_a,\qquad U_aV_a=Q.
\tag{2}
$$

Theta inversion, \(\theta_Q(z)=-z\theta_Q(z^{-1})\), applied to all three denominator factors in (1) gives

$$
\begin{aligned}
\mathscr R(\eta w)
&=\frac1{Q\eta^2w^2}
\prod_a\frac{\theta_Q(U_a/w)}{\theta_Q(V_a/w)}\\
&=w^{-2}\prod_a
\frac{\theta_Q(U_a/w)}{\theta_Q(U_aw)}.
\end{aligned}
\tag{3}
$$

The second equality uses \(\theta_Q(Q/z)=\theta_Q(z)\). Thus the half-period transport has the exact form

$$
\boxed{
\mathscr R(\eta w)=w^{-2}e^{k(w)},\qquad
k(w)=\sum_{n\ge1}
\frac{\sum_a(U_a^n-V_a^n)}{n(1-Q^n)}
(w^n-w^{-n}).
}
\tag{4}
$$

Both \(h\) and \(k\) are odd under \(w\mapsto w^{-1}\). There is no undetermined constant phase in (4): at \(w=1\) the product is one, so \(\mathscr R(\eta)=1\). Since \(\eta^{-1}=Q\eta\) and \(\mathscr R\) is \(Q\)-periodic, the same formula applies to cross ratios written with \(\eta^{-1}\).

Let

$$
\epsilon_0=e^{-\pi\sqrt{15}/2}.
$$

The exact transformed moduli yield

$$
\begin{aligned}
|U_1|&=\epsilon_0^{7/2}e^{-15\delta/4}<10^{-9},&
|U_2|=|U_3|&=\epsilon_0^{9/2}e^{15\delta/8}<10^{-11},\\
|V_1|&=\epsilon_0^{3/2}e^{15\delta/4}<1/8000,&
|V_2|=|V_3|&=\epsilon_0^{1/2}e^{-15\delta/8}<1/20.
\end{aligned}
\tag{5}
$$

Consequently both logarithmic series are analytic on a neighborhood of
\(10^{-1}\le|w|\le10\). In particular none of the individual multiplier factors has a zero or pole in the two-cluster domain used below.

Writing derivatives with respect to an additive logarithm, elementary geometric-series estimates give

$$
\boxed{
\sup_{|\operatorname{Re}z|\le\log10}
\left|\frac{d}{dz}h(e^z)\right|<0.03,
\qquad
\sup_{|\operatorname{Re}z|\le\log10}
\left|\frac{d}{dz}k(e^z)\right|<2.02.
}
\tag{6}
$$

For example each coefficient modulus \(a\) contributes at most

$$
\frac1{1-q_*}
\left(\frac{10a}{1-10a}
+\frac{a/10}{1-a/10}\right),
\qquad q_*=\frac1{400\cdot180000^2}.
\tag{7}
$$

For \(h\), use the six upper bounds in equation (8) of the collar note; their sum in (7) is less than \(0.027\). For \(k\), use the six bounds in (5); their sum is less than \(2.012\). The coarser constants in (6) leave a strict margin without relying on a Fourier cutoff.

## Two-cluster domain

Suppose there is a common nonzero scale \(w_{\mathrm c}\) and a partition of the \(N\) roots into \(n=N-k\) large-cluster roots and \(k\) satellite roots of the form

$$
w_i=w_{\mathrm c}e^{x_i},\qquad 1\le i\le n,
\qquad
\widetilde w_a=w_{\mathrm c}\eta e^{y_a},
\qquad 1\le a\le k,
\tag{8}
$$

with every \(x_i\) and every \(y_a\) having real part in one common interval of length \(\log10\). No restriction is imposed on their imaginary parts. Equivalently, after removing the indicated half-period factor, all root moduli have ratio at most ten.

Assume

$$
1\le k\le\frac N8.
\tag{9}
$$

This includes every fixed positive satellite count once \(N\) is large. The annuli in (8) are disjoint on the dual elliptic torus, since their radial separation is half of
\(-\log|Q|=5\pi\sqrt{15}/2\), much larger than \(\log10\).

For a large-cluster vertex, equations (1) and (4) give the exact Bethe multiplier

$$
A_i=(-1)^{n-1}
\exp\left[
(n-2k)x_i-\sum_{j=1}^n x_j
+2\sum_{a=1}^k y_a+H_i(\mathbf x;\mathbf y)
\right],
\tag{10}
$$

where

$$
H_i(\mathbf x;\mathbf y)
=\sum_{j=1}^n h(e^{x_i-x_j})
+\sum_{a=1}^k k(e^{x_i-y_a}).
\tag{11}
$$

The \(j=i\) term vanishes. The factor \(n-2k=N-3k\) is an exact integer exponent, rather than a continuum approximation.

## Conditional uniqueness in the large cluster

Fix the satellite coordinates \(\mathbf y\) and the large-cluster mean
\(\bar x=n^{-1}\sum_i x_i\). At a full reduced Bethe solution the \(A_i\) in the large cluster have a common value, so their logarithms differ by integer multiples of \(2\pi i\). Subtracting their mean produces integers \(b_i\) and the equivalent equations

$$
\boxed{
x_i=\bar x+\frac{2\pi i}{L}(b_i-\bar b)
-\frac1L(H_i-\bar H),\qquad
L=n-2k=N-3k>0.
}
\tag{12}
$$

Here \(\bar b=n^{-1}\sum_i b_i\) and
\(\bar H=n^{-1}\sum_iH_i\). Oddness cancels the internal \(h\)-sum in \(\bar H\), so only cross interactions contribute to that mean.

Take two solutions of (12) with the same labels, the same \(\mathbf y\), the same \(\bar x\), and real parts in the interval of (8). Their connecting segment stays in this interval and keeps the mean fixed. If \(d\) is their sup-norm distance, (6) bounds the variation of the internal sum by \(2n(0.03)d\). The cross sum in \(H_i\), together with its average in \(\bar H\), changes by at most \(2k(2.02)d\). Therefore the right side of (12) has Lipschitz constant at most

$$
\frac{2(0.03n+2.02k)}{n-2k}.
\tag{13}
$$

Writing \(\rho=k/N\), the bound is increasing for
\(0\le\rho\le1/8\), and at the endpoint it is

$$
\frac{2[0.03(7/8)+2.02(1/8)]}{5/8}
=0.892<1.
\tag{14}
$$

Thus the two solutions coincide. Only this conditional uniqueness is needed; no assertion that the right side maps an arbitrary prescribed box into itself is required.

## Integer-label deficit

There are \(n=N-k\) labels \(b_i\), but only
\(L=N-3k<n\) residue classes modulo \(L\). Two of them therefore obey

$$
b_i-b_j=L\ell
\tag{15}
$$

for some integer \(\ell\). In a solution of (12), interchange \(x_i\) and \(x_j\), then add \(2\pi i\ell\) to the new \(i\)th coordinate and subtract it from the new \(j\)th coordinate.

This operation preserves the mean, the real-part interval, and the satellite coordinates. The periodicity of both \(h(e^z)\) and \(k(e^z)\) shows that the transformed vector solves (12) with the same labels. Conditional uniqueness consequently gives

$$
x_i=x_j+2\pi i\ell,\qquad w_i=w_j.
\tag{16}
$$

Thus every solution in the domain (8)–(9) has a coincidence in the large cluster. In particular,

$$
\boxed{
\text{There is no noncoincident reduced Bethe solution in (8)
when }1\le k\le N/8.
}
\tag{17}
$$

This statement does not use a classification of standard Hong--Liu labels and therefore also applies to nonstandard candidate solutions with this geometry.

The proof cannot be extended just by retaining its constants when \(L\) becomes small. At \(n=2k\) the integer exponent in (12) vanishes altogether. That is a structural degeneration of the equations, not a harmless loss of a numerical estimate.

## Scope for the physical complement

The collar theorem already groups all solutions of sufficiently small total radial width into the basic sector. Equation (17) adds a different exclusion: a small number of roots cannot produce a regular noncoincident Bethe solution merely by moving into the opposite half-period annulus while the rest remain in a thin central annulus.

This does not establish a global lower bound on the number of escaped roots. General configurations may occupy several other annuli, approach chiral divisor layers, or have no large cluster satisfying (8). The proof also does not evaluate a grouped residue supported on a coincident or otherwise singular locus. In particular it does not replace the complete generalized Bethe current by its isolated noncoincident points.

The unresolved task is to control those remaining geometries and their signed weights, or to show that every relevant complementary current admits a decomposition to which such exclusions and a quantitative action estimate apply. No pressure conclusion follows from (17) alone.
