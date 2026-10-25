# Charged periodic Schur representation of the complete reference kernel

Date: 2026-10-25. Batch 43. The exploration entry was reread in full. This note gives an exact periodic skew Schur representation of every reverse-degree block of the complex pure-reference matrix. The parameter \(p\) retains its phase throughout. The result follows by taking a maximal rectangular coefficient in the bounded periodic \(q\)-Whittaker symmetry of He–Wheeler. It supplies a free-fermion starting point and an exact physical heat insertion, but no bound for that insertion or for a larger complete physical sector is established here.

## Kernel and normalization

Let \(m,N\ge1\), \(R=(N^m)\), \(d=mN\), and \(|p|<1\). Write

$$
\phi_a(p)=(p;p)_a,
\qquad
b^{\mathrm{HL}}_\nu(p)=\prod_{r\ge1}\phi_{m_r(\nu)}(p),
\qquad
b^{\mathrm W}_\lambda(p)=\prod_{i\ge1}\phi_{\lambda_i-\lambda_{i+1}}(p)^{-1}.
\tag{1}
$$

The superscript \(\mathrm W\) denotes the monic \(q\)-Whittaker basis \(P^{\mathrm W}_\lambda(X;p)=P_\lambda(X;p,0)\), with \(Q^{\mathrm W}_\lambda=b^{\mathrm W}_\lambda P^{\mathrm W}_\lambda\). The transformed Hall–Littlewood convention is

$$
Q'_\nu(X;p)=\sum_\lambda K_{\lambda\nu}(p)s_\lambda(X),
\qquad
\omega Q'_\nu=P^{\mathrm W}_{\nu'},
\tag{2}
$$

where \(\omega p_k=(-1)^{k-1}p_k\) is the ordinary Hall involution.

Retain the entire matrix from [batch 40](global-fredholm-degree-projection-40.md), with \(j\ge0\):

$$
C_j(p)_{\lambda\mu}
=\sum_{\substack{\tau\vdash j\\\ell(\tau)\le m}}
\frac{K_{\lambda,R+\tau}(p)K_{\mu\tau}(p)}
{b^{\mathrm{HL}}_{R+\tau}(p)},
\qquad |\lambda|=d+j,\quad |\mu|=j.
\tag{3}
$$

Its Schur generating kernel is

$$
\begin{aligned}
\mathcal C_{m,N}(X,Y;p)
&=\sum_{j\ge0}\sum_{\lambda,\mu}C_j(p)_{\lambda\mu}s_\lambda(X)s_\mu(Y)\\
&=\sum_{\ell(\tau)\le m}
\frac{Q'_{R+\tau}(X;p)Q'_\tau(Y;p)}{b^{\mathrm{HL}}_{R+\tau}(p)}.
\end{aligned}
\tag{4}
$$

Put \(\sigma=\tau'\). Then \((R+\tau)'=(m^N,\sigma)\), where the latter notation concatenates \(N\) rows of length \(m\) with \(\sigma\), and \(\sigma_1\le m\). In particular,

$$
\frac1{b^{\mathrm{HL}}_{R+\tau}(p)}
=b^{\mathrm W}_{(m^N,\sigma)}(p)
=\frac{b^{\mathrm W}_\sigma(p)}{\phi_{m-\sigma_1}(p)}.
\tag{5}
$$

Consequently \(\mathcal K_{m,N}:=\omega_X\omega_Y\mathcal C_{m,N}\) is exactly

$$
\mathcal K_{m,N}(X,Y;p)
=\sum_{\sigma_1\le m}
b^{\mathrm W}_{(m^N,\sigma)}(p)
P^{\mathrm W}_{(m^N,\sigma)}(X;p)P^{\mathrm W}_\sigma(Y;p).
\tag{6}
$$

## Charged periodic identity

The complete kernel satisfies

$$
\boxed{
\mathcal K_{m,N}(X,Y;p)
=\sum_{\substack{\mu\subseteq\nu\\\nu_1\le m}}
p^{|\mu|}
s_{(m^N,\nu)/\mu}(X)s_{\nu/\mu}(Y).
}
\tag{7}
$$

After applying \(\omega\) in both alphabets and setting \(\alpha=\mu'\), \(\beta=\nu'\), this becomes

$$
\boxed{
\mathcal C_{m,N}(X,Y;p)
=\sum_{\substack{\alpha\subseteq\beta\\\ell(\beta)\le m}}
p^{|\alpha|}
s_{(\beta+R)/\alpha}(X)s_{\beta/\alpha}(Y).
}
\tag{8}
$$

Every reverse block is included. Its precise extraction is

$$
\boxed{
C_j(p)_{\lambda\mu}
=\sum_{\substack{\alpha\subseteq\beta,\ \ell(\beta)\le m\\|\beta|-|\alpha|=j}}
p^{|\alpha|}
c^{\beta+R}_{\alpha\lambda}\,c^\beta_{\alpha\mu},
}
\tag{9}
$$

where \(c\) denotes the ordinary Littlewood–Richardson coefficient. The two skew degrees are \(d+j\) and \(j\). Replacing \(Y\) by \(vY\) inserts \(v^j\), while the thermal weight remains \(p^{|\alpha|}\). Reverse degree and physical Taylor degree remain distinct.

## Maximal rectangular extraction

