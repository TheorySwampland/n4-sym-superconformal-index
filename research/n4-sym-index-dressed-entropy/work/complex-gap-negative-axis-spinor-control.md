# Negative-axis control of the actual spinor branch

Date: 2026-10-22. The marked Schlesinger branch initialized at a proven lower-lip target has no canonical bundle jump anywhere on the finite negative-real modulus axis. Its real spinor lift admits a strictly monotone phase there. A projective ratio of the spinors extends through every complex bundle jump and detects genuine contacts by simple zeros or simple poles.

These are controls of the actual anchored branch. They do not establish a half-plane mapping property in the principal complex strip or evaluate its interior contact count.

## Actual lift and meromorphic continuation

Use the [representation-fixed strip flow](complex-gap-schlesinger-strip-flow.md):

$$
w=\Log\frac{m}{1-m},\qquad
m_w=m(1-m),
$$
$$
a_w=mbu,\qquad
b_w=(m-1)au,\qquad
u_w=ab,
\qquad a^2=b^2+u^2.
\tag{1}
$$

Its invariant traces and scaled Hamiltonian are

$$
X=-a^2,\qquad Y=b^2,\qquad
\Sigma'=-u^2,
\qquad
\Sigma=a^2-mu^2,
\tag{2}
$$

where a prime on \(\Sigma\) denotes \(d/dm\). At the lower-lip anchor \(m_0=-\mu_n\), \(h_0=-r(\mu_n)\), take

$$
(a,b,u)(w_0)=
(\sqrt{r(\mu_n)},\sqrt{r(\mu_n)},0),
\qquad
w_0=\log\frac{\mu_n}{1+\mu_n}-i\pi.
\tag{3}
$$

This selects the actual \(\chi_2\) branch, not a free choice of Painlevé initial data.

The [sigma divisor calculation](complex-gap-tau-contact-count.md) gives a simple pole at every canonical jump \(p\notin\{0,1\}\), with

$$
\Sigma(m)=\frac{d_p}{m-p}+O(1),
\qquad d_p=p(p-1).
\tag{4}
$$

Consequently

$$
a^2=\frac{p\,d_p}{(m-p)^2}+O((m-p)^{-1}),
$$
$$
b^2=\frac{(p-1)d_p}{(m-p)^2}+O((m-p)^{-1}),
\qquad
u^2=\frac{d_p}{(m-p)^2}+O(1).
\tag{5}
$$

The three spinors have meromorphic continuation with simple poles at these points. The square-root assertion for \(a,b\), as well as for \(u\), follows directly from the trace equations. At a regular zero of \(X\), one has \(Y\ne0\), \(T=0\), and

$$
X_{ww}=2m^2Y^2\ne0.
$$

Similarly a regular zero of \(Y\) is exactly double, with

$$
Y_{ww}=2(m-1)^2X^2\ne0.
$$

