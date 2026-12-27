# How many detector axes are needed?

## 1. A sharp bound with monotone calibration

In [DIMENSION](DIMENSION.md) a single co-located mass–field contact converts an ordinary two-party input into a pair of response ports. The input dimensions are \(d,d\), and **every product input** must have an ordinary quantum realization even at perfect delivery. The output table depends affinely on the input and has uniform sign marginals. Failure with probability \(1-p\) replaces both responses by independent fair signs. The flags are inaccessible. As there, consider delivered tables of independent copies. No additional source records are retained.

We quantify the cost in the number of available angular settings. Assume that for every input \(\omega\) the correlation before loss is
\[
       C_\omega(\theta,\eta)=f_\omega(\cos(\theta-\eta))
\]
where \(f_\omega\) is odd, bounded by one in absolute value and monotone. Either monotonicity direction is allowed. One important case uses a single increasing calibration and an affine contrast of either sign, as in DIMENSION (D3). Count an axis modulo \(\pi\), since the other orientation just relabels its signs. Each laboratory can use at most \(q\) fixed axes per copy, including all choices in an adaptive protocol. The two lists may differ. All classical processing of these tests is allowed.

For \(q\ge1\) put
\[
    A_q=\frac1q\sum_{\substack{1\le k<2q\\ k\ {\rm odd}}}
                 \csc\left(\frac{\pi k}{2q}\right).
\]
For a fixed input \(\rho\) and \(B\ge1\), define
\[
 S_B(\rho)=
     \max_W\big\{\operatorname{tr}(W\rho):\
             W=W^*,\quad \|W\|_{\rm op}\le B,\quad
        |\operatorname{tr}(W\tau)|\le1\ \text{for all product states }\tau\big\}.
                                                                    \tag{Q1}
\]
The exact criterion for the existence of an advantage within this class is
\[
                            p S_{A_q}(\rho)>1 .                    \tag{Q2}
\]
Failure of (Q2) gives an ordinary quantum simulation. Strict inequality yields the fixed-success, two-answer communication separation in THRESHOLD §5. Both laboratories need at most \(q\) axes. The construction uses one common, real analytic, strictly increasing single-port calibration, and a fixed contrast observable chosen for the intended state.

When the source state may be chosen freely, (Q2) simplifies to
\[
                       p\min\{A_q,2d-1\}>1.                        \tag{Q3}
\]
Thus the first number of axes sufficient for **every** \(p>1/(2d-1)\) is the smallest \(q\) with \(A_q\ge2d-1\). This number is \(\exp(\pi d+O(1))\). For this statement the calibration may be chosen for the given \(p\). Without the monotonicity requirement the corresponding order is only \(\Theta(d^2)\).

## 2. The upper bound

For a fixed finite list on either side, let \(\mathcal Q\) be the set of ordinary quantum sign correlation matrices with uniform marginals. It consists of the matrices \(M_{ij}=u_i\cdot v_j\) of real vectors of norm at most one. One direction follows by applying the local Hermitian contractions to a purification and taking the underlying real Hilbert space. For the converse, take an orthonormal basis of the vector span, whose dimension \(D\) need not exceed the total list length. The matrices
\[
          \Gamma_j=Z^{\otimes(j-1)}\otimes X\otimes I^{\otimes(D-j)}
\]
are traceless pairwise anticommuting Pauli products with squares \(I\). For a vector \(u\) the observable \(\sum_j u_j\Gamma_j\) has norm \(\|u\|\). On an ordinary maximally entangled state use this observable on the first side and the transpose of the analogous one on the second. The normalized trace identity gives exactly the desired product. Each contraction \(T\) means the effects \((I\pm T)/2\). The all-zero matrix is trivial. Hence \(\mathcal Q\) is compact, convex by shared randomness, symmetric and spans the real matrix space.

For every input \(\omega\) the table on these finite lists satisfies
\[
                             C_\omega/A_q\in\mathcal Q .           \tag{Q4}
\]
It suffices to bound the number of axes on the first side only. Complete its list to \(q\) axes if necessary. Sort representatives in \([0,\pi)\) and append their translates by \(\pi\) in the same order. For a fixed second angle let \(w_i\), \(0\le i<2q\), be that column on this doubled list. Then \(w_{i+q}=-w_i\), and its cyclic total variation is at most four by monotonicity on each semicircle starting at the second angle. For its discrete coefficients
\[
      d_k=\frac1{2q}\sum_{i=0}^{2q-1} w_i e^{-\pi i_{\rm c} ki/q}
\]
write \(i_{\rm c}=\sqrt{-1}\). Even coefficients vanish. Taking the first cyclic difference gives
\[
        |d_k|\le \frac{1}{q\sin(\pi k/(2q))}=:b_k,\qquad
                      1\le k<2q,\quad k\ {\rm odd}.                \tag{Q5}
\]
Represent \(w_i/A_q\) as a shared mixture with weights \(b_k/A_q\). At frequency \(k\) use the real part of \(e^{\pi i_{\rm c} ki/q}d_k/b_k\). This is a product of two real planar vectors of norm at most one. The first depends only on the row and the second only on the column. Summation proves (Q4). Reversing any original orientations just flips local signs.

