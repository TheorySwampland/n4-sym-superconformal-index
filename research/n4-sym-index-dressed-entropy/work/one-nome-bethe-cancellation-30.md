# One-nome Bethe candidate and signed cancellation

This calculation isolates a positive, off-wall Bethe action at the spin-wedge point \(\theta=1.3\), but does not establish positive pressure for the full signed index there. It also gives an exact nearby control point, \(\theta=2\), where the full index has zero pressure and converges to a nonzero limit. The same displayed Bethe action is positive at that point. Consequently, an individual Bethe action cannot by itself supply the required signed-index lower bound, even when it is the unique maximum within the displayed action family.

All limits below hold the nome parameters fixed before sending \(N\) to infinity. No one-nome/rank limit exchange is used.

## Commensurate realization

Fix an integer \(L>1\) and set

\[
\omega=\frac{-5/4+3i\theta/(2\pi)}{L+1},\qquad
\Delta=\frac14+\frac{i\theta}{2\pi},\qquad
p=e^{2\pi i\omega},\quad q=p^L,\quad x_1=x_2=x_3=i e^{-\theta}.
\tag{1}
\]

Then \(pq=x_1x_2x_3\) exactly. In the notation \(p=e^{-\epsilon(1+it)}\),

\[
\epsilon=\frac{3\theta}{L+1},\qquad t=\frac{5\pi}{6\theta}.
\tag{2}
\]

Thus arbitrarily small positive fixed \(\epsilon\) can be reached with a large fixed integer \(L\). The concrete calculation uses \(L=50\); in particular \(\epsilon=13/170\) at \(\theta=1.3\).

## Displayed action and its scope

