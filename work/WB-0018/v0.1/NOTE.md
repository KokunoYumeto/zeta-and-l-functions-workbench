# Root numbers as signs of Frobenius traces, and Tate–Shafarevich groups, in the twist families of Birch–Swinnerton-Dyer and of Selmer

Research note WB-0018, version 0.1 of 29 November 2026. It is a note for checking and reuse; a paper is in preparation.

B. J. Birch and N. M. Stephens determined the root numbers of the curves $E_D: y^2 = x^3 - Dx$ and
$C_D: x^3 + y^3 = D$ [BS]; the second paper of Birch and Swinnerton-Dyer (1965) computes with the first family [BSD], and
E. S. Selmer's work of 1951 is about the second [Se]. We show that for squarefree $D$ the root number of $E_D$ is the sign
of the Frobenius trace $a_p$, up to $(-1)^{(m-1)/2}$, at every prime $p = (m|D|)^2 + t^2$ with $m$ odd, and prove the
analogue for $C_D$, where the class of $D$ modulo 9 decides which line of primes carries the sign. Along
$D = \lambda(\lambda-1)$ both families have rank at least one, with explicit points. The curve that the exponent-three
Heisenberg cover of the thrice-punctured line gives at the base point $\lambda$ is $Y^2 = X^3 + j(\lambda)^2$,
3-isogenous to $C_{\lambda(\lambda-1)}$; a research return [SG] proved this at $\lambda = 3$. For
$\lambda \le 150$, every member of rank one of the cubic family whose analytic order of Ш is 9 has
$Ш[\psi] \cong (\mathbb Z/3)^2$, by an exact descent and an explicit plane cubic with points everywhere locally and
none over $\mathbb Q$, and five members of the quartic family have explicit non-zero elements of Ш. We also show that
at each of Ogg's fifteen primes every weight-two newform has $L(f,1) \ne 0$, place the rational elliptic surfaces of
these families in $E_8$, and determine the fibres of the S6 family at its rational CM points. The text and proofs are
AI-produced (Claude Opus 5.5 at effort max; the identity of Theorem 1 was found numerically by Claude Fable 5.2 at
effort max, who also made the targeted proof checks and the second computations listed in CHECK_EVENTS.tsv). No human
has checked them.

## Why it matters

The root number $w(E) = \pm1$ is the sign of the functional equation of $L(E,s)$, and by the theorem of T. and V.
Dokchitser [DD] it is the parity of the $p^\infty$-Selmer rank. Averages of $a_p$ weighted by the root number, over curves
ordered by conductor, oscillate with $p/N$ ("murmurations", found by He, Lee, Oliver and Pozdnyakov and proved for
modular forms by Zubrilina [HLOP]). Theorems 1 and 2 make the root number a local observable at explicit primes for the
family of the 1965 computations and for Selmer's, and so locate where it shows in $a_p$: at $p/N = m^2/64$ for $E_D$ and
$m^2/36$ for $C_D$. The families along $D = \lambda(\lambda-1)$ give infinitely many curves of positive rank with explicit points,
on which Ш can be computed and its elements written down. Section 10 shows that the two objects of the cubic case at
weight 0 and weight 1, the Dedekind quotient of $\mathbb Q(D^{1/3})$ and the $L$-function of Selmer's curve, are one
cubic character of $\mathbb Q(\omega)$. Of the three directions in which the product $\prod_{p \le x}\#E(\mathbb F_p)/p$ of
Birch and Swinnerton-Dyer can be taken over these families, one needs the Riemann hypothesis for Dirichlet
$L$-functions, which is L. Alpöge's theorem (announced on 20 November 2026 [Al]), and the other two need it for Hecke $L$-functions of
$\mathbb Q(\omega)$ and $\mathbb Q(i)$.

## The results

Write $S(D) = \operatorname{sgn}(-D)\,\varepsilon_2(D)$, where $\varepsilon_2(D) = -1$ if $D \bmod 16 \in \{1, 3, 11, 13\}$
and $+1$ otherwise, and $\kappa(D) = +1$ for $D \equiv 1, 5 \bmod 16$, $-1$ for $D \equiv 9, 13 \bmod 16$.

**Theorem 1** (WB-0018.001). Let $m \ge 1$ be odd and $t \ge 0$.
(a) If $v_2(D) \le 1$, $D \equiv 2$ or $3 \bmod 4$, and $p = m^2D^2 + t^2$ is prime, then $a_p(E_D) = S(D)\,(-1)^{(m-1)/2}\,2m|D|$.
(b) If $D \equiv 1 \bmod 4$, $t$ is odd and $p = (m^2D^2 + t^2)/2$ is prime, then
$a_p(E_D) = S(D)\,(-1)^{(m-1)/2}\,m|D| + \kappa(D)\,(-1)^{(t-1)/2}\,t$.
(c) If $D \equiv 1 \bmod 4$ and $p = m^2D^2 + t^2$ is prime, then $a_p(E_D) = \left(\frac{-2}{|D|}\right)(-1)^{(m-1)/2 + t/2}\,2m|D|$.
(d) If $m$ is even, or $v_2(D) \in \{2, 3\}$, and $p = m^2D^2 + t^2$ is prime, then $a_p(E_D) = \pm 2t$.
(e) If $D$ is fourth-power-free and $v_2(D) \le 1$, then $w(E_D) = S(D)\prod_{\ell\ \mathrm{odd},\ v_\ell(D) = 2}\left(\frac{-1}{\ell}\right)$.
In particular, for squarefree $D$ the sign of the main term of $a_p$ in (a) and (b) is $w(E_D)\,(-1)^{(m-1)/2}$.

In words: the sign of the functional equation of $y^2 = x^3 - Dx$ can be read off a single Frobenius trace, at the
primes just above $(mD)^2$. There the normalized Frobenius in $SU(2)$ lies within an angle of about $t/(m|D|)$ of
$\pm I$, and the theorem says which of the two central elements it is near.

**Theorem 2** (WB-0018.002, Section 2). For $x^3 + y^3 = D$, $D > 0$ cube-free and prime to 3, the trace $a_p$ at the
primes $p = N(mD + b\omega)$, resp. $3p = N(mD + b\omega)$, is an explicit function of $(D \bmod 9,\ m \bmod 3,\ b \bmod 3)$
times $mD$ plus a multiple of $b$. For squarefree $D$ and $3 \nmid m$ its main term has the sign $w(C_D)\left(\frac m3\right)$
on the first lines if $D \equiv \pm1, \pm4 \bmod 9$, and on the second if $D \equiv \pm 2 \bmod 9$; and $w(C_D) = +1$
exactly when $D \equiv 1, 2, 5 \bmod 9$.

In words: the same as Theorem 1, with $\mathbb Q(\omega)$ in place of $\mathbb Q(i)$ and the character $(\cdot/3)$ in place
of $(-1)^{(m-1)/2}$; which of two lines of primes carries the sign depends on $D$ modulo 9.

**Theorem 5.1** (WB-0018.010). For $\lambda \in \mathbb Q \setminus \{0, 1\}$, the exponent-three Heisenberg cover of
$\mathbb P^1 \setminus \{0, 1, \infty\}$, pointed at $\lambda$, compactifies to the elliptic curve $Y^2 = X^3 + j(\lambda)^2$,
where $j(\lambda) = 256(\lambda^2-\lambda+1)^3/(\lambda^2(\lambda-1)^2)$; it is 3-isogenous to $x^3 + y^3 = \lambda(\lambda-1)$.

**Theorems 5.5 and 5.6** (WB-0018.014, WB-0018.015). $Ш(x^3 + y^3 = \lambda(\lambda - 1))[\psi] \cong (\mathbb Z/3)^2$ for
$\lambda = 30, 51, 60, 69, 85, 102, 106, 116, 132, 142, 150$, and $Ш(y^2 = x^3 - \lambda(\lambda - 1)x) \ne 0$ for
$\lambda = 74, 83, 113, 137, 139$, each with an explicit curve that has points over $\mathbb R$ and every $\mathbb Q_p$ and
none over $\mathbb Q$.

**Theorem 6.1** (WB-0018.020). At each of Ogg's fifteen primes every weight-two newform of level $p$ has $L(f,1) \ne 0$;
at every prime $p \le 97$ the newforms with $L(f,1) = 0$ span exactly $g(X_0(p)^+)$ dimensions.

**Proposition 8.1** (WB-0018.022). For $a, b \in \mathbb Q^\times$, a pair $(a, b)$ of classes modulo cubes that is the
class of a local point of $\mathbb P^1 \setminus \{0,1,\infty\}$ at every place is the pair of a rational point, or comes
only from the punctures, or is a twin (a non-trivial element of $Ш[\psi]$ of $x^3 + y^3 = ab$); the second case cannot
occur when $x^3 + y^3 = ab$ has positive rank. At exponent $n \ge 4$ the covering has genus at least 3, and no such
trichotomy holds.

**Proposition 10.1** (WB-0018.024). $\mathbb Q(D^{1/3})$ and $x^3 + y^3 = D$ carry the same cubic character of
$\mathbb Q(\omega)$, at weight 0 and at weight 1; $\mathbb Q(D^{1/4})$ and $y^2 = x^3 - Dx$ the same quartic character of
$\mathbb Q(i)$.

The other statements are Proposition 3.1 (the Mordell–Weil lattice of a CM curve over its CM field), Theorem 4.1 (rank
exactly two and a basis for 132 curves $y^2 = x^3 - Dx$), Propositions 5.2–5.4 (points, divisibility and local
conditions along $D = \lambda(\lambda-1)$), Proposition 7.1 (the S6 family as a quadratic twist of the universal
curve), Proposition 9.1 (a point-count identity on rational elliptic surfaces), Proposition 11.1 (the four surfaces
in $E_8$) and Proposition 12.1 (fibre types of the S6 family).

**What is supplied here, and what isn't ours.** The formulas for $a_p$ of $E_D$ and $C_D$ through quartic and cubic
residue symbols are classical (Ireland–Rosen, ch. 18), and the root numbers of both families are Birch and Stephens's;
we recompute them from Rohrlich's local root numbers and, at 2 and 3, from Várilly-Alvarado's lemma and the
functional equation. What is supplied for Theorems 1 and 2 is the reading of the root number from one trace at
explicit primes. Theorem 5.1 at $\lambda = 3$, with $Y^2 = X^3 + 9$, and the 3-isogeny descent at $\lambda = 3$ are
Theorems E.110 and E.111 of the research return SECTION_GHOSTS [SG]; we prove Theorem 5.1 for every $\lambda$ and show
that the conclusion of E.111 that Ш has no 3-primary part fails at $\lambda = 30$. The level-3 example of a pair that is
everywhere locally the pair of a point and not globally, $(1,1)$ with the Fermat cubic, is from a research return in
progress [R]; Proposition 8.1 is the trichotomy it leads to. The Mordell–Weil lattices of rational elliptic surfaces (Shioda;
[SS]), the local height at an $I_n$ fibre [Si88], Ogg's characterization of his primes [Og] and the finiteness theorems of
Kolyvagin–Logachev and Kato [KL] are standard. The non-vanishing at Ogg's primes is a finite computation that existing
tables of modular forms contain implicitly; we haven't compared. A search of the literature hasn't been completed, and
we claim no priority for any statement.

## Why the proofs work

A prime $\pi = m|D| + ti$ of $\mathbb Z[i]$ (or $mD + b\omega$ of $\mathbb Z[\omega]$) is congruent modulo the odd part of
$D$ to a unit times a rational number. The quartic (cubic) residue character modulo $D$ is trivial on rational numbers,
so the residue symbol of $D$ at $\pi$, which fixes $a_p$, is decided by the unit and by the data at 2 (at 3), and these
are what the local root numbers are made of. Along $D = \lambda(\lambda-1)$ the three-point cover supplies rational
points; the 3-isogeny descent has explicit local conditions (Proposition 5.4), so an analytic order 9 can be matched by
an exact count of Selmer classes, and every class outside the image of the points is a plane cubic without rational
points.

## 1. Theorem 1: the root number of $y^2 = x^3 - Dx$ as the sign of a Frobenius trace

### Notation

$E_D : y^2 = x^3 - Dx$, $D \in \mathbb Z \setminus \{0\}$; for a prime $p \nmid 2D$, $a_p = p + 1 - \#E_D(\mathbb F_p)$. An
element $\pi = a + bi$ of $\mathbb Z[i]$ is *primary* if $\pi \equiv 1 \bmod (2+2i)$, equivalently $b$ is even and
$a + b \equiv 1 \bmod 4$; every prime of $\mathbb Z[i]$ not associate to $1+i$ has exactly one primary associate [Co,
§4.B, p. 65]. For a prime $\pi \nmid \alpha$, $(\alpha/\pi)_4 \in \{\pm1, \pm i\}$ and
$(\alpha/\pi)_4 \equiv \alpha^{(N\pi-1)/4} \bmod \pi$; for $\beta = \prod_j \theta_j$ (primes, with multiplicity) prime to
$\alpha$, $(\alpha/\beta)_4 = \prod_j (\alpha/\theta_j)_4$, and for odd $n > 0$, $(\alpha/n)_4$ is this symbol with
$\beta = n$. Without an index, $(\cdot/n)$ is the Jacobi symbol. $S(D)$ and $\kappa(D)$ are as in the results; they
depend only on the sign of $D$ and on $D \bmod 16$.

### Inputs

**(T) Trace formula** [IR, ch. 18 §4, Theorem 5; from memory, not opened]. For $p \nmid 2D$: $a_p = 0$ if
$p \equiv 3 \bmod 4$; if $p \equiv 1 \bmod 4$ and $p = \pi\bar\pi$ with $\pi$ primary, then
$a_p(E_D) = \overline{(D/\pi)_4}\,\pi + (D/\pi)_4\,\bar\pi = 2\,\mathrm{Re}\big(\overline{(D/\pi)_4}\,\pi\big)$.
The right side is unchanged under $\pi \mapsto \bar\pi$, since $(D/\bar\pi)_4 = \overline{(D/\pi)_4}$ for rational $D$. The
normalization (which of $\pi, \bar\pi$, and the sign) was fixed and checked by counting points: 1,357 counts in
`checks/bsd_family.py` and 160 random counts with $|D| \le 120$ in `checks/o55_identity_check.py`, all equal.