Suppose \(p C_\rho\notin\mathcal Q\). By separation there is a real linear functional \(\ell\) with \(\max_{M\in\mathcal Q}|\ell(M)|=1\) and \(p\ell(C_\rho)>1\). By affinity on density matrices there is a Hermitian \(W\) with \(\ell(C_\omega)=\operatorname{tr}(W\omega)\) for every \(\omega\). One can extend the affine functional homogeneously to the positive cone and then linearly to Hermitian matrices. Product inputs belong to \(\mathcal Q\) before loss, so their expectations have absolute value at most one. By (Q4) the absolute expectation on **every** input is at most \(A_q\). This is precisely the operator norm constraint in (Q1). Thus (Q2) is necessary. When (Q2) fails, ordinary realizations of the complete lists can be used independently on each copy before classical processing.

## 3. Constructing an increasing calibration with no Fourier cancellation

Assume \(q\ge2\). Set \(h=\pi/q\), with offset \(\delta=0\) for odd \(q\) and \(\delta=h/2\) for even \(q\). Define
\[
           g_j=\delta+jh,\qquad w_j=\operatorname{sgn}(\cos g_j),
                           \qquad 0\le j<2q.
\]
There are no ties. The cyclic sequence consists of \(q\) positive and \(q\) negative entries in two consecutive runs. The two nonzero first differences have opposite signs and are \(q\) indices apart. Thus their contributions to each odd Fourier coefficient have identical phases. Equality holds in (Q5) at every odd \(k\).

Linearly interpolate the \(w_j\) on this circular grid, obtaining \(H(t)\). This function is even, changes sign on translation by \(\pi\), decreases weakly on \([0,\pi]\), and satisfies \(H(0)=1\). Let \(H_r\) be the circular convolution with the Poisson kernel
\[
           P_r(t)=\frac{1-r^2}{1-2r\cos t+r^2},\qquad 0<r<1,
\]
using normalized angular measure. Set \(K_r=H_r/H_r(0)\). On \(0<t<\pi\) the derivative of \(H_r\) is
\[
 \int_0^\pi H'(s)\big[P_r(t-s)-P_r(t+s)\big]\,\frac{ds}{2\pi}<0 .
\]
The bracket is positive since \(\cos(t-s)-\cos(t+s)=2\sin t\sin s\). The derivative of \(H\) is negative on a set of positive measure and nonpositive elsewhere on that interval. Thus \(H_r(0)>0\) by antiperiodicity. The function \(K_r(t)=f_r(\cos t)\) has an odd strictly increasing calibration on \([-1,1]\) with endpoint values \(\pm1\). It is real analytic even at the endpoints, since its cosine coefficients decay geometrically and the corresponding Chebyshev series converges on a complex ellipse containing the interval.

For a circular function let the hat denote its complex Fourier coefficient. Periodic linear interpolation by triangular functions of base \(2h\) gives
\[
 \widehat H_\ell=e^{-i_{\rm c}\ell\delta}
          \operatorname{sinc}^2(\ell h/2)\,d_{\ell\bmod 2q},\qquad
 \widehat K_{r,\ell}=r^{|\ell|}\widehat H_\ell/H_r(0),              \tag{Q6}
\]
where \(\operatorname{sinc}(z)=\sin(z)/z\) with value one at zero. Indeed one triangular function centered at zero is the convolution of two indicators of \([-h/2,h/2]\) divided by \(h\) in unnormalized measure. Its normalized coefficient is \(\operatorname{sinc}^2(\ell h/2)/(2q)\). Translating and summing yields (Q6).

Let \(d_k(r)\) denote the discrete coefficients of \(K_r(g_j)\). By (Q6) all terms in
\[
          d_k(r)=\sum_{\ell\equiv k\bmod 2q}
                     e^{i_{\rm c}\ell\delta}\widehat K_{r,\ell}
\]
are nonnegative multiples of the same \(d_k\). There is no cancellation. Consequently the full Fourier absolute sum satisfies
\[
 L_r=\sum_{\ell\in\mathbb Z}|\widehat K_{r,\ell}|
       =\sum_{k=0}^{2q-1}|d_k(r)|\le A_q,\qquad
                        L_r\longrightarrow A_q\quad(r\uparrow1).   \tag{Q7}
\]
For the limit, \(H_r\to H\) uniformly by the approximate identity property, also immediate by absolute summability in (Q6). Each discrete coefficient therefore tends to its original value. The first sum in (Q7) equals the absolute sum of the odd positive-frequency cosine coefficients.