The input is [Colombo, arXiv:2110.01911](https://arxiv.org/html/2110.01911v1), equations (3.43)–(3.44), (4.31), and (4.37)–(4.44). Specializing its formula to \((a,b)=(1,L)\), define

\[
T_{m,n}=mL\omega+n,\qquad
[z]'_T=z-\left\lfloor\Re z-\frac{\Im z\Re T}{\Im T}\right\rfloor,
\]

\[
\Psi_{m,n}(D)=\frac{1}{3mT_{m,n}^{2}}
\sum_{s=0}^{L-1}B_3\bigl([mD+m\omega(s-L)]'_{T_{m,n}}\bigr),
\quad B_3(z)=z(z-\tfrac12)(z-1),
\]

\[
F_{m,n}(\theta,L)=\Re\left\{-\pi i\left[\Psi_{m,n}((L+1)\omega)+3\Psi_{m,n}(\Delta)\right]\right\}.
\tag{3}
\]

At a bracket endpoint either convention gives the same real action. The normalization is \(N^2\).

The candidate \((m,n)=(1,1)\) is associated with an actual finite-rank shifted standard configuration: choose the source's shifted-configuration integers \(p=1\), \(q=N\), and \(\widehat r=1\). Its condition \(\gcd(L,N,1)=1\) holds for every \(N\ge2\). These are not generally the underlying Hong–Liu root labels: with \(h=\gcd(L,N)\), those are \(\widetilde p=h\), \(\widetilde q=N/h\), and \((L/h)\widetilde r\equiv1\pmod{N/h}\). Thus this family does not require a rank subsequence. The source's chiral pole-avoidance condition becomes

\[
\Delta\notin L^{-1}\mathbb Z+(L\omega+1)\mathbb R.
\tag{4}
\]

The transverse real coordinate of \(\Delta\) relative to \(L\omega+1\) is

\[
\Re\Delta-\Im\Delta\frac{\Re(L\omega+1)}{\Im(L\omega+1)}
=\frac{L-1}{3L}.
\tag{5}
\]

Therefore \(L\equiv1\pmod3\) is a wall, whereas \(L=50\) satisfies (4), independently of \(\theta>0\).

Three claims must be separated. The shifted finite-rank configuration exists. Formula (3) evaluates its stated leading action. To promote that action to the rate of an individual summand additionally uses the source's generic, subleading-Jacobian assertion. A determinant lower bound excluding exceptional zeros or exponentially small determinants is not proved here. Nor is dominance of a complete signed sum proved: section 4.4 of the source explicitly allows cancellations among shifts, and nonstandard solutions are excluded from its analysis.

## Finite certificate for the displayed family

The following reduction and tail bounds are direct calculations from (3). Put

\[
u=-\frac{5L}{4(L+1)},\qquad K=\frac{3\theta L}{2(L+1)},\qquad v=K/\pi,
\]

\[
c_{v,s}=\frac{s+1}{L},\qquad c_{\chi,s}=\frac{3s-2L+1}{3L},\qquad
x_{v,s}=\{-nc_{v,s}\},\qquad
x_{\chi,s}=\{2m/3-nc_{\chi,s}\}.
\]

With \(B_2(x)=x^2-x+1/6\), define

\[
A=\sum_s\left[B_3(x_{v,s})+3B_3(x_{\chi,s})\right],\qquad
B=\sum_s\left[c_{v,s}B_2(x_{v,s})+3c_{\chi,s}B_2(x_{\chi,s})\right],
\]

\[
C=\sum_s(c_{v,s}^3+3c_{\chi,s}^3)=\frac{(L+1)^3}{9L^2},\quad
X=mu+n,\quad D=X^2+m^2v^2.
\]

Expanding \(B_3(x+cT)\) gives the exact real expression

\[
F_{m,n}=K\left(\frac C3-\frac B D-\frac{2AX}{3D^2}\right).
\tag{6}
\]

Use \(|A|\le L/5=:A_*\) and

\[
|B|\le B_*:=\frac16\sum_s(|c_{v,s}|+3|c_{\chi,s}|).
\]

The inequality \(|X|/(X^2+a^2)^2\le1/(2a^3)\) yields

\[
F_{m,n}\le \frac{KC}{3}+\frac{\pi^2B_*}{m^2K}
+\frac{\pi^3A_*}{3m^3K^2}.
\tag{7}
\]

At \(\theta=13/10,L=50\), (7) is at most \(11.240353700861\) for every \(m\ge3\). For \(m=1,2\) and \(n\notin[-2,6]\), \(|X|>3\), hence

\[
F_{m,n}\le K\left(C/3+B_*/9+2A_*/81\right)<6.612374001453.
\tag{8}
\]

Only eighteen pairs remain. Rational interval arithmetic, with \(\pi\) enclosed using Machin's identity and alternating arctangent series, proves

\[
F_{1,1}(1.3,50)=11.64878711011086\ldots,
\qquad
\sup_{(m,n)\ne(1,1)}F_{m,n}<11.240353700861.
\tag{9}
\]

Here \(m\ge1,n\in\mathbb Z\); the zero-action \((0,1)\) configuration and the surface limit \(KC/3=3.757\) are also below the candidate. Noncoprime integer pairs are included. The certificate covers the entire displayed \((m,n)\) action family. It does not bound every shift of every Bethe solution, a continuous solution sector, or the complete signed sum.

Reproduce with [one-nome-bethe-certificate-30.py](one-nome-bethe-certificate-30.py):

```sh
uv run python research/n4-sym-index-dressed-entropy/work/one-nome-bethe-certificate-30.py
```

## Exact confined control

Write the exact SU\((N)\) index as

\[
I_N=e^{-\sum_{m\ge1}f_m/m}
\mathbb E_{SU(N)}\exp\left(\sum_{m\ge1}\frac{f_m}{m}|\operatorname{Tr}U^m|^2\right),
\qquad
f_m=1-\frac{\prod_{i=1}^{3}(1-x_i^m)}{(1-p^m)(1-q^m)}.
\tag{10}
\]

Let \(|x_i|=r\), \(|p|=P\), and \(|q|=Q\). Since
\(|\arg(1-z)|\le\arcsin|z|\) for \(|z|<1\), the sufficient condition

\[
3\arcsin r+\arcsin P+\arcsin Q<\pi/2
\tag{11}
\]

implies \(\Re(1-f_m)>0\) for every \(m\), at every allowed choice of phases. Indeed the same argument bound with \(r^m,P^m,Q^m\) is no larger. Moreover \(f_m\) decays exponentially. Consequently \(\sup_m\max(\Re f_m,0)<1\).

More explicitly, if the left side of (11) is \(B_0\), then

\[
\Re(1-f_m)\ge\delta:=\frac{(1-r)^3\cos B_0}{(1+P)(1+Q)}>0
\]

uniformly in \(m\) and all phases. At the control point below, \(\delta>0.02236\).

For completeness, this yields a full signed limit, not just an upper bound. Set \(X_{N,m}=|\operatorname{Tr}U^m|^2/m\). Every function used in (10) is invariant under multiplying \(U\) by a scalar phase, so its SU\((N)\) and U\((N)\) Haar expectations agree exactly. Symmetric-group character orthogonality gives

\[
\mathbb E\prod_m X_{N,m}^{k_m}\le\prod_m k_m!,
\tag{12}
\]

with equality when \(\sum m k_m\le N\). Thus fixed collections of the \(X_{N,m}\) converge jointly to independent unit-mean exponential random variables. The tail of \(\sum f_mX_{N,m}\) is uniformly small in \(L^1\), because \(\mathbb E X_{N,m}=\min(m,N)/m\le1\). Choose \(a>1\) with \(a\sup_m\max(\Re f_m,0)<1\). Expanding the positive exponential and using (12) gives

\[
\sup_N\mathbb E\left|e^{\sum_m f_mX_{N,m}}\right|^a
\le\prod_{m\ge1}\left(1-a\max(\Re f_m,0)\right)^{-1}<\infty.
\tag{13}
\]

Uniform integrability therefore proves

\[
I_N\longrightarrow I_\infty
=\exp\left(-\sum_{m\ge1}\frac{f_m}{m}\right)
\prod_{m\ge1}(1-f_m)^{-1}\ne0.
\tag{14}
\]

No restriction \(|f_m|<1\) was needed. The product is nonzero because each \(1-f_m\) is in the open right half-plane and \(\sum|f_m|<\infty\).

At \(\theta=2,L=50\),

\[
r=e^{-2},\quad P=e^{-6/51},\quad Q=e^{-300/51},\qquad
3\arcsin r+\arcsin P+\arcsin Q=1.5052217706666\ldots<\pi/2.
\tag{15}
\]

Thus the actual signed index satisfies

\[
\lim_{N\to\infty}N^{-2}\log|I_N|=0,
\tag{16}
\]

whereas the off-wall candidate action remains

\[
F_{1,1}(2,50)=11.2940812478989\ldots>0.
\tag{17}
\]

## Forced remainder and unresolved target

Suppose the summand \(T_N\) associated with the above shifted configuration is regular and obeys the source's claimed individual-term asymptotic,
\(\log|T_N|=F_{1,1}(2,50)N^2+o(N^2)\).
Define the exact remaining contribution by \(R_N=I_N-T_N\). Equation (14) then forces

\[
\frac{R_N}{T_N}=-1+\delta_N,\qquad
\log|\delta_N|=-F_{1,1}(2,50)N^2+o(N^2).
\tag{18}
\]

This is a conditional but precise cancellation requirement. The full-index zero-pressure statement (16) is unconditional under the explicit matrix-integral formula; (18) additionally depends on regularity and the individual-term asymptotic. If either additional property fails, a singular or anomalous Jacobian must instead be resolved before treating (3) as an actual summand rate. Neither possibility licenses using (17) as a lower bound for the signed index.

For comparison, the rigorously derived chiral-only modulus majorant from [spin-dressing-chiral-bound-30.md](spin-dressing-chiral-bound-30.md) has pressure

\[
H_{\rm ch}=\sum_{m\ge1}\frac{3r^m+3(-1)^{m+1}r^{2m}}
{m(1-P^m)(1-Q^m)}.
\tag{19}
\]

| Fixed parameter | Displayed \(F_{1,1}\) | \(H_{\rm ch}\) | Certified full signed pressure |
| --- | ---: | ---: | --- |
| \(\theta=1.3,L=50\) | 11.6487871101 | 15.2954541514 | Not determined |
| \(\theta=2,L=50\) | 11.2940812479 | 4.30243720745 | Exactly zero |

The target \(\theta=1.3\) fails the sufficient angle test. Its unique maximum in (9) remains a candidate; proving a nonzero total contribution at that rate requires control of the complete signed remainder. An attempted elementary three-lines interpolation between the chiral majorant and the confined domain did not improve the target majorant; no analytic continuation lower bound follows from the control point.

The independent exact-integral diagnostic is recorded in [anisotropic-exact-integral-30.md](anisotropic-exact-integral-30.md). At \(N=2,3,4\), respectively, it finds \(N^{-2}\log|I_N|\) approximately \((-1.4548850,-0.5964969,-0.3098754)\) for \(\theta=1.3\), and \((-0.5223257,-0.2128809,-0.1173605)\) for \(\theta=2\). These ranks are much smaller than \(L=50\); they do not determine the target large-rank behavior.

## Literature boundary

The primary-source search did not locate a theorem that controls this signed one-nome limit uniformly in rank.

* [Rains, arXiv:math/0607093](https://arxiv.org/html/math/0607093v2), Theorems 2.13 and 2.18, provides uniform gamma-ratio asymptotics on suitable compact sets. Its classical integral limit in section 7 is at fixed dimension and has specialized parameter scaling. It does not directly provide the required rank-uniform signed integral estimate.
* [Bazhanov and Sergeev, arXiv:1106.5874](https://arxiv.org/html/1106.5874), section 4, gives a one-nome classical limit with an elliptic-dilogarithm action. Its finite-spin setting supplies candidate local asymptotics, not control of the present full signed large-rank integral.
* [Ben Zeev, Deb, Kim, and Razamat, arXiv:2604.19885](https://arxiv.org/html/2604.19885), studies a nonrelativistic generalized-Schur scaling with \(pq/t=p^\alpha\to1\). Identifying \(t=x_1x_2\) here instead gives \(pq/t=x_3=i e^{-\theta}\); the limit is different.
* [van Leuven, Mathieson, and Roy, arXiv:2511.10732](https://arxiv.org/html/2511.10732), discusses essential-singularity obstructions to naive residue summation and the required Weyl-reduced treatment. Its explicit higher-rank results do not supply a uniform-rank signed remainder estimate for (1).
* [Cabo-Bizet and Li, arXiv:2411.12018](https://arxiv.org/html/2411.12018), section 3.4, supplies further exact commensurate-nome Bethe structure. It does not eliminate the complete-sum cancellation issue exposed by (14)–(18).

The substantive outcome is therefore a certified maximum of a specific action family, an exact full-index confined control point, and an explicit exponential cancellation requirement. The original signed coefficient-window equality remains unresolved.