Here \(T=2abu\), \(X_w=-mT\), and \(Y_w=(m-1)T\). Simultaneous \(X=Y=0\) would give \(\Sigma=\Sigma'=0\), which the nonconstant actual sigma solution cannot attain at an ordinary point. Thus the zero and pole orders of each squared spinor are even. On the simply connected principal domain, the choices in (3) fix their meromorphic square roots and the compatible lift (1).

## No jump on the negative axis

Continue from (3) along the negative-real axis, on the lower-lip analytic germ. The coefficients of the Schlesinger and spinor equations are real on this path. Therefore \(a,b,u\) remain real until a possible singularity. The constraint in (1) implies that \(a\) cannot vanish at an ordinary point: such a zero would force \(b=u=0\), and uniqueness would make the entire solution zero. Hence \(a>0\) on this real continuation.

Suppose that a first canonical jump occurs at a finite \(p<0\). Equation (4) gives

$$
X=m\Sigma'-\Sigma
=-\frac{p\,d_p}{(m-p)^2}
+O((m-p)^{-1}).
\tag{6}
$$

Since \(d_p>0\) and \(p<0\), the leading coefficient in (6) is positive. Thus \(X>0\) sufficiently near \(p\) along the real approach. This contradicts \(X=-a^2\le0\). The same argument applies in either direction from the anchor.

Canonical jumps are locally discrete, so this excludes every finite negative-axis jump. The real lift consequently continues over the full interval \(-\infty<m<0\), and

$$
\boxed{
a>0,\qquad
\Sigma=a^2+|m|u^2>0,
\qquad \Sigma'=-u^2\le0.
}
\tag{7}
$$

Normalize the canonical tau function to be positive at the anchor. It has no zero on this axis and satisfies

$$
\frac{\tau_{\rm iso}'}{\tau_{\rm iso}}
=\frac{\Sigma}{m(m-1)}>0.
$$

Therefore

$$
\boxed{\tau_{\mathrm{iso}}(m)>0,\qquad \tau_{\mathrm{iso}}'(m)>0,
\qquad -\infty<m<0.}
\tag{8}
$$

This positivity is a boundary statement for the specified continuation. It is not positivity of the complex tau function throughout the principal strip.

## Monotone real phase

Along the lower boundary write \(w=x-i\pi\), \(x<0\), and choose a continuous real angle \(\theta\) by

$$
b=a\cos\theta,\qquad
u=a\sin\theta,
\qquad \theta(w_0)=0.
\tag{9}
$$

Equation (1), including the points where a sine or cosine vanishes, gives

$$
\boxed{
\theta_x=a(1-m\sin^2\theta)>0,
\qquad
a_x=ma^2\cos\theta\sin\theta.
}
\tag{10}
$$

Thus a genuine contact is exactly a crossing of \(\theta\in\pi\mathbb Z\). At such a crossing,

$$
u_x=a^2\cos\theta\ne0.
\tag{11}
$$

The known lower-lip Sturm target sequence belongs to this same branch. Indeed, its full marked character is the fixed \(\chi_2\) character; uniqueness of the nilpotent canonical extension identifies its points with the anchored isomonodromic realization. Its contacts exhaust the real-accessory targets on this lip by [the boundary spectral theorem](complex-gap-negative-modulus-boundary-spectrum.md#real-accessory-parameter-on-the-upper-lip) and conjugation. The monotone phase therefore orders these contacts without a bundle pole between them.

In particular, the derivatives in (11) alternate at successive contacts. Hence neither \(u\) nor \(-u\) is an ordinary Pick function on a whole adjacent half-plane on which this negative boundary interval is a regular real interval. A nonconstant Pick function has positive derivative at every such regular real point. This obstruction concerns the actual oscillating lift and is distinct from the stationary-point obstruction for \(\Sigma\).

## Projective contact ratio

Define

$$
\rho=\frac{u}{a+b}
=\frac{a-b}{u},
\tag{12}
$$

using either expression at a removable point. On the real negative-axis continuation,

$$
\rho=\tan\frac\theta2,
\qquad
\rho_x=\frac{1+\rho^2}{2}\theta_x>0
\tag{13}
$$

where \(\rho\) is finite. The exact complex differential identity is

$$
\boxed{\rho_w=\frac{\Sigma}{a+b}.}
\tag{14}
$$

For example, differentiate (12), use (1), and simplify with \(a^2=b^2+u^2\).

Every true contact is detected by this ratio:

* If \(b=a\), then \(\rho\) has a simple zero, with \(\rho_w=a/2\).
* If \(b=-a\), then \(\rho\) has a simple pole, with
    $$
    \rho(w)=-\frac{2}{a(w_*)}\frac1{w-w_*}+O(1).
    \tag{15}
    $$

For the second statement, \((a+b)_w=0\) and \((a+b)_{ww}=a^3\) at the contact, while \(u_w=-a^2\). Outside contacts, neither a zero nor a pole of (12) can occur at a regular point.

The ratio also removes canonical bundle jumps. Write the leading residues in (5) as \(a_-,b_-,u_-\). Then

$$
a_-^2=p d_p,\qquad
b_-^2=(p-1)d_p,\qquad
u_-^2=d_p.
$$

They are nonzero, and \(a_-+b_-\ne0\), since equality to zero would imply \(d_p=0\). Hence

$$
\boxed{
\rho(p)=\frac{u_-}{a_-+b_-}
\quad\text{is finite and nonzero at every bundle jump.}
}
\tag{16}
$$

Thus, on the marked principal domain, the zeros and poles of \(\rho\) are exactly the two lifted signs of genuine contacts. Its real negative-axis zeros and poles interlace, with the negative pole residues in the \(w\)-coordinate shown in (15). In the \(m\)-coordinate, \(\rho_m<0\) between its boundary poles, so \(-\rho\) has the corresponding Pick boundary orientation.

## Remaining counting input

The precise proposed interior condition can be written using

$$
z=b+iu,\qquad \widetilde z=b-iu,
\qquad
\frac z{\widetilde z}
=\left(\frac{1+i\rho}{1-i\rho}\right)^2.
$$

Where these quantities are regular and nonzero, the actual flow gives

$$
\frac{d}{dw}\log\frac z{\widetilde z}
=2i\frac{\Sigma}{a},\qquad
\boxed{
\frac{\partial}{\partial\operatorname{Im}w}
\log\left|\frac z{\widetilde z}\right|
=-2\operatorname{Re}\frac{\Sigma}{a}.
}
\tag{17}
$$

A positive interior real part, together with the required continuation and boundary control, would provide a Schur-type exclusion: a contact has \(u=0\) and hence \(z/\widetilde z=1\). The proved boundary value is \(\Sigma/a>0\) on the negative-real anchor continuation. The inequality \(\operatorname{Re}(\Sigma/a)>0\) in the principal strip remains unproved. A zero of \(a\), equivalently \(X=0\), is an additional obstruction to such an argument: it is not a contact or bundle jump, but \(\Sigma=-mu^2\ne0\) there, so \(\Sigma/a\) has a pole. Its divisor and the other boundary pieces require control.

The projective ratio has monotone real boundary values and the correct interlacing on the anchored negative segment. Those facts do not prove that its image stays in a half-plane inside the principal strip. The other boundary values have not been controlled, and continuation around a fixed singularity changes the marked Painlevé branch by its braid action.

Also, winding of \(\rho\) counts its zeros minus its poles, whereas both are genuine contacts. It cannot replace the [holomorphic corrected contact function](complex-gap-tau-contact-count.md), whose zeros count both kinds with positive multiplicity. No interior contact number or new exclusion follows from (7)–(16) alone. A validated winding of that holomorphic function, or an additional global half-plane property for a transformed variable, remains necessary.

## Numerical obstruction to the proposed interior sign

The existing [Schlesinger strip grid](complex-gap-schlesinger-strip-grid.json), with no additional ODE integration, gives the sampled value

$$
w=3.05i,\qquad
\operatorname{Re}\frac{\Sigma}{a}
\simeq-0.886759682719,
\qquad |a|\simeq0.1340695.
$$

This is the minimum over the stored \(81\times81\) sample grid. It is numerical evidence against the global conjecture \(\operatorname{Re}(\Sigma/a)>0\) in the principal strip; the sampled point has \(a\ne0\), so it is not merely an evaluation at the ratio's pole. The integration used relative tolerance \(2\times10^{-11}\), absolute tolerance \(2\times10^{-13}\), and maximum \(w\)-step \(0.04\), without interval certification. Thus no certified interior positivity is claimed. The rigorous negative-axis positivity and interlacing theorem above remains intact, but the proposed extension of its sign to the whole principal strip is numerically false.