## 4. Attaining the bound

Let \(W\) maximize (Q1) at \(B=A_q\). Choose \(r\) close enough to one that
\[
                    p S_{A_q}(\rho)L_r/A_q>1 .
\]
Use the local angular conversion of DIMENSION §7 with \(L=W/A_q\) and \(K=K_r\). Explicitly the probabilities are
\[
         \tfrac14[1+ab\,\operatorname{tr}(L\omega)K_r(\theta-\eta)].
\]
The operator norm bound ensures positivity with arbitrary spectators by the two-term formula there. The calibration \(f_r\) is a single law for the apparatus. For every product input, the absolute contrast is at most \(1/A_q\). Thus its product with \(L_r\) is at most one. The ordinary harmonic simulation in THRESHOLD §3 realizes the **entire** product-input table, including angles off the grid. This also works for separable inputs with spectators as in DIMENSION (D7), using \(1/A_q\) in place of \(\mu\). The scalar preparation, link, local reception and uniform failure branches are unchanged.

Choose \(\theta_i=ih\), \(\eta_j=jh-\delta\) for \(0\le i,j<q\). The matrix \(M_{ij}=K_r(\delta+(i-j)h)\) is diagonalized by the \(q\) orthogonal vectors with entries \(e^{i_{\rm c} k i h}\), for odd \(k=1,3,\ldots,2q-1\). Indeed each product \(K_r(\delta+lh)e^{-i_{\rm c} k l h}\) is periodic in the integer \(l\) modulo \(q\). The corresponding eigenvalues are \(q d_k(r)\). This matrix is normal even for the staggered grids. The delivered matrix \(C\) therefore satisfies
\[
                        \|C\|_*/q=p S_{A_q}(\rho)L_r/A_q>1 .
\]
Use [THRESHOLD](THRESHOLD.md) §5 with the real polar factor \(G=UV^T\) from a real singular value decomposition \(C=U\Sigma V^T\). This replaces the symmetric spectral sign when the grids are staggered. It has operator norm one and \(\sum G_{ij}C_{ij}=\|C\|_*\), exactly the two properties needed in (T4)–(T5). Consequently \(n\) prior pairs and zero interlaboratory communication suffice for success tending to one. Ordinary interactive quantum protocols need linear communication for any fixed positive success. All settings, calibration and contact parameters remain fixed for fixed \(\rho,d,p,q\). For \(q=1\) the criterion can never hold since \(A_1=1\).

## 5. Dependence on dimension and state

By (D2) and the constraint in (Q1), \(S_B(\rho)\le\min(B,2d-1)\). For the maximally entangled state \(\Pi\), use \(W=(2d\Pi-I)\min(1,B/(2d-1))\). This gives equality and proves (Q3). For a prescribed mixed state it is important to keep (Q1). In general \(S_B\) can be smaller than \(\min(B,S)\) with \(S\) from (D9). If \(\rho\) has full rank and \(1<B<S(\rho)\), equality with \(B\) would force \(W=BI\) by \(\operatorname{tr}((BI-W)\rho)=0\), violating the product bound. Such states occur arbitrarily close to a maximally entangled state by adding a small maximally mixed component.

The function \(\csc(\pi x)-1/(\pi x)-1/(\pi(1-x))\) is bounded for \(0<x<1\). Sum it over \(x=k/(2q)\) with odd \(k\). This yields
\[
    A_q=\frac4\pi\sum_{\substack{1\le k<2q\\k\ {\rm odd}}}\frac1k+O(1)
                   =\frac2\pi\log q+O(1).
\]
Solving \(A_q\ge2d-1\) gives the asserted exponential setting cost. More generally at fixed \(p>1/(2d-1)\) the least count for some input has \(\log q=\pi/(2p)+O(1)\), uniformly as \(p\downarrow0\) within this range.

Without monotonicity, a list of \(q\) rows has the universal bound \(C/\sqrt q\in\mathcal Q\) before loss. Take the row vectors to be the standard basis and the column vectors to be the columns divided by \(\sqrt q\). All entries have modulus at most one. Hence \(q>1/p^2\) is necessary for an advantage. The same argument applies to the other side. In particular a count covering every \(p>1/(2d-1)\) must be at least \((2d-1)^2\) per laboratory. The bounded polynomial (D6) attains the matching order \(O(d^2)\). This contrast in setting counts concerns the behavior of a port at varying angles. No lower bound on the running time of a processor follows.