**(R) Quartic reciprocity** [Co, Theorem 4.21, p. 66]: for distinct primary primes $\pi, \theta$,
$(\theta/\pi)_4 = (\pi/\theta)_4\,(-1)^{\frac{N\theta-1}{4}\cdot\frac{N\pi - 1}{4}}$. Both sides are multiplicative, and
$\frac{xy-1}{4} \equiv \frac{x-1}{4} + \frac{y-1}{4} \bmod 2$ for $x \equiv y \equiv 1 \bmod 4$, so the law holds for coprime
primary non-units. For odd $n > 0$ put $n^* = (-1)^{(n-1)/2} n$. It is a product of primary primes (a rational
$\ell \equiv 3 \bmod 4$ gives the primary prime $-\ell$, and $\ell \equiv 1 \bmod 4$ splits into two conjugate primary primes),
and $Nn^* = n^2 \equiv 1 \bmod 8$, so
$$(n^*/\pi)_4 = (\pi/n)_4 \qquad (\pi \text{ primary},\ \pi \nmid n). \tag{R'}$$

**(S) Supplements** [Co, (4.22) and Theorem 4.23(i), p. 66]: for primary $\pi = a + bi$,
$(i/\pi)_4 = i^{-(a-1)/2}$, $((1+i)/\pi)_4 = i^{(a-b-1-b^2)/4}$ and $(2/\pi)_4 = i^{ab/2}$; from the definition,
$(-1/\pi)_4 = (-1)^{(p-1)/4}$.

**(J) Symbols with a rational odd modulus.** For odd $n > 0$ and a rational integer $r$ prime to $n$,
$$(r/n)_4 = 1,\qquad (i/n)_4 = \left(\tfrac{2}{n}\right),\qquad ((1+i)/n)_4 = i^{-(n^2-1)/8}.$$
*Proof.* All three are multiplicative in $n$ (for the last, $(xy)^2 - 1 \equiv (x^2-1) + (y^2-1) \bmod 64$ for odd $x, y$),
so take $n = \ell$ prime. If $\ell \equiv 3 \bmod 4$, then $\ell$ is prime in $\mathbb Z[i]$, $N\ell = \ell^2$, and Frobenius
modulo $\ell$ is complex conjugation. Then $r^{(\ell^2-1)/4} = (r^{\ell-1})^{(\ell+1)/4} \equiv 1$;
$i^{(\ell^2-1)/4} = (-1)^{(\ell^2-1)/8}$; and $(1+i)^{\ell} \equiv 1 - i$ gives $(1+i)^{\ell - 1} \equiv -i$, so
$((1+i)/\ell)_4 = (-i)^{(\ell+1)/4} = i^{-(\ell^2-1)/8}$ because $(\ell+1)(\ell-3) \equiv 0 \bmod 32$. If $\ell \equiv 1 \bmod 4$,
then $\ell = \lambda\bar\lambda$ and $(\alpha/\bar\lambda)_4 = \overline{(\bar\alpha/\lambda)_4}$. So $(r/\ell)_4 = |(r/\lambda)_4|^2 = 1$;
$(i/\ell)_4 = (i/\lambda)_4\overline{(-i/\lambda)_4} = (i/\lambda)_4^2 = i^{(\ell-1)/2} = (-1)^{(\ell-1)/4}$; and, with
$1 - i = -i(1+i)$, $((1+i)/\ell)_4 = \overline{(-i/\lambda)_4} = (i/\lambda)_4 = i^{(\ell-1)/4} = i^{-(\ell^2-1)/8}$ because
$(\ell-1)(\ell+3) \equiv 0 \bmod 32$. In both cases $(-1)^{(\ell^2-1)/8} = (2/\ell)$. $\square$

### Proof of Theorem 1

Write $D = s\,2^e n$ with $s = \pm 1$ and $n > 0$ odd. Multiplicativity and (R') give, for primary $\pi \nmid 2D$,
$$\chi := (D/\pi)_4 = (-1)^{\frac{p-1}{4}\left([s<0] + \frac{n-1}{2}\right)}\,(2/\pi)_4^{\,e}\,(\pi/n)_4 . \tag{1}$$
For odd $D$ ($e = 0$), $[s<0] + \frac{n-1}{2}$ is even if and only if $D \equiv 1 \bmod 4$. Put $A = m|D|$, so $n \mid A$.

*Lemma 1.1.* (i) If $p = A^2 + t^2$ with $A$ odd, the primary $\pi = a + bi$ has $a = \pm A$, $b = \pm t$, so $\pi \equiv bi \bmod n$
and $(\pi/n)_4 = (b/n)_4 (i/n)_4 = (2/n)$ by (J). (ii) If $A$ is even, then $a = \pm t$ and $b = \pm A \equiv 0 \bmod n$, so
$(\pi/n)_4 = (a/n)_4 = 1$. (iii) If $2p = A^2 + t^2$ with $A, t$ odd, put $\pi_0 = u + vi$, $u = \frac{A+t}{2}$, $v = \frac{t-A}{2}$; then
$(1+i)\pi_0 = A + ti \equiv ti \bmod n$, $N\pi_0 = p$, and by (J) $(\pi_0/n)_4 = (i/n)_4\,((1+i)/n)_4^{-1} = i^{3k}$ with
$k := (n^2-1)/8$. $\square$

In each case $\pi$ lies in a class of $(\mathbb Z[i]/n)^\times$ that is a rational number times a unit (times $(1+i)^{-1}$
in (iii)); the character $(\cdot/n)_4$ is trivial on rational numbers, so its value is read off from the unit. Throughout,
$a_p = 2\,\mathrm{Re}(\bar\chi\pi)$ by (T): if $\chi = \pm 1$ then $a_p = 2\chi a$, and if $\chi = \pm i$ then
$a_p = 2\,\mathrm{Im}(\chi)\, b$.

**(a), $D$ odd, $D \equiv 3 \bmod 4$.** By (1) and Lemma 1.1(i), $\chi = (-1)^{(p-1)/4}(2/n)$ is real. As $A^2 \equiv 1 \bmod 8$,
$\frac{p-1}{4} \equiv \left(\frac t2\right)^2 \equiv \frac t2 \bmod 2$. Primary means $a \equiv 1 + b \equiv 1 + t \bmod 4$, so
$a = (-1)^{\frac{A-1}{2} + \frac t2} A$. Hence $a_p = 2\chi a = 2A\,(2/n)(-1)^{(A-1)/2} = 2A\left(\frac{-2}{n}\right)(-1)^{(m-1)/2}$, using
$\frac{A-1}{2} \equiv \frac{m-1}{2} + \frac{n-1}{2}$. For $D \equiv 3 \bmod 4$, $\left(\frac{-2}{|D|}\right) = S(D)$; this is a check of the eight
classes $D \bmod 16 \in \{3, 7, 11, 15\}$ with both signs (for example $D = 3$: $(-2/3) = 1 = (-1)(-1)$; $D = -5 \equiv 11$:
$(-2/5) = -1 = (+1)(-1)$).

**(c), $D \equiv 1 \bmod 4$, $p = A^2 + t^2$.** Now the first factor of (1) is 1, so $\chi = (2/n)$, and the same computation
gives $a_p = 2A\left(\frac{-2}{n}\right)(-1)^{(m-1)/2 + t/2}$. The sign changes with $t/2 \bmod 2$, so these primes carry no sign
of $D$ on average.

**(a), $D \equiv 2 \bmod 4$** ($e = 1$, $A = 2mn$, $A/2$ odd, $t$ odd). By Lemma 1.1(ii), $(\pi/n)_4 = 1$; $b = \pm A \equiv 2 \bmod 4$
forces $a \equiv 3 \bmod 4$; $\frac{p-1}{4} \equiv (A/2)^2 + \frac{t^2-1}{4} \equiv 1 \bmod 2$, so $(-1/\pi)_4 = -1$ and
$(n/\pi)_4 = (-1)^{(n-1)/2}$; and $(2/\pi)_4 = i^{ab/2}$ with $ab/2$ odd. So $\chi = (-1)^{[s<0] + (n-1)/2}\, i^{ab/2} = \pm i$
and $a_p = 2\,\mathrm{Im}(\chi)\,b$. Write $b = \beta A$ with $\beta = \pm1$; then
$\mathrm{Im}\, i^{ab/2} = (-1)^{(ab/2 - 1)/2} = \beta\,(-1)^{(aA/2-1)/2}$, and
$a_p = 2A\,(-1)^{[s<0] + \frac{n-1}{2} + \frac{a-1}{2} + \frac{m-1}{2} + \frac{n-1}{2}} = 2A\,(-1)^{[s<0] + 1 + \frac{m-1}{2}}
= \operatorname{sgn}(-D)(-1)^{(m-1)/2}\,2A$, while $S(D) = \operatorname{sgn}(-D)$ for even $D$.

**(b), $D \equiv 1 \bmod 4$, $2p = A^2 + t^2$.** By (1), $\chi = (\pi/n)_4$. The primary prime above $p$ can be taken as
$\pi = \epsilon\pi_0$, since $a_p$ is symmetric in $\pi, \bar\pi$. If $u$ is odd ($A \equiv t \bmod 4$), $\epsilon = (-1)^{(t-1)/2}$; if $u$
is even ($A \equiv t + 2 \bmod 4$), $\epsilon = i\,(-1)^{(A-1)/2}$ (from $i\pi_0 = -v + ui$ and $-i\pi_0 = v - ui$). With Lemma 1.1(iii)
and $(i/n)_4 = (2/n) = i^{2k}$,
$$\kappa_0 := \bar\chi\,\epsilon = \begin{cases} (-1)^{(t-1)/2}\, i^{-3k} & (u \text{ odd}),\\ (-1)^{(A-1)/2}\, i^{1-k} & (u \text{ even}).\end{cases}$$
Since $2\,\mathrm{Re}(\kappa_0(u + vi))$ equals $A + t$, $-(A+t)$, $A - t$, $t - A$ for $\kappa_0 = 1, -1, i, -i$, we get
$a_p = \sigma A + \tau t$ with $\sigma = \mathrm{Re}(\kappa_0(1-i))$ and $\tau = \mathrm{Re}(\kappa_0(1+i))$. By $k \bmod 4$:

| $k = (n^2-1)/8 \bmod 4$ | $n \bmod 16$ | $\sigma\,(-1)^{(A-1)/2}$ | $\tau\,(-1)^{(t-1)/2}$ |
|---|---|---|---|
| 0 | $\pm 1$ | $+1$ | $+1$ |
| 1 | $\pm 3$ | $+1$ | $-1$ |
| 2 | $\pm 7$ | $-1$ | $-1$ |
| 3 | $\pm 5$ | $-1$ | $+1$ |

Both columns come out the same for $u$ odd and $u$ even (for $u$ odd use $(-1)^{(t-1)/2} = (-1)^{(A-1)/2}$, for $u$ even
$(-1)^{(A-1)/2} = -(-1)^{(t-1)/2}$). Finally $(-1)^{(A-1)/2} = (-1)^{(m-1)/2}(-1)^{(n-1)/2}$, and since $D \equiv 1 \bmod 4$, $n \equiv 1 \bmod 4$
if and only if $D > 0$:

| $D \bmod 16$ ($n \bmod 16$ for $D>0$; for $D<0$) | $(-1)^{(n-1)/2}\,\sigma(-1)^{(A-1)/2}$ | $S(D)$ | $\tau(-1)^{(t-1)/2}$ | $\kappa(D)$ |
|---|---|---|---|---|
| 1 (1; 15) | $+1$; $-1$ | $+1$; $-1$ | $+1$; $+1$ | $+1$ |
| 5 (5; 11) | $-1$; $+1$ | $-1$; $+1$ | $+1$; $+1$ | $+1$ |
| 9 (9; 7) | $-1$; $+1$ | $-1$; $+1$ | $-1$; $-1$ | $-1$ |
| 13 (13; 3) | $+1$; $-1$ | $+1$; $-1$ | $-1$; $-1$ | $-1$ |

So $\sigma = S(D)(-1)^{(m-1)/2}$ and $\tau = \kappa(D)(-1)^{(t-1)/2}$. Multiplying the two columns,
$S(D)\kappa(D) = (-1)^{(n-1)/2}(-1)^{k} = \left(\frac{-1}{n}\right)\left(\frac{2}{n}\right) = \left(\frac{-2}{n}\right)$, which is the form
of the sign used in (c).

**(d).** In each case $\chi$ is real and $a = \pm t$ is the odd coordinate, so $a_p = 2\chi a = \pm 2t$. For $D$ odd and $m$
even: Lemma 1.1(ii) and (1). For $D \equiv 2 \bmod 4$ and $m$ even: $4 \mid A$, so $(-1/\pi)_4 = 1$ and $ab/2$ is even. For
$v_2(D) = 2$: $(2/\pi)_4^2 = \left(\frac{2}{p}\right) = 1$, since $p \equiv t^2 \equiv 1 \bmod 8$. For $v_2(D) = 3$: $8 \mid b$, so
$(2/\pi)_4 = i^{ab/2} = 1$.

**(e).** $w(E) = \prod_v W_v(E)$ with $W_\infty = -1$ and $W_v = 1$ at primes of good reduction [Ro, as quoted in VA, §4,
p. 7]. For $\ell \ge 5$, $E_D$ has potentially good reduction at $\ell$, $v_\ell(\Delta) = 3v_\ell(D)$ and
$e = 12/\gcd(12, 3v_\ell(D))$, and [Ro, Proposition 2(v), p. 126] gives $W_\ell = (-2/\ell)$ for $v_\ell(D)$ odd ($e = 4$)
and $(-1/\ell)$ for $v_\ell(D) = 2$ ($e = 2$). At 3 and at 2 we use [VA, Lemma 4.7, p. 12] with $\alpha = -D$ in the range
$v_2(\alpha) \le 1$ that the theorem needs, in this form: $W_3 = -1$ if and only if $v_3(D) = 2$, which is the rule for
$\ell \ge 5$ at $\ell = 3$, as $(-2/3) = 1$ and $(-1/3) = -1$; and, writing $\alpha = 2^{v}\alpha_2$ with $\alpha_2$ odd,
$$W_2 = -1 \iff \big(v = 0 \text{ and } \alpha_2 \equiv 1, 5, 9, 11, 13, 15 \bmod 16\big) \text{ or } \big(v = 1 \text{ and } \alpha_2 \equiv 1, 3 \bmod 8\big).$$
The product of these local factors is certified by the functional-equation test below for all 90 fourth-power-free
$|D| \le 60$ with $v_2(D) \le 1$. Hence
$w(E_D) = -W_2(-D)\left(\frac{-2}{|D|_{\rm odd}}\right)\prod_{v_\ell(D) = 2}\left(\frac{-1}{\ell}\right)$, and
$-W_2(-D)\left(\frac{-2}{|D|_{\rm odd}}\right) = S(D)$ is a finite check over the sign of $D$ and $D \bmod 16$ (96 of 96
values $0 < |D| \le 64$ with $v_2(D) \le 1$, `checks/o55_theorem1_check.py`). $\square$

For fourth-power-free $D$ divisible by $\ell^2$ with $\ell \equiv 3 \bmod 4$, the sign of the main term at these primes is
therefore $S(D)(-1)^{(m-1)/2}$, which is $-w(E_D)(-1)^{(m-1)/2}$ for each such $\ell$. Replacing $D$ by $Dk^4$ gives an isomorphic
curve and moves the line $m$ to $mk^4$, consistently with (a)–(d). The hypotheses $\gcd(t, D) = 1$ and $p \nmid 2D$ are
automatic: a prime $\ell \mid \gcd(t, mD)$ would give $\ell^2 \mid p$ or $\ell^2 \mid 2p$.

### Checks

- `checks/o55_theorem1_check.py 200 9 300`: all fourth-power-free $0 < |D| \le 200$, $m \le 9$, $t \le 300$: (a) at
  29,762 primes, (b) at 15,911, (c) at 14,994, (d) at 56,150, with no exception. All 32 residue cells
  $(n \bmod 16, m \bmod 4, t \bmod 4)$ of (b) and of (c) occur.
- `checks/o55_identity_check.py 120 7 200` (data `checks/o55_rootnumbers_D60.json`): for all 114 fourth-power-free
  $|D| \le 60$ the test $F(1/y) = w\,y^2 F(y)$, $F(y) = \sum a_n e^{-2\pi n y/\sqrt N}$, holds at $y = 1.13$ and $1.27$ with
  $w = \pm1$ to $10^{-6}$, with $N$ from Tate's algorithm (`checks/o55_ec.py`). This certifies conductor and root number.
  Statement (e) holds for the 90 of them with $v_2(D) \le 1$.

## 2. Theorem 2: the root number of $x^3 + y^3 = D$ as a sign of Frobenius traces, by the class of $D$ modulo 9

$D > 0$ throughout ($C_{-D} \cong C_D$ by $(x,y) \mapsto (-x,-y)$). Weierstrass model: $W_D : Y^2 = X^3 - 432D^2$, with
$X = 12D/(x+y)$, $Y = 36D(x-y)/(x+y)$. Let $\omega = e^{2\pi i/3}$; $\pi = a + b\omega$ is *primary* if $\pi \equiv 2 \bmod 3$
[Co, p. 64, where the condition is taken up to sign; the cubic symbol doesn't see the sign], and
$(\alpha/\pi)_3 \equiv \alpha^{(N\pi-1)/3} \bmod \pi$.

**Lemma 2.1.** (a) *Trace formula* [IR, ch. 18 §3; from memory, not opened]: for $p \equiv 1 \bmod 3$, $p = \pi\bar\pi$ with
$\pi \equiv 2 \bmod 3$, $a_p(C_D) = -2\,\mathrm{Re}\big(\overline{(D/\pi)_3}\,\pi\big)$, and $a_p = 0$ for $p \equiv 2 \bmod 3$. The
convention is fixed by point counts on $W_D$: 3,994 of 3,994 agree, and none or 1,344 for each of the other three
conventions (`checks/o55_cubic_family.py validate`).
(b) *Conductor and fibres* [Tate's algorithm, `checks/o55_ec.py`; the classes at 2 and 3 checked on representatives, all
cube-free $D \le 80$]: $N = 2^{f_2}3^{f_3}\prod_{\ell \mid D,\ \ell \ge 5}\ell^2$ with $f_2 = 2$ if $2 \mid D$ and 0 otherwise,
$f_3 = 2$ if $D \equiv \pm 2 \bmod 9$, 3 if $D \equiv \pm1, \pm4 \bmod 9$, and 5 if $3 \mid D$. At $\ell \mid D$, $\ell \ne 3$, the fibre is of
type IV if $\ell \,\Vert\, D$ and IV* if $\ell^2 \,\Vert\, D$; at a fibre of type IV, $c_\ell = 3$ if $\ell \equiv 1 \bmod 3$ and $c_\ell = 1$
otherwise. At 3: IV* ($D \equiv \pm1, \pm4$), III* ($D \equiv \pm 2$, $c_3 = 2$), II* ($3 \,\Vert\, D$), II ($9 \,\Vert\, D$).
(c) *Root numbers*: for squarefree $D > 0$ prime to 3, $w(C_D) = -W_3(D)\left(\frac D3\right)$, where $W_3(D) = -1$ if and only if
$D \equiv \pm 1 \bmod 9$. So $w(C_D) = +1$ exactly when $D \equiv 1, 2, 5 \bmod 9$.

*Proof of (c).* $W_\infty = -1$; at $\ell \ge 5$ with $\ell \,\Vert\, D$ the reduction is potentially good with $e = 3$, and
$W_\ell = (-3/\ell) = (\ell/3)$ [Ro, Proposition 2(v)]. The curve over $\mathbb Q_v$ depends only on the class of $D$ in
$\mathbb Q_v^\times/\mathbb Q_v^{\times 3}$, as $W_D$ is the sextic twist by $-432D^2$. Over $\mathbb Q_2$ every unit is a cube, so
$W_2$ depends only on $v_2(D) \bmod 3$; over $\mathbb Q_3$, for $D$ prime to 3, only on $D \bmod 9$ up to sign. So
$w(C_D) = -W_2 W_3 \prod_{\ell \mid D_{\rm odd}} (\ell/3)$, where $W_2$ takes one value for $v_2(D) = 1$ and is 1 for odd $D$
(good reduction), and $W_3$ takes one value on each of the classes $\pm1$, $\pm2$, $\pm4$ modulo 9. Root numbers certified
by the functional equation (`checks/o55_cubic_family.py rootnumbers 80`, all 68 cube-free $D \le 80$) fix these values
from representatives: $w(C_1) = +1$ gives $W_3 = -1$ on $\pm1$; $w(C_7) = -1$ gives $W_3 = +1$ on $\pm 2$; $w(C_5) = +1$
gives $W_3 = +1$ on $\pm 4$; then $w(C_2) = +1$ gives $W_2 = -1 = (2/3)$ for $v_2(D) = 1$. So $W_2\prod_{\ell\mid D_{\rm odd}}(\ell/3) = (D/3)$,
and $w(C_D) = -W_3(D)(D/3)$. Going through the six classes gives the last assertion. $\square$

The root number is not a character of $D \bmod 9$: with $(\mathbb Z/9)^\times = \langle 2\rangle \cong \mathbb Z/6$, it is $+1$
exactly on the exponents $-1, 0, 1$.

**Theorem 2** (WB-0018.002). Let $D > 0$ be cube-free and prime to 3 in (a) and (b), and squarefree and prime to 3 in
(c). Put $J := (D^2-1)/3 \bmod 3$, so $J = 0, 1, 2$ for $D \equiv \pm1, \pm2, \pm4 \bmod 9$, and $A = mD$; let
$u = \epsilon\omega^j$ ($\epsilon = \pm1$, $j \in \mathbb Z/3$) be the unique unit that makes the element named below $\equiv 2 \bmod 3$.
(a) If $A + b \not\equiv 0 \bmod 3$ and $p = A^2 - Ab + b^2 = N(A + b\omega)$ is prime, then, with $u(A + b\omega) \equiv 2 \bmod 3$,
$$a_p(C_D) = -2\epsilon\,\mathrm{Re}\big(\omega^{\,j - J(j+1)}\,(A + b\omega)\big).$$
(b) If $A + b \equiv 0 \bmod 3$ and $p = (A^2 - Ab + b^2)/3$ is prime, then, with $\pi_0 = (A + b\omega)/(1-\omega)$ and
$u\pi_0 \equiv 2 \bmod 3$,
$$a_p(C_D) = -2\epsilon\,\mathrm{Re}\big(\omega^{\,j - J(j+2)}\,\pi_0\big).$$
(c) Let $3 \nmid m$. If $D \equiv \pm1, \pm4 \bmod 9$, then at the primes of (a) $a_p = c\,mD + c'b$ with $c, c' \in \{\pm1, \pm2\}$ and
$\operatorname{sign} c = w(C_D)\left(\frac{m}{3}\right)$ for every admissible residue of $b$. If $D \equiv \pm 2 \bmod 9$, the same holds
at the primes of (b), with $c = \pm 1$. On the other lines in each case, and for $3 \mid m$, the sign of $c$ changes with $b$.

*Proof.* (J3) For $n > 0$ prime to 3 and a rational $r$ prime to $n$: $(r/n)_3 = 1$, $(\omega/n)_3 = \omega^{(n^2-1)/3}$ and
$((1-\omega)/n)_3 = \omega^{-(n^2-1)/3}$. Take $n = \ell$ prime. If $\ell \equiv 2 \bmod 3$ (inert, Frobenius is conjugation),
$r^{(\ell^2-1)/3} = (r^{\ell-1})^{(\ell+1)/3} \equiv 1$; $\omega^{(\ell^2-1)/3}$ directly; and $(1-\omega)^{\ell+1} \equiv
(1-\omega^2)(1-\omega) = 3$, so $(1-\omega)^{\ell-1} \equiv 3/(1-\omega)^2 = -\omega^2$ and the symbol is
$(-\omega^2)^{(\ell+1)/3} = \omega^{2(\ell+1)/3}$, as $(\ell+1)/3$ is even. If $\ell = \lambda\bar\lambda \equiv 1 \bmod 3$, then
$(r/\ell)_3 = |(r/\lambda)_3|^2 = 1$, $(\omega/\ell)_3 = \omega^{2(\ell-1)/3}$, and with $1 - \omega^2 = -\omega^2(1-\omega)$,
$((1-\omega)/\ell)_3 = \overline{(\omega^2/\lambda)_3} = \omega^{(\ell-1)/3}$. All exponents agree with $\pm(\ell^2-1)/3$ modulo 3 (for
example $2(\ell+1)/3 + (\ell^2-1)/3 = (\ell+1)^2/3 \equiv 0$), and $(xy)^2 - 1 \equiv (x^2-1) + (y^2-1) \bmod 9$ for $x, y$ prime to 3
gives multiplicativity. Cubic reciprocity [Co, Theorem 4.12, p. 63], with $(-1/\pi)_3 = 1$: each prime factor of $D$ is
$\pm$ a primary prime or a product of two conjugate primary primes, so $(D/\pi)_3 = (\pi/D)_3$. In (a),
$u(A + b\omega) \equiv \epsilon\omega^j b\omega \bmod D$, so $\chi = (D/\pi)_3 = \omega^{J(j+1)}$ by (J3); in (b),
$\pi_0 \equiv b\omega(1-\omega)^{-1}$, so $\chi = \omega^{J(j+2)}$ ($\gcd(b, D) = 1$ is automatic: $\ell \mid \gcd(b, A)$ gives $\ell^2 \mid p$
or $\ell^2 \mid 3p$). Then $a_p = -2\mathrm{Re}(\bar\chi\pi)$ by Lemma 2.1(a). For (c): $(\epsilon, j)$ depends only on
$(A \bmod 3, b \bmod 3)$, $J$ on $D \bmod 9$, and for squarefree $D$ prime to 3 so does $w$ (Lemma 2.1(c)). The main coefficient
$c = -2\epsilon\,\mathrm{Re}(\omega^{j - J(j+1)})$ (resp. $-2\epsilon\,\mathrm{Re}(\omega^{j-J(j+2)}/(1-\omega))$) is therefore a function
on a finite set of residues, and (c) is the check of that table: 36 cells for (a) (`checks/o55_cubic_special_out.txt`)
and the classes of $b \bmod 9$ for (b) (`checks/o55_cubic_companion_out.txt`). $\square$

**Checks.** (a) holds exactly at 8,546 of 8,546 primes ($D \le 150$ cube-free and prime to 3, $m \le 6$, $|b| \le 60$;
`checks/o55_cubic_special.py 1 150 6 60`). Values of $c$ in (a) by $(D \bmod 9, m \bmod 3, b \bmod 3)$, for example: for
$D \equiv 1$, $(1,0)\!:+2$, $(1,1)\!:+1$, $(2,0)\!:-2$, $(2,2)\!:-1$; for $D \equiv 8$, $(1,0)\!:-2$, $(1,2)\!:-1$, $(2,0)\!:+2$,
$(2,1)\!:+1$; for $m \equiv 0$, $c = -1$ ($b \equiv 1$) and $+1$ ($b \equiv 2$) in every class.

**Remark 2.2** (the three classes). On the lines with $u = 1$ ($A \equiv 2$, $b \equiv 0 \bmod 3$), $a_p = -2A\,\mathrm{Re}(\omega^{-J}) + O(b)$:
the main term is $-2A$ for $J = 0$ and $+A$ for $J = 1, 2$. The three classes cancel like $1 + \omega + \bar\omega$ in the
unweighted sum over the six classes of $D \bmod 9$. Weighted by the root number they don't: the sum of $w\,c$ over the six
classes is $+8$ for $(m, b) \equiv (1, 0)$ and $-8$ for $(2, 0)$, $\pm 2$ on the other classes of $b$, and 0 for $3 \mid m$.

**Remark 2.3** (computed: a family run). For the 273 curves $C_D$, $D$ squarefree, prime to 3, $300 \le D \le 900$, and
all split primes up to $6.19\cdot10^7$ (`checks/o55_cubic_run.py`, analysis `checks/o55_family_analyze.py`, output
`checks/o55_cubic_family_analysis.txt`):
- The root-number-weighted mean of $a_p$ has spikes at $p/N = m^2/36$ for $m \not\equiv 0 \bmod 3$, of sign $(m/3)$: for
  $m = 1, 2, 4, 5, 7, 8$ the heights are $+19.9, -7.3, +9.4, -10.2, +15.9, -6.2$ ($f_3 = 2$) and
  $+17.8, -6.6, +7.4, -9.6, +13.1, -6.2$ ($f_3 = 3$), and there are none at $m = 3, 6$ and no signal below $p/N = 1/36$.
  The location: the primes of Theorem 2 lie on the line $\{mD + b\omega\}$, whose norm is smallest, $\frac34(mD)^2$, at
  $b = mD/2$; with $N = 27D^2$ that is $p/N = m^2/36$, and for $f_3 = 2$ the other line has minimal norm $(mD)^2/4$ over
  $N = 9D^2$, again $m^2/36$. For $E_D$ the line is $\{m|D| + ti\}$ with minimum $m^2D^2$ at $t = 0$ and $N = 64D^2$, hence
  $m^2/64$.
- Over 63 bins of $p/N$, $\chi^2$ against zero is 364 ($f_3 = 2$) and 562 ($f_3 = 3$) for all primes, and 80 and 131
  after the exact sums over the primes of Theorem 2 are subtracted. These lines carry most of the signal, not all: the
  remainder is still significant for $f_3 = 3$, with excesses of 3–4 standard errors near $p/N \approx 0.10$, $0.28$,
  $0.89$, $1.12$, $1.41$. It is not identified.
- The Mestre–Nagao sums: $+0.265$ (standard error 0.079) for the 132 curves of root number $+1$, $-0.315$ (0.023) for the
  141 of root number $-1$.
- For the 132 curves with $w = +1$ (`checks/o55_cubic_lvalues.py`), with $\Omega$ the real period of the global minimal
  model and the Tamagawa numbers from Tate's algorithm: $L(C_D,1) = 0$ for 30 curves, and for the other 102,
  $(L/\Omega)/\prod c_p$ is a perfect square to within $10^{-8}$: 1 (65 curves), 4 (23), 9 (9), 16 (4), 25 (1). The torsion is
  trivial here, so these are analytic orders of Ш.

## 3. The Mordell–Weil lattice of a CM curve over its CM field is square or hexagonal

**Proposition 3.1** (WB-0018.003). Let $E/\mathbb Q$ have CM by the maximal order $\mathcal O_K$ of $K = \mathbb Q(i)$
($j = 1728$, such as $E_D$) or $K = \mathbb Q(\omega)$ ($j = 0$, such as $C_D$). Then $M = E(K)/E(K)_{\rm tors}$ is a free
$\mathcal O_K$-module of rank $r = \mathrm{rank}\,E(\mathbb Q)$, the height pairing satisfies
$\langle[\alpha]P, [\alpha]Q\rangle = N(\alpha)\langle P,Q\rangle$ and $\langle[\alpha]P, Q\rangle = \langle P, [\bar\alpha]Q\rangle$, and
for $r = 1$, with $M = \mathcal O_K R$, the lattice $M$ is $\hat h(R)$ times the norm form of $\mathcal O_K$: a square lattice
for $\mathbb Q(i)$ and the hexagonal lattice $A_2$, up to scale, for $\mathbb Q(\omega)$.

*Proof.* All endomorphisms are defined over $K$, so $E(K)$ is an $\mathcal O_K$-module, and $M$ is finitely generated and
torsion-free, hence free, as $\mathcal O_K$ is a principal ideal domain. $\mathrm{rank}_{\mathbb Z}E(K) = \mathrm{rank}\,E(\mathbb Q) +
\mathrm{rank}\,E^{(d_K)}(\mathbb Q)$ for the quadratic twist by $K$, and $E^{(d_K)}$ is isogenous to $E$ (the twist of $E_D$ by
$-1$ is $E_D$ itself, via $x \mapsto -x$; for $j = 0$ the twist by $-3$ is 3-isogenous), so $\mathrm{rank}_{\mathbb Z}E(K) = 2r$ and
$M \cong \mathcal O_K^{\,r}$. For $\alpha \in \mathcal O_K$, $\hat h \circ [\alpha]$ is a quadratic form, and with $f = x$,
$x \circ [\alpha]$ is an even function of degree $2\deg[\alpha]$, so $\hat h\circ[\alpha] = \deg[\alpha]\,\hat h + O(1)$ [Si, VIII.9.3(e),
p. 249]; two quadratic forms at bounded distance are equal, and $\deg[\alpha] = N(\alpha)$. Polarizing gives the first
identity; the second follows by applying it to $\alpha + 1$, as the dual isogeny of $[\alpha]$ is $[\bar\alpha]$. For $r = 1$,
$\hat h([\alpha]R) = N(\alpha)\hat h(R)$, and the norm forms are $a^2 + b^2$ and $a^2 - ab + b^2$. $\square$

The unit groups $\mu_4$ and $\mu_6$ act on these lattices as rotations. For $r \ge 2$, $M \cong \mathcal O_K^r$ carries a
positive definite Hermitian form whose trace is the height pairing.

## 4. Rank exactly two, with a basis, for 132 curves $y^2 = x^3 - Dx$

Let $\mathcal D$ be the set of the 132 squarefree $D$ with $700 \le |D| \le 1400$ listed in
`checks/o55_rank2_lattices.json`: those for which $E_D$ has root number $+1$ and $L(E_D, 1)$ vanishes to the precision of
`checks/lvalues_700_1400.tsv`. Heights are in the normalization of the Birch–Swinnerton-Dyer formula (that of PARI,
twice Silverman's).

**Theorem 4.1** (WB-0018.004). For every $D \in \mathcal D$, $\mathrm{rank}\,E_D(\mathbb Q) = 2$, and the two points listed for $D$
generate $E_D(\mathbb Q)$ modulo torsion. In particular $L(E_D, 1) = 0$ exactly, by Coates and Wiles [CW].

*Proof.* (i) *Rank at most 2.* Let $E = E_D$ and $E': y^2 = x^3 + 4Dx$, with the 2-isogeny $E \to E'$ and its dual. Then
$2^{\rm rank} = |\alpha(E(\mathbb Q))|\,|\alpha'(E'(\mathbb Q))|/4$ [Si, X.6; from memory, not opened], and the images lie in the
Selmer groups, computed here by exact local solubility of the quartics $N^2 = dM^4 + (b/d)e^4$: at $\infty$; at odd $p \mid D$
(a Legendre symbol of the other coefficient); at $p \nmid 2D$ (a smooth curve of genus one, the Hasse bound and Hensel's
lemma); and at 2 (all residues modulo $2^K$, with the square classes fixed modulo $2^{K+2}$). The bound
$\dim\mathrm{Sel}(\phi) + \dim\mathrm{Sel}(\phi') - 2$ is 2 for all 132 curves (`checks/o55_b12_selmer.py`, with the self-tests
$D = \pm1$: bound 0; $D = 2, 6, 12$: bound 1; $D = 17$: bound 2; $D = 870, 1122$: bound 3, the ranks of Appendix A).
(ii) *Rank at least 2*: the two points are on the curve and their height matrix has positive determinant.
(iii) *Index.* By [VY, Theorem 1.2], for fourth-power-free $a$ and non-torsion $P$ on $y^2 = x^3 + ax$,
$\hat h_{\rm VY}(P) > \frac1{16}\log|a| + c(a)$, with $c(a) \in \{\frac12, \frac14, -\frac18\}\log 2$ for $a > 0$ and
$\{\frac9{16}, \frac5{16}, -\frac1{16}\}\log 2$ for $a < 0$ according to $a \bmod 16$ and $\bmod 64$, where
$\hat h_{\rm VY} = \frac12\lim 4^{-n}h(2^nP)$ is half of the height used here. So the minimum of $\hat h$ on
$E_D(\mathbb Q) \setminus E_D(\mathbb Q)_{\rm tors}$ is at least $m_0 = 2(\frac1{16}\log|D| + c(-D))$, which lies in $[1.1665, 1.6834]$
on $\mathcal D$. By Hermite's bound in dimension two, $\mathrm{Reg}(E) \ge \frac34 m_0^2$, so the index $k$ of the pair in
$E(\mathbb Q)/{\rm tors}$ satisfies $k^2 = \mathrm{Reg}(P,Q)/\mathrm{Reg}(E) \le 4\mathrm{Reg}(P,Q)/(3m_0^2) \le 79.6$ (the worst case is $D = -862$),
and $k \le 8$ for all 132 curves (the largest possible $k$ is 1 for 2 curves, 2 for 24, 3 for 38, 4 for 33, 5 for 14, 6 for
13, 7 for 4 and 8 for 4). The pair is saturated at 2 (the halving quartic, with the torsion point) and at 3, 5 and 7
(reduction modulo primes $\ell$: the map $R \mapsto (\#E(\mathbb F_\ell)/p)R$ kills $pE(\mathbb Q)$; `checks/o55_b12_index_bound.py`).
So $k = 1$. $\square$

**Remark 4.2** (WB-0018.005, computed). With this basis, the Birch–Swinnerton-Dyer quotient
$$|Ш|_{\rm an} = \frac{L''(E,1)/2 \cdot |E(\mathbb Q)_{\rm tors}|^2}{\Omega\,\prod_p c_p\,\mathrm{Reg}(E)}$$
is $1.000$ for all 132 curves (`checks/o55_rank2_lattices.py`: points by 2-isogeny descent and a search of the quartics
with $M, e \le 1200$; canonical heights from local heights on $2P$; $L''(E,1)/2$ from the series with the function $G_2$
of `checks/o55_second_derivative.py`; $\Omega$ by the arithmetic-geometric mean; $c_p$ by Tate's algorithm). Every term but
$L''(E,1)$ and $|Ш|$ is now proved; $L''(E,1)/2$ ranges from 11.1382 (minimum) over 26.8912 (median) to 66.9720 (maximum),
so the analytic rank is 2 to the precision of the computation. A second computation by other methods
(`checks/rank2_check_mine.py`: heights by exact duplication, $L''(E,1)/2$ from the values on the critical line, the
period in closed form) gives quotients between 0.99997 and 1.00043 on all 132 curves. The regulators range from 5.583
over 23.19 (median) to 123.49.

**Remark 4.3** (computed: the shapes). Write each lattice as $\mathbb Z + \mathbb Z\tau$ up to similarity, with $\tau$ in the
fundamental domain and $0 \le \mathrm{Re}\,\tau \le \frac12$. The quartiles of $\mathrm{Im}\,\tau$ are 0.918 (minimum), 1.115, 1.285,
1.522 and 2.379 (maximum), and those of $\mathrm{Re}\,\tau$ are 0.18, 0.30 and 0.40. Against the invariant measure
$dx\,dy/y^2$ on the whole fundamental domain, 13 lattices lie within 0.2 of $\rho = e^{\pi i/3}$ (6.0 expected), 4 within 0.1
(1.6 expected), 10 within 0.2 of $i$ (7.1 expected), 6 have $\mathrm{Im}\,\tau > 2$ (63 expected) and none has
$\mathrm{Im}\,\tau > 3$ (42 expected). Given the observed $\mathrm{Im}\,\tau$ and $\mathrm{Re}\,\tau$ uniform, 10.2 would be expected near
$\rho$ and 13.4 near $i$, and $\mathrm{Re}\,\tau$ is consistent with the uniform distribution (`checks/rank2_check_mine_out.txt`).
So the lattices are round, as they must be (an elongated lattice of a given regulator needs a point of small height),
and otherwise show no preference for the hexagonal or the square shape.

## 5. The Heisenberg cover of the thrice-punctured line at a base point $\lambda$, and Ш along $D = \lambda(\lambda-1)$

Let $U = \mathbb P^1 \setminus \{0, 1, \infty\}$ over $\mathbb Q$. Its geometric fundamental group is free profinite on two
generators, the loops around 0 and 1; its exponent-three Heisenberg quotient $H$ has order 27, with centre
$Z(H) = [H, H] \cong \mathbb Z/3$ and $H/Z(H) \cong (\mathbb Z/3)^2$. A rational point $\lambda \in U(\mathbb Q)$ is a section of
$\pi_1(U) \to G_{\mathbb Q}$ and gives the corresponding cover $Y \to U$ of degree 27 a model over $\mathbb Q$ with a rational point
above $\lambda$. Write $\overline Y$ for its smooth compactification, $D = \lambda(\lambda - 1)$, $C_D: x^3 + y^3 = D$ with the
model $W_D: Y^2 = X^3 - 432D^2$, and $j(\lambda) = 256(\lambda^2-\lambda+1)^3/(\lambda^2(\lambda-1)^2)$ (Legendre's).

**Theorem 5.1** (WB-0018.010). For every $\lambda \in \mathbb Q \setminus \{0, 1\}$, the subcover of degree 9 is
$C_\lambda: \lambda u^3 - (\lambda - 1)v^3 = 1$ with the point $(1, 1)$, isomorphic to $C_D$; $\overline Y \to C_\lambda$ is a
3-isogeny; and $\overline Y \cong Y^2 = X^3 + 16D^2 \cong Y^2 = X^3 + j(\lambda)^2$.

*Proof.* (i) The quotient by $Z(H)$ is the Kummer cover $t = u^3$, $1 - t = v^3$; pointed at $\lambda$ over $\mathbb Q$ it is
$t = \lambda u^3$, $1 - t = (1 - \lambda)v^3$ with $u = v = 1$ above $t = \lambda$. Its compactification is the plane cubic
$\lambda U^3 - (\lambda-1)V^3 - W^3 = 0$, of genus one ($2g - 2 = 9\cdot(-2) + 3\cdot 6 = 0$). The Jacobian of
$aU^3 + bV^3 + cW^3 = 0$ is $X^3 + Y^3 + abcZ^3 = 0$ [Se; standard, from memory, not opened]; here $abc = \lambda(\lambda-1)$, and
$x^3 + y^3 = -D$ is isomorphic to $C_D$. As $C_\lambda$ has the rational point $(1,1)$, $C_\lambda \cong C_D$.
(ii) Inertia at the three punctures is generated by elements of order 3 outside $Z(H)$, so $Z(H)$ meets every inertia group
trivially and $\overline Y \to C_\lambda$ is unramified, with $2g - 2 = 27\cdot(-2) + 3\cdot 18 = 0$. With the rational point above
$\lambda$, $\overline Y$ is an elliptic curve and $\overline Y \to C_\lambda$ an isogeny of degree 3 over $\mathbb Q$.
(iii) The dual isogeny $C_\lambda \to \overline Y$ has a rational kernel $K$ of order 3. On $W_D$ the 3-division polynomial is
$3X(X^3 - 1728D^2)$, and a rational subgroup of order 3 is $\{O, \pm P\}$ with $X(P)$ rational: $X = 0$, or $X^3 = 1728D^2$,
which needs $D$ to be a rational cube. But $\lambda(\lambda - 1) = c^3$ with $\lambda \in \mathbb Q \setminus \{0,1\}$ is impossible: it
gives $(8\lambda - 4)^2 = (4c)^3 + 16$, and $y^2 = x^3 + 16$ has only the rational points $O$, $(0, \pm4)$ [standard: it is
3-isogenous to the Fermat cubic $x^3 + y^3 = 1$, whose rational points Euler determined], so $c = 0$. Hence
$K = \{O, (0, \pm 12D\sqrt{-3})\}$ and $\overline Y \cong W_D/K$. The quotient of $Y^2 = X^3 + k$ by $\langle(0, \sqrt k)\rangle$ is
$Y^2 = X^3 - 27k$, here $Y^2 = X^3 + 3^6\cdot16D^2 \cong Y^2 = X^3 + 16D^2$.
(iv) $2j(\lambda)/(\lambda(1-\lambda)) = \big(-8(\lambda^2-\lambda+1)/(\lambda(\lambda-1))\big)^3$, so $D = 2j(\lambda)c^3$ for a rational $c$,
and $16D^2 = j(\lambda)^2(2c)^6$. $\square$

At $\lambda = 3$, $D = 6$ and $j(3) = 28^3/9$: $\overline Y$ is $y^2 = x^3 + 9$ and $C_6 \cong y^2 = x^3 - 243$, the curves of
[SG, Theorem E.110]. At $\lambda \in \{2, -1, \frac12\}$, $j = 1728$ and $\overline Y \cong y^2 = x^3 + 1$, the CM curve of [GH],
3-isogenous to $x^3 + y^3 = 2$. Since $\overline Y$ depends on $\lambda$ only through $j(\lambda)$, it depends only on the orbit
of $\lambda$ under $S_3$. The identities are checked exactly in `checks/o55_lambda_rule.py` (part 1, sympy), with
$\#C_\lambda(\mathbb F_p) = \#C_D(\mathbb F_p)$ for 12 values of $\lambda$ and $5 \le p \le 41$ (121 of 121) and equal traces of
$Y^2 = X^3 + j^2$ and $W_D$ at 522 of 522 good primes.

**Proposition 5.2** (WB-0018.011). For every integer $\lambda \ge 2$ the point $(\lambda, \lambda)$ of $E_D: y^2 = x^3 - Dx$ has
infinite order. For every integer $\lambda \ge 3$ Sylvester's point
$$P = \Big(\frac{\lambda^3+3\lambda^2-6\lambda+1}{3(\lambda^2-\lambda+1)},\ \frac{-\lambda^3+6\lambda^2-3\lambda-1}{3(\lambda^2-\lambda+1)}\Big)$$
of $C_D$ has infinite order. On $W_D$ it is $(4(\lambda^2-\lambda+1),\ 4(\lambda-2)(\lambda+1)(2\lambda-1))$, the image under the
3-isogeny $\overline Y \to W_D$ of $P_\lambda = (4D, 4D(2\lambda-1))$ on $Y^2 = X^3 + 16D^2$.

*Proof.* $\lambda^3 - \lambda^2(\lambda - 1) = \lambda^2$, so $(\lambda, \lambda) \in E_D$. Sylvester's identity
$(\lambda^3+3\lambda^2-6\lambda+1)^3 + (-\lambda^3+6\lambda^2-3\lambda-1)^3 = 27\lambda(\lambda-1)(\lambda^2-\lambda+1)^3$ gives $P \in C_D$, and
$x + y = 3\lambda(\lambda-1)/(\lambda^2-\lambda+1) \ne 0$ gives its image $(12D/(x+y), 36D(x-y)/(x+y))$ on $W_D$ (sympy,
`checks/o55_lambda_rule.py`). The torsion of $y^2 = x^3 - Dx$ is $\mathbb Z/2$ unless $D$ is a square or $-4$ times a fourth
power [Si, Proposition X.6.1; from memory, not opened], and $\lambda(\lambda-1)$ lies strictly between $(\lambda-1)^2$ and $\lambda^2$; so
$E_D(\mathbb Q)_{\rm tors} = \{O, (0,0)\}$. The torsion of $Y^2 = X^3 + k$ is trivial unless $k$ is a cube, a square, or
$-432$ times a sixth power [standard; from memory]. For $k = -432D^2$ this means $D \equiv 1$ or $2$ modulo cubes:
$\lambda(\lambda - 1) = c^3$ is excluded above, and $\lambda(\lambda - 1) = 2c^3$ gives $(2\lambda - 1)^2 = (2c)^3 + 1$, whose rational
solutions ($y^2 = x^3 + 1$ has the six points $O$, $(-1, 0)$, $(0, \pm1)$, $(2, \pm3)$) give $\lambda \in \{0, 1, 2, -1, \frac12\}$. So
$C_D(\mathbb Q)_{\rm tors} = 0$ for integers $\lambda \ge 3$, and $P \ne O$. $\square$

So both families have rank at least one along $D = \lambda(\lambda-1)$, with explicit points, and wherever the root number
is $+1$ the analytic rank is even and at least 2, as $L(E,1) = 0$ by Coates–Wiles.

**Proposition 5.3** (WB-0018.012). Let $O = (1,1)$ on $C_\lambda$ and $H$ the class of a line. (a) The point $[3O - H]$ of the
elliptic curve $(C_\lambda, O)$ lies in $3C_\lambda(\mathbb Q)$ if and only if $C_\lambda$ has a rational flex, if and only if
$\lambda$, $\lambda - 1$ or $\lambda/(\lambda-1)$ is a rational cube. (b) At $\lambda = 3$, Sylvester's point is $[3O - H]$ under the
isomorphism $C_\lambda \cong C_6$ of [SG, Theorem E.110]. (c) For $2 \le \lambda \le 150$, Sylvester's point lies in $3C_D(\mathbb Q)$
exactly at $\lambda = 8, 9, 27, 28, 64, 65, 125, 126$, where $\lambda$ or $\lambda - 1$ is a cube; so if Sylvester's point is
$[3O - H]$ for every $\lambda$, (a) explains all of them.

*Proof.* (a) Write points as classes $[R - O]$. If $[3O - H] = 3[Q - O]$ with $Q$ rational, let $F$ be the rational point with
$[F - O] = [O - Q]$; then $3F \sim 6O - 3Q \sim H$, so $F$ is a flex, and conversely. The flexes of a diagonal cubic are its
nine points with $UVW = 0$ (the Hessian of $aU^3 + bV^3 + cW^3$ is a multiple of $UVW$); on
$\lambda U^3 - (\lambda-1)V^3 = W^3$ they are rational exactly when $\lambda$ ($V = 0$), $\lambda - 1$ ($U = 0$) or $\lambda/(\lambda - 1)$
($W = 0$) is a cube. (b) The tangent to $3u^3 - 2v^3 = 1$ at $(1,1)$ meets the curve again at $R = (-\frac15, -\frac45)$, so
$[3O - H] = -[R - O]$; the isomorphism of E.110 sends $R$ to $(7, -10)$, and Sylvester's point is $(7, 10)$. (c) is the
3-division test of `checks/o55_lambda_rule.py` and `checks/o55_lambda_big.py`. $\square$

For an integer $\lambda \ge 2$, $\lambda/(\lambda-1)$ is never a cube, so (a) reduces to $\lambda$ or $\lambda - 1$ being one.

**The 3-isogeny descent.** Let $E = C_D$ on $W_D$, $E' = \overline Y: Y^2 = X^3 + m^2$ with $m = 4D$, $T' = (0, m)$, and
$\psi: E \to E'$ the 3-isogeny with $\ker\hat\psi = \langle T'\rangle$. The map $\kappa: E'(\mathbb Q) \to \mathbb Q^\times/\mathbb Q^{\times3}$,
$(X,Y) \mapsto Y - m$, has kernel $\psi(E(\mathbb Q))$, and $0 \to E'(\mathbb Q)/\psi E(\mathbb Q) \to \mathrm{Sel}^\psi(E) \to Ш(E)[\psi] \to 0$.
The fibre of $\kappa$ over $t$ is the plane cubic
$$C_t:\ tU^3 - t^2V^3 + 8DW^3 = 0$$
(from $Y - m = tu^3$, $Y + m = t^2v^3$, $X = tuv$), a torsor under $E$; $\mathrm{Sel}^\psi(E)$ is the set of $t$ for which $C_t$
has points everywhere locally. Write $D_0$ for the cube-free part of $D$.

**Proposition 5.4** (WB-0018.013). (a) $C_t$ has no points over $\mathbb Q_p$ for $p \nmid 3D$ with $3 \nmid v_p(t)$, so
$\mathrm{Sel}^\psi(E)$ lies in the classes supported on the primes of $3D_0$. (b) At a prime $p \equiv 2 \bmod 3$ dividing $D_0$, the
local condition is void. (c) At 3 the soluble classes form a subgroup $A_3$ of $\mathbb Q_3^\times/\mathbb Q_3^{\times3} \cong (\mathbb Z/3)^2$
of order 9 if $v_3(D_0) = 1$; 3 if $D_0 \equiv \pm2, \pm4 \bmod 9$ or $v_3(D_0) = 2$; and 1 if $D_0 \equiv \pm1 \bmod 9$. (d) Hence,
if every prime $p \ne 3$ of $D_0$ is $\equiv 2 \bmod 3$, and $v_3(D_0) = 1$ or $D_0 \equiv \pm2, \pm4 \bmod 9$, then
$|\mathrm{Sel}^\psi(C_D)| = 3^{\omega(D_0)}$; if moreover $\kappa(E'(\mathbb Q))$ has order 9 (as for a member of rank one), then
$|Ш(C_D)[\psi]| = 3^{\omega(D_0)-2}$.

*Proof.* (a) and (b) by the valuations of the coefficients: for $p \ne 3$, $C_t$ is soluble over $\mathbb Q_p$ when the three
valuations agree modulo 3 (a smooth cubic over $\mathbb F_p$ has a smooth point), is insoluble when they are $0, 1, 2$ modulo
3, and when two agree it is soluble exactly when minus the ratio of the two unit coefficients is a cube modulo $p$;
for $p \equiv 2 \bmod 3$ every unit is a cube and the pattern $0, 1, 2$ cannot occur. (c) is an exact computation on the nine
classes of $\mathbb Q_3^\times/\mathbb Q_3^{\times3}$ for each class of $D_0$, by points modulo $3^K$ in affine charts with a Hensel
certificate (`checks/o55_lambda30_selmer.py`, `checks/o55_twins.py`). (d) The classes supported on the primes of $3D_0$
form a group of order $3^{\omega(3D_0)}$, and only the condition at 3 remains. If $v_3(D_0) = 1$, $A_3$ is everything and
$|\mathrm{Sel}| = 3^{\omega(D_0)}$. If $3 \nmid D_0$ and $D_0 \equiv \pm2, \pm4 \bmod 9$, some prime of $D_0$ is $\not\equiv \pm1 \bmod 9$, so with
the class of 3 the restriction to $\mathbb Q_3^\times/\mathbb Q_3^{\times3}$ is onto, and the condition $\in A_3$ (order 3) cuts the
$3^{\omega(D_0)+1}$ classes by 3. The last statement is the exact sequence above. $\square$

**Theorem 5.5** (WB-0018.014). For $\lambda = 30, 51, 60, 69, 85, 102, 106, 116, 132, 142, 150$,
$|\mathrm{Sel}^\psi(C_D)| = 81$, $\kappa(E'(\mathbb Q))$ has order 9, and so $Ш(C_D)[\psi] \cong (\mathbb Z/3)^2$. Each of these curves has
the twin listed below, a torsor under $C_D$ with points over $\mathbb R$ and every $\mathbb Q_p$ and none over $\mathbb Q$.

| $\lambda$ | $D$ | primes of $3D$ | twin |
|---|---|---|---|
| 30 | 870 | 2, 3, 5, 29 | $U^3 - 5V^3 + 174W^3 = 0$ |
| 51 | 2550 | 2, 3, 5, 17 | $U^3 - 17V^3 + 150W^3 = 0$ |
| 60 | 3540 | 2, 3, 5, 59 | $U^3 - 5V^3 + 708W^3 = 0$ |
| 69 | 4692 | 2, 3, 17, 23 | $U^3 - 23V^3 + 204W^3 = 0$ |
| 85 | 7140 | 2, 3, 5, 7, 17 | $17U^3 - 7V^3 + 60W^3 = 0$ |
| 102 | 10302 | 2, 3, 17, 101 | $U^3 - 17V^3 + 606W^3 = 0$ |
| 106 | 11130 | 2, 3, 5, 7, 53 | $U^3 - 7V^3 + 1590W^3 = 0$ |
| 116 | 13340 | 2, 3, 5, 23, 29 | $U^3 - 29V^3 + 460W^3 = 0$ |
| 132 | 17292 | 2, 3, 11, 131 | $U^3 - 11V^3 + 1572W^3 = 0$ |
| 142 | 20022 | 2, 3, 47, 71 | $U^3 - 71V^3 + 282W^3 = 0$ |
| 150 | 22350 | 2, 3, 5, 149 | $U^3 - 5V^3 + 4470W^3 = 0$ |

At $\lambda = 30$ the class $t = 3$ gives a second twin, $U^3 - 3V^3 + 290W^3 = 0$.

*Proof.* The Selmer group by Proposition 5.4 and exact local solubility at every prime of $3D$ (`checks/o55_twins.py`;
at $\lambda = 30$ also `checks/o55_lambda30_selmer.py`). $E'(\mathbb Q) = \langle T'\rangle \oplus \mathbb ZQ'$: the rank is 1 by
Gross–Zagier and Kolyvagin [GZK], as the root number is $-1$ and $L'(E', 1) \ne 0$ (11.476 at $\lambda = 30$), and the point $Q'$
found is not in $3E'(\mathbb Q) + \langle T' \rangle$ (exact division test). As $3E'(\mathbb Q) \subset \psi E(\mathbb Q)$, the image of $\kappa$ is
spanned by $\kappa(-T') = -2m \equiv D$ and $\kappa(Q')$, and these are independent modulo cubes (at $\lambda = 30$: 870 and 29).
A twin: its coefficients are those of $C_t$ for a class $t$ of the Selmer group outside the image, after scaling. It has
real points (odd degree), points over $\mathbb Q_p$ for $p \nmid 3D$ (a smooth curve of genus one over $\mathbb F_p$, the Hasse bound,
Hensel's lemma), and passes the local tests at the primes of $3D$. A rational point on it would be a point of $E'(\mathbb Q)$ with
$\kappa$-value $t$, which is not in the image. $\square$

No point with $|V|, |W| \le 1200$ was found on any twin (`checks/o55_twins_extra.py`), nor with $|V|, |W| \le 3000$ on
$U^3 - 3V^3 + 290W^3 = 0$ (`checks/o55_lambda30_nopoint.py`). In all eleven cases $|Ш(C_D)|_{\rm an} = 9$ and
$|Ш(\overline Y_\lambda)|_{\rm an} = 1$, as the isogeny invariance of the Birch–Swinnerton-Dyer quotient requires: at $\lambda = 30$,
$\Omega'\prod c'\,\mathrm{Reg}'\,|T|^2 / (\Omega\prod c\,\mathrm{Reg}\,|T'|^2) = 0.555174\cdot81\cdot2.296786/(0.185058\cdot1\cdot6.890357\cdot9) = 9.00$.
So [SG, Theorem E.111], that both curves have no three-primary Ш, holds at $\lambda = 3$ and fails for $C_D$ at
$\lambda = 30$. Nine of the eleven cases are exactly those with $\omega(D_0) = 4$ and every prime other than 3 congruent to
2 modulo 3 ($\lambda = 30, 51, 60, 69, 102, 116, 132, 142, 150$); in the other two ($\lambda = 85, 106$), $\omega(D_0) = 5$ and the
prime $7 \equiv 1 \bmod 3$ cuts by 3. Members with the same pattern and $\omega(D_0) = 2$ ($\lambda = 41$, where
$1640 = 2^3\cdot205$, and $\lambda = 89, 136, 137$) have $|\mathrm{Sel}^\psi| = 9$ and $Ш[\psi] = 0$. In nine of the eleven the class
$t$ of the twin is a prime $\equiv 2 \bmod 3$ dividing $\lambda$.

In words: $x^3 + y^3 = \lambda(\lambda-1)$ acquires 3-torsion in Ш when $\lambda(\lambda-1)$, with cubes removed, has four prime
factors, each congruent to 2 modulo 3 or equal to 3, or more prime factors with cubic-residue conditions at those
congruent to 1.

**Theorem 5.6** (WB-0018.015). Let $E = E_D$ and $E': y^2 = x^3 + 4Dx$, with $D$ reduced modulo fourth powers. The coverings
$N^2 = dM^4 + (4D/d)e^4$ are torsors under $E$ and $N^2 = dM^4 - (D/d)e^4$ torsors under $E'$. For the $\lambda$ below,
$Ш(E_D) \ne 0$, and the curves listed have points over $\mathbb R$ and every $\mathbb Q_p$ and none over $\mathbb Q$:

| $\lambda$ | $D$ | Selmer orders ($E$-side, $E'$-side) | $Ш(E)[\phi]$ | twin of $E$ | twin of $E'$ |
|---|---|---|---|---|---|
| 74 | $5402 = 2\cdot37\cdot73$ | 8, 4 | $\mathbb Z/2$ | $N^2 = 74M^4 + 292e^4$ | $N^2 = -74M^4 + 73e^4$ |
| 83 | $6806 = 2\cdot41\cdot83$ | 8, 4 | $\mathbb Z/2$ | $N^2 = 166M^4 + 164e^4$ | $N^2 = -166M^4 + 41e^4$ |
| 113 | $791 = 7\cdot113$ (from $12656 = 2^4\cdot791$) | 4, 8 | $(\mathbb Z/2)^2$ | $N^2 = 113M^4 + 28e^4$ | none |
| 139 | $19182 = 2\cdot3\cdot23\cdot139$ | 8, 4 | $\mathbb Z/2$ | $N^2 = 417M^4 + 184e^4$ | $N^2 = -23M^4 + 834e^4$ |
| 137 (rank 2) | $18632 = 2^3\cdot17\cdot137$ | 8, 8 | $(\mathbb Z/2)^2$ | $N^2 = 137M^4 + 544e^4$ | none |

*Proof.* With rank one, $\alpha(E(\mathbb Q)) = \langle -D, \alpha(G)\rangle$ has order 4, and $2^{r} = |\alpha|\,|\alpha'|/4$ gives
$\alpha'(E'(\mathbb Q)) = \{1, 4D\}$; at $\lambda = 137$ (rank 2) $|\alpha| = 8$ and again $|\alpha'| = 2$. The Selmer orders are
computed by the exact local tests of `checks/o55_b12_selmer.py` at $\infty$, 2 and the odd primes of $D$ (elsewhere the
coverings are smooth of genus one). A rational point $(M:e:N)$ on a listed covering would give the point
$(dM^2/e^2, dMN/e^3)$ of $E'$ (resp. $E$) with image $d$, outside the image of the Mordell–Weil group. If Ш is finite its
order is a square (Cassels), so here at least 4; the analytic order is 4 in each case. $\square$

No point with $M, e \le 1500$ was found on these coverings (`checks/o55_twins_extra.py`). In three of the five cases the
twin of $E$ is the covering of the class $\lambda$ itself, $N^2 = \lambda M^4 + 4(\lambda-1)e^4$ (at 113 after $2^4$ is removed from
$\lambda - 1$); at 83 and 139 it is that of the class $2\lambda$, resp. $3\lambda$. No rule for the 2-part was found: in every other
member of rank one the two Selmer groups have orders $(4, 2)$ or $(2, 4)$, equal to the images.

**Remark 5.7** (WB-0018.016, computed). Appendices A and B give, for $\lambda = 2, \dots, 150$, the root number, the rank and
the analytic order of Ш of both curves, and for the cubic curves of rank at most one that of $\overline Y_\lambda$. The
analytic order of Ш is 1 except at the members of Theorems 5.5 and 5.6 and at $\lambda = 108$, where
$D = 11556 = 2^2\cdot3^3\cdot107$, the curve is $x^3 + y^3 = 428$ of rank one, and $|Ш|_{\rm an} = 4$ for it and for $\overline Y_{108}$: a
2-part, as the descent of Proposition 5.4 gives $Ш[\psi] = 0$ there (a 2-descent wasn't made). For the cubic curve at
$\lambda = 124$ (rank 2) no second independent point was found, and Ш was not computed. In every rank-one case the marked
point generates, except for the quartic curve at $\lambda = 4, 81$ ($P = 2G$) and the cubic curve at $\lambda = 8, 9, 27, 28, 64$
($P = 3G$, Proposition 5.3); in rank 2 and 3 the marked point is primitive. For the four cubic and quartic curves of rank
3 with $\lambda \le 40$ ($\lambda = 30, 34$ quartic; $34, 39$ cubic), $L'(E, 1)$ is $10^{-15}$ numerically and three independent points
were found, so $L'(E,1) = 0$ by Gross–Zagier and Kolyvagin; $L'''(E,1)/6$ is $67.542$, $53.632$, $49.197$, $66.773$.

*Methods* (`checks/o55_lambda_rule.py`, `checks/o55_lambda_rule_extra.py`, `checks/o55_lambda_rule_extra2.py`,
`checks/o55_lambda_big.py`, `checks/o55_lambda_companion.py`; data in the JSON files beside them). Global minimal models by
Tate's algorithm, with the point carried along; $a_p$ from the quartic and cubic residue symbols (signs fixed by 557 of
557 and 497 of 497 point counts, and spot-checked against point counts on each minimal model); root numbers by the
functional-equation test; $L^{(r)}(E,1)/r! = 2\sum_n (a_n/n)\,G_r(2\pi n/\sqrt N)$ with $G_1 = E_1$, $G_2$, $G_3$, each checked
against direct integration; $\Omega$ by the arithmetic-geometric mean; heights from local heights; saturation of the marked
point by exact division at 2 (the halving quartic) and 3 (the degree-9 equation $x(3S) = x(P)$) and by reduction for
$5 \le \ell \le 23$; for rank 2 and 3 a basis among the points found (for $E_D$ by a 2-isogeny descent search, for $C_D$ on
$x^3 + y^3 = Dc^3$ and through the companion), saturated at 3 where needed. "$P$ generates" means $P \notin \ell E(\mathbb Q) + T$ for
every $\ell \le 23$; the analytic order of Ш is given for the generator.

## 6. At Ogg's fifteen primes every weight-two newform has $L(f,1) \ne 0$

**Theorem 6.1** (WB-0018.020). For each of the fifteen primes $p \in \{2,3,5,7,11,13,17,19,23,29,31,41,47,59,71\}$, every
weight-two newform $f$ of level $\Gamma_0(p)$ has $L(f,1) \ne 0$ (for $p = 2, 3, 5, 7, 13$ there is none, as $g = 0$). For the
ten primes $37, 43, 53, 61, 67, 73, 79, 83, 89, 97$, the newforms with $L(f,1) = 0$ span exactly $g(X_0(p)^+) \ge 1$ dimensions:
they are exactly the forms of root number $-1$, and no form of root number $+1$ vanishes at $s = 1$ at any $p \le 97$.

*Proof* (an exact computation, `checks/o55_ogg_winding.py`, `checks/o55_ogg_genus_plus.py`). Weight-two modular symbols for
$\Gamma_0(p)$ by Manin symbols $(c:d) \in \mathbb P^1(\mathbb Z/p)$ with the two- and three-term relations and the plus quotient, and
the Hecke operators $T_2, T_3, T_5, T_7$ by Merel's Heilbronn matrices [Ma, Me, St; from memory, not opened]. The winding
element is $e = \{0, \infty\} = (0:1)$; $(T_2 - 3)e$ is cuspidal, its $f$-component is $(a_2(f) - 3)$ times that of $e$, and
$a_2(f) \ne 3$; the $f$-component of $e$ is a non-zero multiple of $L(f,1)$. So all $L(f,1)$ are non-zero exactly when the Hecke
module generated by $(T_2 - 3)e$ has dimension $g$. The plus space has dimension $g + 1$ at every $p$, and the
characteristic polynomials of $T_2$ give $a_2 = -2, -1, 0$ at 11, 17, 19 (the curves 11a, 17a, 19a), $x^2 + x - 1$ at 23 and
$x(x+2)$ at 37 (37b, 37a). $g(X_0(p)^+)$ is computed by Riemann–Hurwitz, $2g - 2 = 2(2g^+ - 2) + \nu$ with
$\nu = h(-4p) + h(-p)\,[p \equiv 3 \bmod 4]$ and class numbers by reduced forms: $g^+ = 0$ at all fifteen primes (Ogg's
characterization [Og], reproduced at 11–71), and $g^+ = g - \dim(\text{span})$ at all 20 primes. $\square$

| $p$ | 11 | 17 | 19 | 23 | 29 | 31 | 41 | 47 | 59 | 71 | 37 | 43 | 53 | 61 | 67 | 73 | 79 | 83 | 89 | 97 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $g$ | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 4 | 5 | 6 | 2 | 3 | 4 | 4 | 5 | 5 | 6 | 7 | 7 | 7 |
| span of $(T_2-3)e$ | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 4 | 5 | 6 | 1 | 2 | 3 | 3 | 3 | 3 | 5 | 6 | 6 | 4 |
| $g^+$ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 3 |

By Kolyvagin–Logachev, or Kato [KL], $L(f,1) \ne 0$ gives that $A_f(\mathbb Q)$ and $Ш(A_f)$ are finite. So
$J_0(p)(\mathbb Q)$ is finite at each of Ogg's primes: there the genus of $X_0(p)$ equals the number of non-vanishing central
values, and at the other primes up to 97 the forced zeros are all the zeros.

## 7. The S6 family as a quadratic twist of the universal curve, and the local height at an $I_n$ fibre

The S6 family [S6] is
$$E_t:\ Y^2 = X^3 - \tfrac34t^3(t-1)X + \tfrac14t^4(t-1)^2,\qquad P_t = \big(0,\ \tfrac12t^2(t-1)\big),\qquad t = j/1728,$$
with $c_4 = 36t^3(t-1)$, $c_6 = -216t^4(t-1)^2$ and $\Delta = 27t^8(t-1)^3$, so $j(E_t) = 1728t$.

**Proposition 7.1** (WB-0018.021). Put $\kappa = 27j/(4(1728-j)) = -27t/(4(t-1))$ and $u = 9/(2(t-1))$. Then
$(X,Y) \mapsto (u^2X, u^3Y)$ maps $E_t$ to $y^2 = x^3 + \kappa^3x + \kappa^4$ and $P_t$ to $(0, \kappa^2)$, and
$y^2 = x^3 + \kappa^3x + \kappa^4$ is the quadratic twist by $f(0) = \kappa$ of the universal curve $y^2 = f(x) = x^3 + \kappa x + \kappa$
(via $X = \kappa x$, $Y = \kappa^2 y$), the section lying over $x_0 = 0$.

*Proof.* $u^4\cdot(-\frac34t^3(t-1)) = \kappa^3$, $u^6\cdot\frac14t^4(t-1)^2 = \kappa^4$ and $u^3\cdot\frac12t^2(t-1) = \kappa^2$; and
$\kappa y^2 = x^3 + \kappa x + \kappa$ becomes $Y^2 = X^3 + \kappa^3X + \kappa^4$ after multiplication by $\kappa^3$. Exact in
`checks/o55_s6_family_check.py`. $\square$

**Remark 7.2.** Over $\mathbb Q(j)$ the model $y^2 = x^3 + 27^3j^3u\,x + 27^4j^4u^2$, $u = 4(1728 - j)$, has fibres IV* at $j = 0$,
III at $j = 1728$ and I$_1$ at $\infty$ (the valuations of $A$, $B$, $\Delta$ are $(3,4,8)$, $(1,2,3)$, $(0,0,1)$), with Euler
numbers $8 + 3 + 1 = 12$: a rational elliptic surface, of rank $10 - 2 - 6 - 1 = 1$ by Shioda–Tate. The section passes
through the singular point $x = 0$ of the fibres at $j = 0$ and $j = 1728$, so it meets their non-identity components, and its
height is $2 - \frac43 - \frac12 = \frac16$. By Section 11 the Mordell–Weil lattice is $\langle\frac16\rangle$, so the section
generates. In a model $Y^2 = X^3 + AX + B$, $X = \wp(z)$ and $Y = \wp'(z)/2$ for the lattice of $dX/2Y$ ($g_2 = -4A$,
$g_3 = -4B$), so $x(P_t) = 0$ says that the elliptic logarithm of the section is a zero of $\wp$.

**Remark 7.3** (the local height at an $I_n$ fibre). On a minimal model, a point that meets component $a$, $0 < a < n$, of an
$I_n$ fibre at $p$ has local height $-\frac{a(n-a)}{n}\log p$ in the normalization of the Birch–Swinnerton-Dyer formula
(twice Silverman's, without the $\Delta$ term), against $\max(0, -v_p(x))\log p$ on the identity component [Si88,
Theorem 5.2; from memory, not opened]; over function fields this is Shioda's correction $a(n-a)/n$. On 11a1,
$y^2 + y = x^3 - x^2 - 10x - 20$ (I$_5$ at 11, $c_{11} = 5$, torsion $\mathbb Z/5$), every torsion point has $\hat h = 0$, so its
archimedean term must be $\frac{a(5-a)}{5}\log 11$: for $P = (5,5)$ and $4P = (5,-6)$ it is $1.918316218239 = 0.8\log 11$
($a = 1, 4$), and for $2P = (16,-61)$ and $3P = (16,60)$ it is $2.877474327358 = 1.2\log 11$ ($a = 2, 3$), to all 12 digits
printed (`checks/o55_In_correction.py`).

## 8. Pairs of classes at exponent 3: a point, the punctures, or a twin

For $a \in \mathbb Q^\times$ write $[a]_n$ for its class in $\mathbb Q^\times/\mathbb Q^{\times n}$, and for $z \in U(F)$ call
$([z]_n, [1-z]_n)$ the Kummer pair of $z$. SECTION_GHOSTS [SG, Conventions] works with completed pairs: an *ordinary
completed pair* $(A, B)$ lies in $\varprojlim_n \mathbb Q^\times/(\mathbb Q^\times)^n$ in both coordinates and has local representatives
$(x_q, 1 - x_q)$ at every finite prime $q$, and a *ghost* is such a pair with infinite prime support. The definition
doesn't mention the punctures, but it excludes their classes: $\mathbb Q_q^\times$ injects into
$\varprojlim_n \mathbb Q_q^\times/(\mathbb Q_q^\times)^n$, so a local representative of $(1, 1)$ would need $x_q = 1$. So the pair
$(1, 1)$, which at every exponent $n \ge 3$ comes only from the punctures (below), is not an ordinary completed pair. Pairs of
rational points are ordinary completed pairs of finite support. At a finite exponent every pair has finite support; the
statement below is at exponent 3 and applies to the image there of every ordinary completed pair, ghosts included.

For $a, b \in \mathbb Q^\times$ let $F_{a,b}: au^3 + bv^3 = w^3$, a smooth plane cubic, and $F^\circ_{a,b} = F_{a,b} \setminus \{uvw = 0\}$.
Over any field $F \supset \mathbb Q$, $z = a(u/w)^3$, $1 - z = b(v/w)^3$ identifies the points of $U(F)$ with Kummer pair
$([a]_3, [b]_3)$ with the images of the points of $F^\circ_{a,b}(F)$. The Jacobian of $F_{a,b}$ is $C_{ab}: x^3 + y^3 = ab$, and
$F_{a,b}$ is the covering $C_t$ of Section 5 for $D = ab$ and $t = -b$, as $\{t, -t^2, 8ab\}$ and $\{a, b, -1\}$ agree up to
cubes, signs, order and a common factor.

**Proposition 8.1** (WB-0018.022). Suppose that $([a]_3, [b]_3)$ is everywhere locally the Kummer pair of a point: for every
place $v$ of $\mathbb Q$ there is $z_v \in U(\mathbb Q_v)$ with Kummer pair $([a]_3, [b]_3)$ in $\mathbb Q_v^\times/\mathbb Q_v^{\times 3}$. Then
exactly one of the following holds.
(i) $([a]_3, [b]_3)$ is the Kummer pair of a rational point $z \in U(\mathbb Q)$.
(ii) $F_{a,b}(\mathbb Q)$ is non-empty and contained in $\{uvw = 0\}$: the pair comes only from the punctures.
(iii) $F_{a,b}(\mathbb Q)$ is empty, and $F_{a,b}$ is a non-zero element of $Ш(C_{ab})[\psi]$: a twin of $C_{ab}$.
Case (ii) occurs only when $C_{ab}(\mathbb Q)$ has rank 0.

*Proof.* By the identification, the hypothesis says that $F^\circ_{a,b}(\mathbb Q_v) \ne \emptyset$ for every $v$, and (i) says that
$F^\circ_{a,b}(\mathbb Q) \ne \emptyset$. If (i) fails, either $F_{a,b}(\mathbb Q) \ne \emptyset$, which is (ii), or $F_{a,b}(\mathbb Q) = \emptyset$. In
the last case $F_{a,b}$ is a curve of genus one with points everywhere locally and none over $\mathbb Q$, a torsor under its
Jacobian $C_{ab}$, and as a covering $C_t$ its class lies in the image of $H^1(\mathbb Q, E[\psi])$, so it is a non-zero element of
$Ш(C_{ab})[\psi]$. In case (ii), $F_{a,b} \cong C_{ab}$ over $\mathbb Q$; if the rank were positive, $F_{a,b}(\mathbb Q)$ would be infinite,
while $\{uvw = 0\}$ meets $F_{a,b}$ in at most nine points. $\square$

*The pair $(1, 1)$.* Local points of $u^3 + v^3 = w^3$ near its rational points are off the finite set $uvw = 0$ (a smooth
curve has infinitely many points near any local point), so $(1, 1)$ is everywhere locally the Kummer pair of a point. The
rational points of the Fermat cubic are $(1:0:1)$, $(0:1:1)$, $(1:-1:0)$ (Euler), and $C_1: x^3 + y^3 = 1$, i.e.
$y^2 = x^3 - 432$, has rank 0, with $E(\mathbb Q) = \{O, (12, \pm36)\}$. So $(1, 1)$ is of type (ii), with trivial torsor class: it
is everywhere locally the pair of a point and not globally, and not a twin [R].

*Exponent 4.* $F_{a,b}: au^4 + bv^4 = w^4$ is a smooth plane quartic of genus 3. Its quotient $G_{a,b}: W^2 = au^4 + bv^4$
($W = w^2$) has genus one and is a torsor under $y^2 = x^3 - 4ab\,x$ (the quartic family, $D = 4ab$, with the coverings of
Theorem 5.6). A point of $F_{a,b}$ is a point of $G_{a,b}$ whose $W$ is a square; the class of $W$ modulo squares is well
defined, as $(u,v,W) \sim (\mu u, \mu v, \mu^2W)$. So at exponent 4 an everywhere locally soluble pair that is not the pair of a
point either has $G_{a,b}$ a non-trivial torsor, a twin of $y^2 = x^3 - 4abx$, or has $G_{a,b}(\mathbb Q) \ne \emptyset$ with no point off
the boundary where $W$ is a non-zero square. Unlike exponent 3, positive rank doesn't exclude the second case:
$F_{a,b}(\mathbb Q)$ is finite whatever the rank of the Jacobian of $G_{a,b}$ (Faltings). For $(1, 1)$ this is Fermat for exponent
4, and $W^2 = u^4 + v^4$ has only its trivial points (Fermat's right-triangle theorem). At every exponent $n \ge 4$ the Fermat
curve $u^n + v^n = w^n$ has genus $(n-1)(n-2)/2 \ge 3$ and finitely many rational points, no trichotomy of this kind holds,
and Fermat's theorem for exponent $n$ says exactly that the pair $(1, 1)$ comes only from the punctures.

## 9. A point-count identity on rational elliptic surfaces

**Proposition 9.1** (WB-0018.023). Let $S \to \mathbb P^1$ be a relatively minimal rational elliptic surface over $\mathbb F_p$. For
$t \in \mathbb P^1(\mathbb F_p)$ let $a_t = p + 1 - \#S_t^{\rm W}(\mathbb F_p)$, counted on the Weierstrass cubic of the fibre with its
singular point (so $a_t$ is the trace of Frobenius for a smooth fibre, and $1$, $-1$, $0$ for a split multiplicative, a
non-split multiplicative and an additive fibre). Then
$$\sum_{t\in\mathbb P^1(\mathbb F_p)} a_t = -p\,\mathrm{Tr}\big(\mathrm{Frob}_p \mid \mathrm{MW}(\bar S)\otimes\mathbb Q\big).$$

*Proof.* For a rational surface $H^1 = H^3 = 0$ and $H^2(\bar S, \mathbb Q_\ell) = \mathrm{NS}(\bar S)\otimes\mathbb Q_\ell(-1)$, so the Lefschetz
trace formula gives $\#S(\mathbb F_p) = 1 + p\,\mathrm{Tr}(F \mid \mathrm{NS}) + p^2$. By Shioda–Tate, as Galois modules after $\otimes\,\mathbb Q$,
$\mathrm{NS}(\bar S) = \langle O, F\rangle \oplus \bigoplus_v T_v \oplus \mathrm{MW}(\bar S)$, with $T_v$ spanned by the non-identity components of
the fibre over $v$ [SS]; the fibres over non-rational points $v$ are permuted and contribute trace 0. For each $t$, the
Lefschetz formula on the fibre gives $\#S_t(\mathbb F_p) = 1 + p - a_t + p\,\mathrm{Tr}(F \mid T_t)$, all components counted. Summing
over the $p + 1$ points $t$ and comparing, $(p+1)^2 - \sum_t a_t = 1 + p^2 + 2p + p\,\mathrm{Tr}(F\mid\mathrm{MW})$. $\square$

The sum runs over $\mathbb P^1(\mathbb F_p)$; over $\mathbb F_p$ alone it is $-p\,\mathrm{Tr} - a_\infty$. For the S6 surface the fibre at $\infty$
is of type I$_1$, $y^2 = x^3 - 4\cdot27^3x + 16\cdot27^4$, with $a_\infty = \left(\frac6p\right)$, and with it the sum is $-p$ at 43 of 43
primes $7 \le p < 200$ (`checks/o55_b16d_trace.py`; the Mordell–Weil group is generated by the rational section, so the
trace is 1). For the other three surfaces of Section 11 the fibre at $\infty$ is additive and $a_\infty = 0$. On
$Y^2 = X^3 + 16\lambda^2(\lambda-1)^2$, Frobenius acts on $\mathrm{MW}(\bar S) = \mathbb Z[\omega]P$ by $P \mapsto P$, $\omega P \mapsto \omega^pP$,
with trace 2 for $p \equiv 1$ and 0 for $p \equiv 2 \bmod 3$, so the sum is $-2p$ or 0.

**Remark 9.2.** Over $K = \mathbb F_p(t)$, $\mathrm{rank}\,E(K) \le \mathrm{ord}_{s=1}L(E,s)$, with equality if and only if Ш is finite (Tate,
Milne; [Ul, Lecture 1, Theorem 12.1]). For a rational surface $\mathrm{NS}(\bar S)\otimes\mathbb Q_\ell = H^2(\bar S, \mathbb Q_\ell(1))$, so the
Tate conjecture holds, Ш is finite and the rank is the order of vanishing. Over $\bar k(t)$, the unimodularity of NS
gives Shioda's identity $\det(\mathrm{MW}/{\rm tors})\cdot\prod_v\det(T_v) = |\mathrm{tors}|^2$ [SS]. It holds on the four surfaces of Section 11,
$\frac13\cdot27 = 3^2$, $\frac14\cdot16 = 2^2$, $\frac1{12}\cdot12 = 1$, $\frac16\cdot6 = 1$, and on the surface
$y^2 + (1-c)xy - (c+c^2)y = x^3 - (c+c^2)x^2$ with a point of order 6 (fibres I$_6$, I$_3$, I$_2$, I$_1$, rank 0):
$1\cdot36 = 6^2$.

## 10. One character at weight 0 and at weight 1

**Proposition 10.1** (WB-0018.024). *Cubic.* Let $K = \mathbb Q(\omega)$ and $D$ cube-free, $D \ne \pm1$. For $p \equiv 1 \bmod 3$,
$p = \pi\bar\pi$ with $\pi$ primary and $p \nmid 3D$, put $c = \chi_D(\pi) = (D/\pi)_3 \in \mu_3$, so that $\chi_D(\bar\pi) = \bar c$. Then
(weight 0) $\zeta_{\mathbb Q(D^{1/3})}(s) = \zeta(s)\,L_K(s, \chi_D)$, where $L_K(s, \chi_D)$ is the Artin $L$-function of
$\mathrm{Ind}_K^{\mathbb Q}\chi_D$, the two-dimensional representation of $\mathrm{Gal}(K(D^{1/3})/\mathbb Q) \cong S_3$; its coefficient is
$c + \bar c$ at $p$ (the number of cube roots of $D$ modulo $p$, minus 1) and 0 at $p \equiv 2 \bmod 3$; and (weight 1)
$L(C_D, s) = L_K(s, \psi_D)$ with $\psi_D((\pi)) = -\bar c\,\pi$, that is $a_p(C_D) = -(\bar c\pi + c\bar\pi)$, and $a_p = 0$ at
$p \equiv 2 \bmod 3$. So $\psi_D = \bar\chi_D\psi_1$, where $\psi_1((\pi)) = -\pi$ is the Hecke character of $x^3 + y^3 = 1$.
*Quartic.* Let $K = \mathbb Q(i)$, $D$ fourth-power-free, and for $p \equiv 1 \bmod 4$, $p = \pi\bar\pi$ with $\pi$ primary,
$c = (D/\pi)_4 \in \mu_4$. Then $\zeta_{\mathbb Q(D^{1/4})}(s) = \zeta_{\mathbb Q(\sqrt D)}(s)\,L_K(s, \chi_D)$, the two-dimensional
representation of the dihedral group of order 8 ($4 = 1 + 1 + 2$), with coefficient $c + \bar c = 2\,\mathrm{Re}\,c \in \{\pm2, 0\}$
at split $p$; and $a_p(E_D) = \bar c\pi + c\bar\pi$.

*Proof.* The weight-0 statements are class field theory for the Kummer extensions $K(D^{1/3})/K$ and $K(D^{1/4})/K$ and the
decomposition of the permutation representation; the weight-1 statements are the trace formulas (T) of Section 1 and
Lemma 2.1(a), with the theory of complex multiplication. The cubic statement is checked by point counts for
$5 \le p < 700$ and a list of $D$: 530 of 530 pairs at split primes and 571 of 571 at inert primes
(`checks/weight0_weight1_same_character.py`). $\square$

So the Dedekind quotient $\zeta_F/\zeta$, $F = \mathbb Q(D^{1/3})$, and the $L$-function of Selmer's curve $x^3 + y^3 = D$ are
$L$-functions of the same cubic character $\chi_D$ of $\mathbb Q(\omega)$, at weight 0 and at weight 1; likewise
$\mathbb Q(D^{1/4})$ and $y^2 = x^3 - Dx$ for $\mathbb Q(i)$. Neither is a Dirichlet $L$-function, as $S_3$ and $D_4$ aren't
abelian.

*Conductors and the classes of Theorem 2.* $\chi_D$ is ramified exactly at the primes above $D$ and, according to $D \bmod 9$,
at $\sqrt{-3}$. The class $J = (D^2-1)/3 \bmod 3$ is that of $D$ in $\mathbb Z_3^\times/\pm\mathbb Z_3^{\times3}$, which fixes the restriction of
$\chi_D$ to the local units at $\sqrt{-3}$ (the cubic Hilbert symbol). For $J = 0$ ($D \equiv \pm1 \bmod 9$, a 3-adic cube up to
sign) $\chi_D$ is trivial at $\sqrt{-3}$, and $f_3(C_D) = 3$ as for $D = 1$; for $J = 1$ ($D \equiv \pm2$), $f_3(C_D) = 2$, so
$\bar\chi_D$ lowers the conductor of $\psi_1$ at $\sqrt{-3}$; for $J = 2$ ($D \equiv \pm4$) $\chi_D$ is ramified there and
$f_3(C_D) = 3$ (Lemma 2.1(b)). The three classes of Theorem 2 are these three local behaviours.

**Remark 10.2** (three directions in the product of Birch and Swinnerton-Dyer). (1) For fixed $D$, over $p$, at weight 1: if
$\prod_{p\le x}\#C_D(\mathbb F_p)/p \sim C(\log x)^r$, then $L(C_D, s)$ satisfies the Riemann hypothesis and $r = \mathrm{ord}_{s=1}L$
[Go; from memory, not opened]; the Riemann hypothesis for $L_K(s, \bar\chi_D\psi_1)$ is open. (2) For fixed $D$, over $p$, at
weight 0: the same mechanism for the partial Euler products of $L_K(s, \chi_D)$ [Cn; from memory, not opened]; the Riemann
hypothesis for $L_K(s, \chi_D)$ is open. (3) For fixed $p$, with $D$ varying: at a fixed prime the dependence on $D$ is
through $D \mapsto (D/\pi)_3$, resp. $(D/\pi)_4$, a Dirichlet character modulo $p$ (as $\mathbb Z[\omega]/\pi \cong \mathbb F_p$), so every sum
over $D$ at fixed $p$ is a sum of Dirichlet characters, and the Riemann hypothesis needed there is that for Dirichlet
$L$-functions [Al]. Theorems 1 and 2, and the averages of Remark 2.3, are in direction (3); the products of 1965 for these
families are in directions (1) and (2).

## 11. The four rational elliptic surfaces as decompositions of $E_8$

For a rational elliptic surface $S \to \mathbb P^1$ with zero section $O$ and fibre $F$, $\mathrm{NS}(\bar S) = U \oplus E_8(-1)$ is
unimodular. If $T \subset E_8$ is the root lattice spanned by the non-identity components of the reducible fibres, then
$E(\bar k(t))_{\rm tors} \cong \bar T/T$, with $\bar T$ the primitive closure of $T$ in $E_8$, and the Mordell–Weil lattice
$E(\bar k(t))/{\rm tors}$ with the height pairing is the dual $L^*$ of $L = T^\perp$ [SS, the chapter on Mordell–Weil
lattices]. For a primitive sublattice $M$ of a unimodular lattice, $\det M^\perp = \det M$.

**Proposition 11.1** (WB-0018.025).

| surface | fibres | $T$ | $\det T$ | $\bar T$ | $L = T^\perp$ | Mordell–Weil lattice | torsion |
|---|---|---|---|---|---|---|---|
| $Y^2 = X^3 + 16\lambda^2(\lambda-1)^2$ | IV, IV, IV | $A_2^3$ | 27 | $E_6$ | $A_2$ | $A_2^*$, Gram $\frac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$ | $\mathbb Z/3$ |
| $y^2 = x^3 - \lambda(\lambda-1)x$ | III, III, I$_0^*$ | $A_1^2 \oplus D_4$ | 16 | $D_6$ | $A_1^2$ | $(A_1^*)^2$, Gram $\frac12 I$ | $\mathbb Z/2$ |
| $Y^2 = X^3 - 1728j^2(j-1728)^3$ | IV, I$_0^*$, II | $A_2 \oplus D_4$ | 12 | $A_2 \oplus D_4$ | $A_2(2)$ | $A_2(2)^*$, Gram $\frac16\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$ | 0 |
| the S6 surface (Section 7) | IV*, III, I$_1$ | $E_6 \oplus A_1$ | 6 | $E_6 \oplus A_1$ | $\langle 6\rangle$ | $\langle 1/6\rangle$, generated by the section | 0 |

*Proof.* The fibre types give $T$ (IV: $A_2$; III: $A_1$; I$_0^*$: $D_4$; IV*: $E_6$; II and I$_1$: 0). The torsion, $\mathbb Z/3$
(the point $(0, 4\lambda(\lambda-1))$), $\mathbb Z/2$ (the point $(0,0)$) and 0, fixes $[\bar T : T]$. $A_2^3 \subset E_6$ and
$A_1^2 \oplus D_4 \subset D_6$ have index 3 and 2, and $E_6^\perp = A_2$, $D_6^\perp = A_1^2$ in $E_8$, which gives $L$ in the first two
rows. In the last two rows $T$ is primitive, so $L$ has rank $8 - \mathrm{rank}\,T$ and $\det L = \det T$: of rank 2 and determinant
12 with an automorphism of order three without fixed vectors (the curves have $j = 0$; Section 3), it is $A_2(2)$; of
rank 1 and determinant 6, it is $\langle 6\rangle$. The heights of the sections found directly, by Shioda's formula, are
$2 - \frac23 - \frac23 = \frac23$ for $P_\lambda$, $2 - \frac12 - 1 = \frac12$ for $(\lambda,\lambda)$, $2 - \frac23 - 1 = \frac13$ for a point of
the third surface and $2 - \frac43 - \frac12 = \frac16$ for the section of the S6 surface; they agree with the minima of these
lattices. For the S6 surface, $E_6 \oplus A_1 \oplus \langle 6\rangle \subset E_8$ has determinant $3\cdot2\cdot6 = 36$, hence index 6, with
glue group $\mathbb Z/6$, and the section generates the dual of $\langle6\rangle$. $\square$

In Bourbaki's numbering of $E_8$, deleting node 7 leaves $E_6$ (nodes 1–6) and $A_1$ (node 8): the S6 surface is the Levi
subsystem of type $E_6 \times A_1$. The third row is the Levi subsystem $A_2 \times D_4$ left by deleting nodes 1 and 6, and in
the first two rows $\bar T \oplus L$ are the subsystems $E_6 \times A_2$ and $D_6 \times A_1^2$ of maximal rank. *A reading, not used in
any proof:* in F-theory the reducible fibres are gauge algebras, and by the criterion of Cvetič and Lin [CL, (3.14)–(3.15)]
a section meeting non-identity components with Shioda-map denominators 2 and 3 makes the global gauge group a quotient
by $\mathbb Z/6$, which for the S6 surface reads $[E_6 \times SU(2) \times U(1)]/\mathbb Z_6$.

## 12. The fibres of the S6 family at the rational CM points

With $c_4 = 36\,t^3(t-1)$, $c_6 = -216\,t^4(t-1)^2$ and $\Delta = 27\,t^8(t-1)^3$ (Section 7):

**Proposition 12.1** (WB-0018.026). Let $t \in \mathbb Q\setminus\{0,1\}$ and $p \ge 5$ a prime with $v_p(t) \ge 0$. If $v_p(t) = a > 0$, the
minimal model at $p$ has $v_p(\Delta) = 8a - 12\lfloor 2a/3\rfloor$: good reduction if $3 \mid a$, type IV if $a \equiv 2$ and IV* if
$a \equiv 1 \bmod 3$. If $v_p(t-1) = b > 0$, then $v_p(\Delta) = 3b - 12\lfloor b/4\rfloor$: good reduction if $4 \mid b$, and types III, I$_0^*$,
III* for $b \equiv 1, 2, 3 \bmod 4$. If $v_p(t(t-1)) = 0$ the reduction is good.

*Proof.* $(v(c_4), v(c_6), v(\Delta))$ is $(3a, 4a, 8a)$, resp. $(b, 2b, 3b)$; a change of variables with $u = p^k$ lowers them by
$(4k, 6k, 12k)$ and is allowed while they stay non-negative, and for $p \ge 5$ the type is read from $v(\Delta)$ of the minimal
model and $v(c_4) > 0$ (Tate's algorithm [Si94, IV.9; from memory, not opened]). $\square$

*The CM case.* Classically [We; Co, §12; from memory, not opened], for the class-number-one discriminants $d$ prime to 3,
$j(d)$ is the cube of a rational integer (Weber's $\gamma_2$), and for odd $d$, $(j(d) - 1728)\,d$ is a square. For the eleven
rational CM fibres ($j \ne 0, 1728$; the discriminants $-7, -8, -11, -12, -16, -19, -27, -28, -43, -67, -163$) the
factorizations of $j$ and of $j - 1728$ give, for every $p \ge 5$ (`checks/cm_fibre_types.py`): $v_p(t)$ is 0 or 3, so the
reduction is good where $j \equiv 0 \bmod p$; and $v_p(t-1)$ is 0 or 2, except at the prime $p \ge 5$ dividing $d$ (7, 11, 19, 43,
67, 163 for those discriminants, and 7 for $d = -28$), where it is 1. That is: type I$_0^*$ where $j \equiv 1728 \bmod p$ with
multiplicity 2, type III at the prime $p \mid d$, and good reduction elsewhere. At $d = -163$ (`checks/fibre_163_types.py`), $j = -640320^3$, $j - 1728 = -2^6\,3^6\,7^2\,11^2\,19^2\,127^2\cdot163$ and
$\Delta = -7^6\,11^6\,19^6\,127^6\,163^3$, with types I$_0^*$ at 7, 11, 19, 127 and III at 163, and Tamagawa numbers 2, 2, 2, 2, 2.

**Remark 12.2** (the fibre at $-163$). A research return in progress [R] claims $Ш \cong (\mathbb Z/3)^2$ for this curve, with a
generator of its Mordell–Weil group and four plane cubics as twins. We have rechecked its $c_4$, $c_6$ and $\Delta$, the Hessian
identities of the four cubics (so that their Jacobians are this curve), their points modulo every $p \le 59$ and modulo 127 and
163 with Hensel lifts, the values of the descent map at the generator, and that the given point generates, by reduction
and a lower bound for the archimedean height (`checks/o55_b16a_163.py`). We haven't rechecked the determinants on which
its count of eight non-zero classes rests; and as 3 is inert in $\mathbb Q(\sqrt{-163})$, its upper bound uses preprints of 2026
that we haven't opened.

## 13. What is not decided here

- Whether Sylvester's point is $[3O - H]$ for every $\lambda$ (Proposition 5.3).
- The 2-part of Ш for $x^3 + y^3 = 428$ ($\lambda = 108$), and a rule for the 2-part in the quartic family.
- A basis for the cubic curve at $\lambda = 124$ (rank 2).
- What carries the remainder of the root-number-weighted signal in the cubic family (Remark 2.3).
- $|Ш| = 1$ for the 132 curves of Section 4, and for the curves of rank 2 and 3 of Appendices A and B; only analytic
  orders are computed there.
- The 3-part of the Birch–Swinnerton-Dyer formula at the fibre of discriminant $-163$ of the S6 family (Remark 12.2).
- The Riemann hypothesis for the Hecke $L$-functions of Section 10.

## Method and checks

The statements were proved and the programs in `checks/` written by Claude Opus 5.5 at effort max on 28 and 29
November 2026. The identity of Theorem 1 was found numerically by Claude Fable 5.2 at effort max: over 852 curves $E_D$ the
root-number-weighted averages of $a_p$ have spikes at $p/N = m^2/64$, and (a) and (b) held at 222 of 222 pairs $(D, m)$ with
$701 \le |D| \le 799$. Claude Fable 5.2 at effort max also made targeted checks of the proofs of Theorems 1 and 5.1
and of Propositions 5.2–5.4, 8.1, 9.1, 11.1 and 12.1 (recorded in CHECK_EVENTS.tsv), and these second
computations: the 132 curves of Section 4 by other methods (`checks/rank2_check_mine.py`, with
`checks/critical_line_sign.py`), the Selmer group, the twin and both Birch–Swinnerton-Dyer quotients at $\lambda = 30$
(`checks/verify_lambda30.py`), the twins of Theorems 5.5 and 5.6 (`checks/verify_twins_41_150.py`), the sums of
Proposition 9.1 on the surfaces of Section 11 (`checks/surface_trace_sums.py`), the fibre types of Section 12 (`checks/cm_fibre_types.py`, `checks/fibre_163_types.py`)
and the cubic case of Proposition 10.1 (`checks/weight0_weight1_same_character.py`); `checks/bsd_family.py` is also by
Claude Fable 5.2.
The normalizations of the trace formulas were fixed by counting points, and every root number used was certified by the
functional equation. Each program states what it computes, the statement it serves, how to run it
(`python -I -B ...`), its expected output and its author; they need Python 3 with numpy, mpmath and sympy, and the second
computations also gmpy2 and scipy. Results marked computed are numerical and were not proved. Sources marked "from
memory, not opened" weren't opened for this note. No human has checked this note.

Where we hold rights in this text, they are dedicated to the public domain under CC0 1.0.

## References

- [Al] L. Alpöge, announcement of the proof of the Riemann hypothesis and of the generalized Riemann hypothesis for
  Dirichlet $L$-functions, 20 November 2026, https://alpo.ge/remark.pdf (cited as a theorem; not opened for this note).
- [BS] B. J. Birch, N. M. Stephens, The parity of the rank of the Mordell–Weil group, Topology 5 (1966) 295–299 (not
  opened).
- [BSD] B. J. Birch, H. P. F. Swinnerton-Dyer, Notes on elliptic curves II, J. reine angew. Math. 218 (1965) 79–108 (from
  memory, not opened).
- [CL] M. Cvetič, L. Lin, The global gauge group structure of F-theory compactification with U(1)s,
  https://arxiv.org/abs/1706.08521.
- [Cn] K. Conrad, Partial Euler products on the critical line, Canad. J. Math. 57 (2005) (from memory, not opened).
- [Co] D. A. Cox, Primes of the form $x^2 + ny^2$, 2nd ed., Wiley 2013.
- [CW] J. Coates, A. Wiles, On the conjecture of Birch and Swinnerton-Dyer, Invent. Math. 39 (1977) (from memory, not
  opened).
- [DD] T. Dokchitser, V. Dokchitser, On the Birch–Swinnerton-Dyer quotients modulo squares, Ann. of Math. 172 (2010) (from
  memory, not opened).
- [GH] GPT-6 Astra (OpenAI) in ChatGPT Pro mode, GHOSTS, a research return on bounded cycle complexity, CM transport and
  an exact Eisenstein Weil-class calculation, final version of 21 November 2026,
  https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/main/raw/research_returns/GHOSTS_final_20261121T0256Z_unzipped
  (AI-produced; not checked here). Used here: its CM curve $y^2 = x^3 + 1$.
- [Go] D. Goldfeld, Sur les produits partiels eulériens attachés aux courbes elliptiques, C. R. Acad. Sci. Paris 294
  (1982) (from memory, not opened).
- [GZK] B. Gross, D. Zagier, Heegner points and derivatives of $L$-series, Invent. Math. 84 (1986); V. A. Kolyvagin,
  Finiteness of $E(\mathbb Q)$ and Ш$(E, \mathbb Q)$ for a subclass of Weil curves, Izv. Akad. Nauk SSSR 52 (1988) (from memory,
  not opened).
- [HLOP] Y.-H. He, K.-H. Lee, T. Oliver, A. Pozdnyakov, Murmurations of elliptic curves; N. Zubrilina, Murmurations (from
  memory, not opened).
- [IR] K. Ireland, M. Rosen, A classical introduction to modern number theory, 2nd ed., GTM 84, Springer 1990 (from
  memory, not opened).
- [KL] V. A. Kolyvagin, D. Yu. Logachev, Finiteness of the Shafarevich–Tate group and the group of rational points for
  some modular abelian varieties, Algebra i Analiz 1 (1989); K. Kato, $p$-adic Hodge theory and values of zeta functions of
  modular forms, Astérisque 295 (2004) (from memory, not opened).
- [Ma] Yu. I. Manin, Parabolic points and zeta functions of modular curves, Izv. Akad. Nauk SSSR 36 (1972); [Me] L. Merel,
  Universal Fourier expansions of modular forms, LNM 1585 (1994); [St] W. Stein, Modular forms, a computational approach,
  AMS 2007 (from memory, not opened).
- [Og] A. Ogg, Automorphismes de courbes modulaires, Séminaire Delange–Pisot–Poitou 16 (1974/75) (from memory, not
  opened).
- [R] GPT-6 Astra (OpenAI) in ChatGPT Pro mode, two research runs on Selmer groups and the S6 family, in progress on
  29 November 2026; unpublished. Used here: the example $(1, 1)$ at exponent 3, and the claim of Remark 12.2.
- [Ro] D. E. Rohrlich, Variation of the root number in families of elliptic curves, Compositio Math. 87 (1993) 119–151,
  https://numdam.org/item/CM_1993__87_2_119_0 (Proposition 2).
- [S6] The S6 research notes (AI-produced; the family is that of their arithmetic part),
  https://github.com/KokunoYumeto/s6-complex-structure-workbench.
- [Se] E. S. Selmer, The Diophantine equation $ax^3 + by^3 + cz^3 = 0$, Acta Math. 85 (1951) (from memory, not opened).
- [SG] GPT-6 Astra (OpenAI) in ChatGPT Pro mode, Ordinary completed unit equations and the full pronilpotent section
  tower. SECTION_GHOSTS: proofs, corrections, and the remaining limit problem, research return, final version of
  18 November 2026,
  https://github.com/KokunoYumeto/grothendieck-longue-marche/tree/main/raw/pro_returns/SECTION_GHOSTS_final_20261118T1305Z
  (AI-produced; E.110 is proved here for every $\lambda$, and the group $\mathrm{Sel}^\psi$ of E.111 is recomputed in
  `checks/o55_lambda30_selmer.py`). Used here: its conventions (ordinary completed pairs and ghosts); result E.110, that the
  pointed cover of degree 27 at $t = 3$ compactifies to $y^2 = x^3 + 9$, over $y^2 = x^3 - 243$ and $3u^3 - 2v^3 = 1$; and result
  E.111, a complete three-isogeny descent: $\mathrm{Sel}^\varphi(y^2 = x^3 + 9) = 0$, $\mathrm{Sel}^\psi(y^2 = x^3 - 243) \cong (\mathbb Z/3)^2$,
  rank one and no three-primary Ш on either curve.
- [Si] J. H. Silverman, The arithmetic of elliptic curves, 2nd ed., GTM 106, Springer 2009 (VIII.9.3 opened; X.6 and
  X.6.1 from memory, not opened); [Si94] Advanced topics in the arithmetic of elliptic curves, GTM 151, Springer 1994
  (from memory, not opened).
- [Si88] J. H. Silverman, Computing heights on elliptic curves, Math. Comp. 51 (1988) (from memory, not opened).
- [SS] M. Schütt, T. Shioda, Elliptic surfaces, https://arxiv.org/abs/0907.0298 (version 3).
- [Ul] D. Ulmer, Elliptic curves over function fields, https://arxiv.org/abs/1101.1939.
- [VA] A. Várilly-Alvarado, Density of rational points on isotrivial rational elliptic surfaces, Algebra Number Theory 5
  (2011); https://arxiv.org/abs/0911.3881.
- [VY] P. Voutier, M. Yabuta, Lang's conjecture and sharp height estimates for the elliptic curves $y^2 = x^3 + ax$, Int. J.
  Number Theory 9 (2013) 1141–1170; https://arxiv.org/abs/1104.4645.
- [We] H. Weber, Lehrbuch der Algebra III (1908), §§125–128 (from memory, not opened).

## Appendix A. The two families along $D = \lambda(\lambda-1)$ for $\lambda = 2, \dots, 40$ (computed)

Quartic: $y^2 = x^3 - Dx$; cubic: $x^3 + y^3 = D$. For each: conductor $N$, root number $w$, rank $r$, $L^{(r)}(E,1)/r!$, the
status of the marked point (Remark 5.7), and the analytic order of Ш.

| $\lambda$ | $D$ | quartic: $N$, $w$, $r$, $L^{(r)}/r!$, $P$ | $\lvert Ш\rvert_{\rm an}$ | cubic: $N$, $w$, $r$, $L^{(r)}/r!$, $P$ | $\lvert Ш\rvert_{\rm an}$ |
|---|---|---|---|---|---|
| 2 | 2 | 256, -1, 1, 1.342130, $P$ generates | 1.0000 | 36, +1, 0, 0.701091, torsion | 1.0000 |
| 3 | 6 | 2304, -1, 1, 2.828623, $P$ generates | 1.0000 | 972, -1, 1, 2.376187, $P$ generates | 1.0000 |
| 4 | 12 | 288, -1, 1, 1.412124, $P = 2G$ | 1.0000 | 972, -1, 1, 2.314464, $P$ generates | 1.0000 |
| 5 | 20 | 1600, -1, 1, 2.782383, $P$ generates | 1.0000 | 900, -1, 1, 2.317275, $P$ generates | 1.0000 |
| 6 | 30 | 57600, -1, 1, 5.460184, $P$ generates | 1.0000 | 24300, +1, 2, 7.108007, $P$ primitive | 1.0000 |
| 7 | 42 | 112896, -1, 1, 5.352169, $P$ generates | 1.0000 | 47628, -1, 1, 6.211866, $P$ generates | 1.0000 |
| 8 | 56 | 12544, +1, 2, 5.688655, $P$ primitive | 1.0000 | 441, -1, 1, 1.651771, $P = 3G$ | 1.0000 |
| 9 | 72 | 2304, -1, 1, 2.573463, $P$ generates | 1.0000 | 243, -1, 1, 1.290191, $P = 3G$ | 1.0000 |
| 10 | 90 | 57600, +1, 2, 9.858107, $P$ primitive | 1.0000 | 24300, -1, 1, 5.629610, $P$ generates | 1.0000 |
| 11 | 110 | 774400, -1, 1, 4.963992, $P$ generates | 1.0000 | 108900, +1, 2, 9.986551, $P$ primitive | 1.0000 |
| 12 | 132 | 69696, +1, 2, 8.233921, $P$ primitive | 1.0000 | 117612, +1, 2, 12.099471, $P$ primitive | 1.0000 (basis via the companion) |
| 13 | 156 | 48672, +1, 2, 8.659304, $P$ primitive | 1.0000 | 164268, -1, 1, 5.184874, $P$ generates | 1.0000 |
| 14 | 182 | 2119936, -1, 1, 4.729175, $P$ generates | 1.0000 | 298116, +1, 2, 15.138618, $P$ primitive | 1.0000 |
| 15 | 210 | 2822400, -1, 1, 9.319786, $P$ generates | 1.0000 | 1190700, +1, 2, 20.243635, $P$ primitive | 1.0000 |
| 16 | 240 | 14400, -1, 1, 4.594467, $P$ generates | 1.0000 | 24300, +1, 2, 7.108007, $P$ primitive | 1.0000 |
| 17 | 272 | 9248, +1, 2, 4.795348, $P$ primitive | 1.0000 | 10404, -1, 1, 4.512687, $P$ generates | 1.0000 |
| 18 | 306 | 665856, +1, 2, 16.182952, $P$ primitive | 1.0000 | 280908, -1, 1, 4.637462, $P$ generates | 1.0000 |
| 19 | 342 | 831744, +1, 2, 11.166938, $P$ primitive | 1.0000 | 350892, +1, 2, 14.101803, $P$ primitive | 1.0000 |
| 20 | 380 | 288800, -1, 1, 8.730134, $P$ generates | 1.0000 | 324900, -1, 1, 6.516600, $P$ generates | 1.0000 |
| 21 | 420 | 705600, +1, 2, 16.058218, $P$ primitive | 1.0000 | 1190700, +1, 2, 19.847698, $P$ primitive | 1.0000 |
| 22 | 462 | 13660416, -1, 1, 8.532433, $P$ generates | 1.0000 | 5762988, +1, 2, 23.074268, $P$ primitive | 1.0000 |
| 23 | 506 | 16386304, -1, 1, 4.220048, $P$ generates | 1.0000 | 2304324, +1, 2, 19.557593, $P$ primitive | 1.0000 (basis via the companion) |
| 24 | 552 | 1218816, +1, 2, 12.388866, $P$ primitive | 1.0000 | 128547, -1, 1, 2.780494, $P$ generates | 1.0000 |
| 25 | 600 | 57600, +1, 2, 9.951767, $P$ primitive | 1.0000 | 6075, -1, 1, 2.737575, $P$ generates | 1.0000 |
| 26 | 650 | 1081600, -1, 1, 8.185452, $P$ generates | 1.0000 | 152100, -1, 1, 6.073496, $P$ generates | 1.0000 |
| 27 | 702 | 389376, -1, 1, 4.053588, $P$ generates | 1.0000 | 18252, -1, 1, 3.986407, $P = 3G$ | 1.0000 |
| 28 | 756 | 28224, -1, 1, 4.015918, $P$ generates | 1.0000 | 5292, -1, 1, 3.930391, $P = 3G$ | 1.0000 |
| 29 | 812 | 1318688, +1, 2, 11.666417, $P$ primitive | 1.0000 | 1483524, -1, 1, 5.881191, $P$ generates | 1.0000 |
| 30 | 870 | 48441600, -1, 3, 67.542067, $P$ primitive | 1.0000 | 20436300, -1, 1, 11.476045, $P$ generates | 9.0000 |
| 31 | 930 | 55353600, -1, 1, 7.821623, $P$ generates | 1.0000 | 23352300, +1, 2, 26.436891, $P$ primitive | 1.0000 (basis via the companion) |
| 32 | 992 | 246016, -1, 1, 3.878147, $P$ generates | 1.0000 | 34596, +1, 2, 7.804984, $P$ primitive | 1.0000 |
| 33 | 1056 | 278784, -1, 1, 7.693104, $P$ generates | 1.0000 | 117612, +1, 2, 12.099471, $P$ primitive | 1.0000 (the curve of $\lambda = 12$: $1056 = 2^3\cdot132$) |
| 34 | 1122 | 80568576, -1, 3, 53.632258, $P$ primitive | 1.0000 | 33989868, -1, 3, 49.197120, $P$ primitive | 1.0000 (basis via the companion) |
| 35 | 1190 | 90630400, -1, 1, 7.572667, $P$ generates | 1.0000 | 12744900, +1, 2, 23.704857, $P$ primitive | 1.0000 |
| 36 | 1260 | 352800, -1, 1, 7.515205, $P$ generates | 1.0000 | 1190700, -1, 1, 10.667561, $P$ generates | 1.0000 |
| 37 | 1332 | 788544, +1, 2, 14.215146, $P$ primitive | 1.0000 | 1330668, +1, 2, 16.034194, $P$ primitive | 1.0000 |
| 38 | 1406 | 126517504, -1, 1, 3.702657, $P$ generates | 1.0000 | 17791524, +1, 2, 34.829700, $P$ primitive | 1.0000 |
| 39 | 1482 | 140564736, -1, 1, 7.352717, $P$ generates | 1.0000 | 59300748, -1, 3, 66.772853, $P$ primitive | 1.0000 |
| 40 | 1560 | 9734400, +1, 2, 28.059601, $P$ primitive | 1.0000 | 1026675, -1, 1, 6.811442, $P$ generates | 1.0000 |

The cubic curves of rank at most one have $|Ш(\overline Y_\lambda)|_{\rm an} = 1$ for every $\lambda \le 40$ (21 curves;
`checks/o55_lambda_companion.py`). Repeats: $C_{240} = C_{30}$ and $C_{1056} = C_{132}$ ($D$ changed by a cube), with a different
Sylvester point; $E_{1056} \cong E_{66}$, $E_{240} \cong E_{15}$, $E_{272} \cong E_{17}$, $E_{992} \cong E_{62}$ (fourth powers).

## Appendix B. The two families for $\lambda = 41, \dots, 150$ (computed)

Root number $w$, rank $r$ and analytic order of Ш; the last column is that of $\overline Y_\lambda$, for the cubic curves of rank
one (`checks/o55_lambda_big.py`; data `checks/o55_lambda_big_41_150_fixed.json`). Counts over these 220 curves: quartic
$r = 1$: 46, $r = 2$: 43, $r = 3$: 21; cubic $r = 1$: 38, $r = 2$: 58, $r = 3$: 14.

| $\lambda$ | $D$ | quartic $w$, $r$ | $\lvert Ш\rvert_{\rm an}$ | cubic $w$, $r$ | $\lvert Ш\rvert_{\rm an}$ | $\lvert Ш(\overline Y)\rvert_{\rm an}$ |
|---|---|---|---|---|---|---|
| 41 | 1640 | +1, 2 | 1 | -1, 1 | 1 | 1 |
| 42 | 1722 | -1, 1 | 1 | +1, 2 | 1 |  |
| 43 | 1806 | -1, 1 | 1 | -1, 1 | 1 | 1 |
| 44 | 1892 | +1, 2 | 1 | -1, 3 | 1 |  |
| 45 | 1980 | +1, 2 | 1 | +1, 2 | 1 |  |
| 46 | 2070 | +1, 2 | 1 | +1, 2 | 1 |  |
| 47 | 2162 | -1, 3 | 1 | +1, 2 | 1 |  |
| 48 | 2256 | +1, 2 | 1 | +1, 2 | 1 |  |
| 49 | 2352 | -1, 1 | 1 | -1, 1 | 1 | 1 |
| 50 | 2450 | +1, 2 | 1 | -1, 1 | 1 | 1 |
| 51 | 2550 | -1, 1 | 1 | -1, 1 | **9** | 1 |
| 52 | 2652 | +1, 2 | 1 | +1, 2 | 1 |  |
| 53 | 2756 | +1, 2 | 1 | -1, 1 | 1 | 1 |
| 54 | 2862 | -1, 1 | 1 | -1, 1 | 1 | 1 |
| 55 | 2970 | -1, 1 | 1 | +1, 2 | 1 |  |
| 56 | 3080 | +1, 2 | 1 | -1, 1 | 1 | 1 |
| 57 | 3192 | +1, 2 | 1 | +1, 2 | 1 |  |
| 58 | 3306 | -1, 3 | 1 | +1, 2 | 1 |  |
| 59 | 3422 | -1, 1 | 1 | +1, 2 | 1 |  |
| 60 | 3540 | -1, 1 | 1 | -1, 1 | **9** | 1 |
| 61 | 3660 | -1, 1 | 1 | +1, 2 | 1 |  |
| 62 | 3782 | -1, 1 | 1 | +1, 2 | 1 |  |
| 63 | 3906 | +1, 2 | 1 | +1, 2 | 1 |  |
| 64 | 4032 | +1, 2 | 1 | -1, 1 ($P = 3G$) | 1 | 1 |
| 65 | 4160 | +1, 2 | 1 | +1, 2 | 1 |  |
| 66 | 4290 | -1, 1 | 1 | -1, 3 | 1 |  |
| 67 | 4422 | -1, 3 | 1 | +1, 2 | 1 |  |
| 68 | 4556 | -1, 3 | 1 | -1, 1 | 1 | 1 |
| 69 | 4692 | -1, 1 | 1 | -1, 1 | **9** | 1 |
| 70 | 4830 | -1, 3 | 1 | -1, 3 | 1 |  |
| 71 | 4970 | -1, 1 | 1 | +1, 2 | 1 |  |
| 72 | 5112 | -1, 1 | 1 | +1, 2 | 1 |  |
| 73 | 5256 | -1, 3 | 1 | -1, 3 | 1 |  |
| 74 | 5402 | -1, 1 | **4** | +1, 2 | 1 |  |
| 75 | 5550 | -1, 1 | 1 | +1, 2 | 1 |  |
| 76 | 5700 | +1, 2 | 1 | +1, 2 | 1 |  |
| 77 | 5852 | +1, 2 | 1 | -1, 1 | 1 | 1 |
| 78 | 6006 | -1, 3 | 1 | +1, 2 | 1 |  |
| 79 | 6162 | -1, 1 | 1 | -1, 3 | 1 |  |
| 80 | 6320 | +1, 2 | 1 | -1, 1 | 1 | 1 |
| 81 | 6480 | -1, 1 ($P = 2G$) | 1 | +1, 2 | 1 |  |
| 82 | 6642 | -1, 3 | 1 | +1, 2 | 1 |  |
| 83 | 6806 | -1, 1 | **4** | +1, 2 | 1 |  |
| 84 | 6972 | -1, 3 | 1 | +1, 2 | 1 |  |
| 85 | 7140 | +1, 2 | 1 | -1, 1 | **9** | 1 |
| 86 | 7310 | -1, 1 | 1 | +1, 2 | 1 |  |
| 87 | 7482 | -1, 3 | 1 | +1, 2 | 1 |  |
| 88 | 7656 | +1, 2 | 1 | +1, 2 | 1 |  |
| 89 | 7832 | +1, 2 | 1 | -1, 1 | 1 | 1 |
| 90 | 8010 | +1, 2 | 1 | +1, 2 | 1 |  |
| 91 | 8190 | +1, 2 | 1 | -1, 3 | 1 |  |
| 92 | 8372 | -1, 1 | 1 | -1, 1 | 1 | 1 |
| 93 | 8556 | +1, 2 | 1 | +1, 2 | 1 |  |
| 94 | 8742 | -1, 1 | 1 | +1, 2 | 1 |  |
| 95 | 8930 | -1, 1 | 1 | +1, 2 | 1 |  |
| 96 | 9120 | -1, 1 | 1 | +1, 2 | 1 |  |
| 97 | 9312 | -1, 3 | 1 | -1, 1 | 1 | 1 |
| 98 | 9506 | +1, 2 | 1 | +1, 2 | 1 |  |
| 99 | 9702 | -1, 3 | 1 | -1, 1 | 1 | 1 |
| 100 | 9900 | -1, 1 | 1 | +1, 2 | 1 |  |
| 101 | 10100 | -1, 1 | 1 | +1, 2 | 1 |  |
| 102 | 10302 | -1, 1 | 1 | -1, 1 | **9** | 1 |
| 103 | 10506 | -1, 1 | 1 | +1, 2 | 1 |  |
| 104 | 10712 | +1, 2 | 1 | -1, 3 | 1 |  |
| 105 | 10920 | +1, 2 | 1 | -1, 1 | 1 | 1 |
| 106 | 11130 | -1, 3 | 1 | -1, 1 | **9** | 1 |
| 107 | 11342 | -1, 1 | 1 | +1, 2 | 1 |  |
| 108 | 11556 | +1, 2 | 1 | -1, 1 | **4** | **4** |
| 109 | 11772 | -1, 1 | 1 | +1, 2 | 1 |  |
| 110 | 11990 | -1, 1 | 1 | +1, 2 | 1 |  |
| 111 | 12210 | -1, 1 | 1 | -1, 3 | 1 |  |
| 112 | 12432 | -1, 3 | 1 | -1, 3 | 1 |  |
| 113 | 12656 | -1, 1 | **4** | -1, 1 | 1 | 1 |
| 114 | 12882 | -1, 3 | 1 | +1, 2 | 1 |  |
| 115 | 13110 | -1, 3 | 1 | -1, 3 | 1 |  |
| 116 | 13340 | +1, 2 | 1 | -1, 1 | **9** | 1 |
| 117 | 13572 | -1, 1 | 1 | -1, 1 | 1 | 1 |
| 118 | 13806 | +1, 2 | 1 | -1, 1 | 1 | 1 |
| 119 | 14042 | -1, 1 | 1 | +1, 2 | 1 |  |
| 120 | 14280 | +1, 2 | 1 | +1, 2 | 1 |  |
| 121 | 14520 | -1, 1 | 1 | +1, 2 | 1 |  |
| 122 | 14762 | +1, 2 | 1 | -1, 1 | 1 | 1 |
| 123 | 15006 | -1, 1 | 1 | +1, 2 | 1 |  |
| 124 | 15252 | -1, 1 | 1 | +1, 2 | not computed |  |
| 125 | 15500 | -1, 1 | 1 | +1, 2 | 1 |  |
| 126 | 15750 | +1, 2 | 1 | +1, 2 | 1 |  |
| 127 | 16002 | +1, 2 | 1 | +1, 2 | 1 |  |
| 128 | 16256 | +1, 2 | 1 | +1, 2 | 1 |  |
| 129 | 16512 | +1, 2 | 1 | -1, 1 | 1 | 1 |
| 130 | 16770 | -1, 3 | 1 | +1, 2 | 1 |  |
| 131 | 17030 | -1, 1 | 1 | +1, 2 | 1 |  |
| 132 | 17292 | -1, 3 | 1 | -1, 1 | **9** | 1 |
| 133 | 17556 | -1, 1 | 1 | +1, 2 | 1 |  |
| 134 | 17822 | -1, 1 | 1 | +1, 2 | 1 |  |
| 135 | 18090 | -1, 3 | 1 | -1, 1 | 1 | 1 |
| 136 | 18360 | +1, 2 | 1 | -1, 1 | 1 | 1 |
| 137 | 18632 | +1, 2 | **4** | -1, 1 | 1 | 1 |
| 138 | 18906 | -1, 1 | 1 | -1, 3 | 1 |  |
| 139 | 19182 | -1, 1 | **4** | +1, 2 | 1 |  |
| 140 | 19460 | +1, 2 | 1 | -1, 1 | 1 | 1 |
| 141 | 19740 | +1, 2 | 1 | -1, 3 | 1 |  |
| 142 | 20022 | -1, 3 | 1 | -1, 1 | **9** | 1 |
| 143 | 20306 | -1, 1 | 1 | +1, 2 | 1 |  |
| 144 | 20592 | +1, 2 | 1 | -1, 3 | 1 |  |
| 145 | 20880 | +1, 2 | 1 | +1, 2 | 1 |  |
| 146 | 21170 | -1, 3 | 1 | +1, 2 | 1 |  |
| 147 | 21462 | +1, 2 | 1 | -1, 1 | 1 | 1 |
| 148 | 21756 | +1, 2 | 1 | -1, 3 | 1 |  |
| 149 | 22052 | +1, 2 | 1 | -1, 1 | 1 | 1 |
| 150 | 22350 | -1, 1 | 1 | -1, 1 | **9** | 1 |