The source is [He–Wheeler, Theorem 1.1](https://www.mat.univie.ac.at/~slc/wpapers/FPSAC2025/133.pdf), with [the authors' TeX source](https://www.mat.univie.ac.at/~slc/wpapers/FPSAC2025/133/133.tex) specifying the same normalization. Their bounded periodic kernel

$$
Z_P(m;X,Y;u,q)
=\sum_{\lambda,\mu:\lambda_1\le m}
\frac{u^{|\mu|}}{\phi_{m-\lambda_1}(q)}
P^{\mathrm W}_{\lambda/\mu}(X;q)Q^{\mathrm W}_{\lambda/\mu}(Y;q)
\tag{10}
$$

is symmetric in \(u,q\). Let \(Z_N=(z_1,\ldots,z_N)\). The required coefficient is

$$
\mathcal K_{m,N}(X,Y;p)
=[z_1^m\cdots z_N^m]Z_P(m;X,Y+Z_N;0,p).
\tag{11}
$$

Here is a direct coefficient proof, including the normalization factor. At \(u=0\), the inner partition in (10) is empty. Branching gives

$$
Q^{\mathrm W}_\lambda(Y+Z_N;p)
=\sum_\sigma Q^{\mathrm W}_{\lambda/\sigma}(Z_N;p)Q^{\mathrm W}_\sigma(Y;p).
\tag{12}
$$

Since \(\lambda_1\le m\), every one-variable horizontal strip has at most \(m\) boxes. Reaching degree \(m\) in every \(z_i\) forces all \(N\) horizontal strips to occupy every column. Thus

$$
\lambda' -\sigma'=(N^m),
\qquad \lambda=(m^N,\sigma),
\qquad \sigma_1\le m.
\tag{13}
$$

The monic \(P^{\mathrm W}\) branching coefficient for each such full strip is one. Therefore

$$
P^{\mathrm W}_{(m^N,\sigma)/\sigma}(Z_N;p)=\det(Z_N)^m,
\qquad
Q^{\mathrm W}_{(m^N,\sigma)/\sigma}(Z_N;p)
=\frac{\det(Z_N)^m}{\phi_{m-\sigma_1}(p)}.
\tag{14}
$$

Equation (14) is also a specialization of He–Wheeler's complementation formula, Proposition 3.2. The outer factor in (10) is now \(1/\phi_0(p)=1\), because \(N\ge1\) and hence \(\lambda_1=m\). Multiplying (14) by \(Q^{\mathrm W}_\sigma(Y;p)\) gives exactly the coefficient \(b^{\mathrm W}_{(m^N,\sigma)}\) in (6), proving (11).

Now apply the parameter symmetry before extracting:

$$
Z_P(m;X,Y+Z_N;0,p)
=Z_P(m;X,Y+Z_N;p,0)
=\sum_{\substack{\mu\subseteq\lambda\\\lambda_1\le m}}
p^{|\mu|}s_{\lambda/\mu}(X)s_{\lambda/\mu}(Y+Z_N).
\tag{15}
$$

The \(q=0\) denominator in (10) is one. Expand the second skew Schur function as

$$
s_{\lambda/\mu}(Y+Z_N)
=\sum_{\mu\subseteq\nu\subseteq\lambda}
s_{\lambda/\nu}(Z_N)s_{\nu/\mu}(Y).
\tag{16}
$$

The same maximal-degree argument forces \(\lambda=(m^N,\nu)\), and the rectangular coefficient of \(s_{(m^N,\nu)/\nu}(Z_N)\) is one. This proves (7). Ordinary skew Schur transposition then proves (8) and (9).

These identities hold coefficientwise as formal series in \(p\), and analytically for \(|p|<1\). At a fixed bidegree, the skew sizes are fixed, their tableau coefficients are uniformly bounded, and the remaining partition sum is dominated by a constant times \(\sum_{\ell(\alpha)\le m}|p|^{|\alpha|}=1/\phi_m(|p|)\). This also justifies coefficient extraction after the parameter symmetry.

## Exact physical heat insertion

The original Haar generating integral for (4) uses the ordinary Cauchy sources

$$
\exp\sum_{k\ge1}\frac{p_k(X)\operatorname{Tr}U^k+p_k(Y)\operatorname{Tr}U^{-k}}k.
\tag{17}
$$

For the physical deformation take \(p\ne0\), and write \(W_{m,p}(U)=\exp\sum_{k\ge1}p^k|\operatorname{Tr}U^k|^2/k\). Replacing this pure weight by the complete physical self weight

$$
F_t(U)=W_{m,p}(U)
\exp\left[-\sum_{k\ge1}\frac{\delta_k(t)}k
\operatorname{Tr}U^k\operatorname{Tr}U^{-k}\right],
\qquad
\delta_k(t)=(1-p^k)\left[\frac{1-t^{3k}/p^k}{(1-t^k)^3}-1\right],
\tag{18}
$$

has the exact formal representation

$$
\mathcal C_{m,N}^{\mathrm{full}}(X,Y;t)
=\exp\left[-\sum_{k\ge1}k\delta_k(t)
\partial_{p_k(X)}\partial_{p_k(Y)}\right]
\mathcal C_{m,N}(X,Y;p).
\tag{19}
$$

The same heat operator acts on (7), since the two signs from \(\omega_X,\omega_Y\) cancel. Because \(\delta_k(t)=O(t^k)\), a coefficient of physical degree \(\ell\) uses only finitely many differential monomials of weighted order at most \(\ell\). On output reverse degree \(j\), it accesses pure-reference blocks \(j+r\) with \(0\le r\le\ell\). Equation (19) retains the complete physical jet; no estimate for its growing-order action is asserted.

The wall in (7) has become the finite-length condition in (8). It has not disappeared, and the identity alone gives no operator norm for that projection. Equations (7)–(9) preserve the complex thermal phase, and (19) identifies the full self insertion to be controlled next. They do not enlarge the currently established physical-sector range or resolve the entropy proposition.
