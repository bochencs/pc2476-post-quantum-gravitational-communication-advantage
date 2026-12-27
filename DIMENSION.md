# An optimal loss threshold for an affine matter–field contact

## 1. Result and comparison class

How rarely can the gravitational carrier arrive while the devices still separate the theories? This note gives an exact answer for a class of operational models with a fixed dimension \(d\ge2\) at the source. It also gives a construction for each dimension. The four-setting random access protocol in [PROTOCOL](PROTOCOL.md) remains the simpler example of a one-way advantage.

Assume a mass and field of dimensions \(d,d\) are co-located. Their conversion maps each joint density matrix \(\rho\) affinely to a two-port sign table with uniform marginals. Denote its correlation by \(C_\rho(x,y)\) for local settings \(x,y\). For **every product input**, the complete table must admit an ordinary quantum realization with local measurements, even on a perfect link. This condition rules out a superquantum source on unentangled inputs. An independent link succeeds with probability \(p\). Failure gives independent fair signs. Discard all success flags before any task input. The delivered correlation is \(p C_\rho\).

Consider independent copies with arbitrary classical processing of the answers. The input states are fixed in advance. This comparison tests the delivered tables alone, without auxiliary records of the source states or of loss. The ordinary protocol may use unlimited prior entanglement. Then the sharp threshold is
\[
                            p_*=\frac1{2d-1}.                       \tag{D1}
\]

* At \(p\le p_*\) **every** such delivered table has an ordinary quantum realization.
* At \(p>p_*\) a single model for the given \(d\) works for every such \(p\). It uses the gated scalar potential of PROTOCOL §2 and a new local conversion. A two-answer task using \(n\) pairs needs zero communication between laboratories. Ordinary protocols, even interactive and quantum, need \(\Omega(n)\) communication at fixed success. The constants depend on \(p,d\).

The construction also allows positive destructive block measurements on the enlarged port space of PROTOCOL §3. It is consistent with arbitrary quantum spectators. These additional properties will follow directly. The general bound does not assume a quantum realization that preserves arbitrary source extensions.

## 2. The bound for all affine contacts

For a pure input in Schmidt bases write \(|\psi\rangle=\sum_i\lambda_i|ii\rangle\), with \(\lambda_i\ge0\), \(\sum_i\lambda_i^2=1\), and \(R=\sum_i\lambda_i\). Put
\[
    |u\rangle=R^{-1/2}\sum_i \sqrt{\lambda_i}\,e^{i\theta_i}|i\rangle,
        \qquad |w\rangle=R^{-1/2}\sum_i\sqrt{\lambda_i}\,e^{-i\theta_i}|i\rangle
\]
in the two bases. Choose the factors \(e^{i\theta_i}\) independently and uniformly among the cube roots of unity. Averaging kills every term with a nonzero exponent in any phase. Thus
\[
 |\psi\rangle\langle\psi|
    =R^2\,\mathbb E|uw\rangle\langle uw|
          -\sum_{i\ne j}\lambda_i\lambda_j |ij\rangle\langle ij| . \tag{D2}
\]
This is the signed separable decomposition used in pure-state entanglement robustness. The coefficients sum to one. Their absolute sum is \(2R^2-1\le2d-1\) by Cauchy–Schwarz. Convex decomposition gives the same bound for mixed inputs.

By affinity, the correlations satisfy the same signed combination. Indeed moving the negative terms to the left and dividing by the total positive weight gives an equality of convex mixtures. For a negative coefficient use the ordinary quantum realization of that product-input table with one answer sign reversed. The marginals remain uniform. Mix these realizations with the absolute weights multiplied by \(p\), and use independent fair signs for the rest. The weights fit into probability one if \(p(2d-1)\le1\). This proves the general bound, including for all classical wirings of independent delivered copies. It gives no bound of this form on heralded success branches.

## 3. A scalar source and a contact attaining the threshold

Use the same positive Dirichlet scalar lattice energy, local force and switchable terms as in PROTOCOL §2. A path-selective contact shifts the scalar momentum by one unit on that mass path, up to a known field-only shift. Enable coupling only at the interaction site. With a path permutation before and after a pulse, any one path can occupy that site. The sign of a shift can be reversed by applying shifts on the complementary paths and a common field drive. The total lab remains of fixed size at fixed \(d\). These mass controls use no prior matter–field entanglement.

Start with a uniform superposition of \(d\) paths and an independent uniform superposition of \(d\) smooth disjoint momentum packets. Center packet \(l\) at \(4d(l+1)\), with half-width less than \(1/4\), for \(0\le l<d\). On path \(k\) translate by \(k\) units, using \(O(d^2)\) path-selective unit contacts in total. The \(d^2\) centers after translation are distinct. A bounded smooth kinetic phase of the field alone can equal \(e^{2\pi i kl/d}\) on the corresponding bands. To implement it, use smooth plateaus of real phases in \([0,2\pi]\) representing the desired residues. Undo the translations. Applying the inverse discrete Fourier transform on the packet code now prepares
\[
                    |\Phi_d\rangle=d^{-1/2}\sum_{k=0}^{d-1}|kk\rangle.
\]
All operations so far are ordinary quantum operations at the source. The packet translations have size \(O(d)\) and the usual quadratic kinetic energy is \(O(d^2)\). Single-code unitaries are allowed as local controls. Smooth compact packet support gives finite position moments. With the force disabled these field and mass operations stay separate.

Put \(\Pi=|\Phi_d\rangle\langle\Phi_d|\), \(\mu=1/(2d-1)\), and
\[
            L=(1+\mu)\Pi-\mu I,\qquad
            C_\rho(\theta,\eta)=\operatorname{tr}(L\rho) K(\theta-\eta).
                                                                    \tag{D3}
\]
The kernel \(K\) is specified in §4. The contact is a new angular conversion at the source. It depends on the input only through the weight of the matched state. The matched endpoint gives perfect agreement on equal axes, with the conditional single-port calibration of §4. An orthogonal input gives reversed contrast \(-\mu\). These are local physical assumptions. Affinity fixes (D3) from the two calibrations and the dependence on that weight.

For a quantum spectator, set \(R_+=\operatorname{tr}_{AG}[(\Pi\otimes I)\rho]\), \(R_-=\rho_R-R_+\), where \(A,G\) are the two input codes. The output is
\[
                  R_+\otimes B_1 + R_-\otimes B_{-\mu},             \tag{D4}
\]
where \(B_t\) has probabilities \([1+ab\,t K(\theta-\eta)]/4\). As in [AFFINE](AFFINE.md) §3, this gives positivity on all inputs, independence of input decompositions, and correct remote marginals, also with additional table systems. The two sectors in (D4) are hidden. Use local transfer to a blank mass at the destination, with neighboring link steps as in [DYNAMICS](DYNAMICS.md). Its equations work unchanged with (D4) as the conversion and with the packet projection of rank \(d\). For any \(p<1\) and \(J\) slots, choose each integrated hazard to be \(-\log(1-p^{1/J})\). Failed endpoints are reset to uniform responses. The ideal case \(p=1\) uses deterministic contact and transfer as in AFFINE. No communication task input is available until all these operations finish.

For product inputs \(0\le F=\operatorname{tr}\Pi\rho\le1/d\) by Cauchy–Schwarz. Hence the contrast lies between \(-\mu\) and \((1+\mu)/d-\mu=\mu\). By convexity this holds for every separable input. The choice of \(\mu\) balances the two extrema. We verify the required ordinary simulation after deriving the kernel.

## 4. A finite calibration and its exact cost

We need a continuous odd single-port law \(f\) with \(|f(u)|\le1\) for \(-1\le u\le1\), reaching \(+1\) only at \(u=1\). A calibrated port has mean \(f(r\cos(\theta-\alpha))\), with \(r\in[0,1]\). At the matched endpoint, conditioning on an outcome leaves the other port in the closed convex hull of these calibrations. By the perfect agreement argument in AFFINE §2, this fixes \(K(t)=f(\cos t)\). The additional design requirement is
\[
          K(t)=\sum_{\text{odd }h>0} a_h\cos(ht),\qquad
                            \sum_h |a_h|=2d-1 .                    \tag{D5}
\]
Only finitely many harmonics will be needed.

Here is a bounded polynomial calibration of degree \(O(d^2)\). Choose a power of two \(M\) minimal subject to \(M\ge 8(2d-2)^2\). Use the Rudin–Shapiro recursion
\[
   P_1=Q_1=1,\qquad
   P_{2m}(z)=P_m(z)+z^m Q_m(z),\qquad Q_{2m}(z)=P_m(z)-z^m Q_m(z).
\]
The polynomial \(P_M\) has coefficients \(\sigma_j=\pm1\) for \(0\le j<M\). On the unit circle the sum \(|P_M|^2+|Q_M|^2\) is \(2M\) by induction. With \(T_h(\cos t)=\cos(ht)\) define
\[
   f(u)=u+\frac{2d-2}{M}(1-u^2)\sum_{j=0}^{M-1}\sigma_j T_{8j+7}(u).
                                                                    \tag{D6}
\]
The sum at \(u=\cos t\) is the real part of \(e^{7it}P_M(e^{8it})\). Thus \(|f(u)|\le |u|+(1-u^2)/2<1\) when \(|u|<1\), and the endpoints have values \(\pm1\). The polynomial is odd. A term \(\sin^2 t\cos(ht)\) has coefficients \(1/2,-1/4,-1/4\) on \(h,h-2,h+2\). All these triples are disjoint and omit the fundamental frequency. This proves (D5). This particular calibration may be nonmonotone. It is a single fixed function of the local projection, independent of any communication task.

The harmonic mixture in [THRESHOLD](THRESHOLD.md) §3 now gives an ordinary quantum realization for each \(B_t\) with \(|t|\le\mu\). Its odd frequencies support all the positive block measurements on the enlarged table space, by the pullback argument there. Thus (D3) meets the product-input requirement even for the perfect link. The output need not be a mixture of product responses. Ordinary quantum realizability suffices for the benchmark.

In fact take any input separable across \(G:AR\) or \(A:GR\), including a quantum spectator \(R\). Write \(S_R=\operatorname{tr}_{AG}[(L\otimes I)\rho]\). Every positive spectator test leaves an unnormalized separable input, so \(-\mu\rho_R\le S_R\le\mu\rho_R\). The same output (D4) equals
\[
       \tfrac12(\rho_R+S_R/\mu)\otimes B_\mu
        +\tfrac12(\rho_R-S_R/\mu)\otimes B_{-\mu}.                 \tag{D7}
\]
Both terms have ordinary realizations, including the spectator correlations. For unrestricted quantum inputs at \(p\le p_*\), apply (D4) itself after replacing its two tables by \(B_p,B_{-p\mu}\). This also gives an ordinary realization with spectators when the delivery event is independent and hidden.

## 5. Communication separation and finite settings

Use (D3) on the matched state. The delivered correlation is \(pK(\theta-\eta)\). Let \(q>2(8M+1)\) be an integer. Uniformly spaced angular grids of size \(q\) have no aliasing among the signed nonzero frequencies of (D6). For their correlation matrix \(C\),
\[
                              \|C\|_*/q=p(2d-1).                 \tag{D8}
\]
Here \(\|\cdot\|_*\) denotes the sum of singular values. This follows by diagonalizing the circulant matrix, exactly as in THRESHOLD §3. The largest positive frequency in (D6) is \(8M+1\). Thus \(q=O(d^2)\) suffices throughout the open range \(p>p_*\).

Take the task, input distribution and midpoint acceptance rule (T4) of THRESHOLD §5 with this \(C\). Writing \(G=\operatorname{sgn}(C)\) by spectral calculus and \(Z=\sum|G_{xy}|\), its bias gap is
\[
       \Delta=\frac{q[p(2d-1)-1]}{Z}
                 \ge\frac{p(2d-1)-1}{\sqrt q}>0.
\]
As proved there, independent pair measurements achieve success at least \(1-e^{-n\Delta^2/8}\) with no communication. With \(c\) ordinary bits and \(b\) qubits exchanged between laboratories, success is at most \(2^{c+2b}e^{-n\Delta^2/8}\). This holds even with arbitrary entanglement, interactive messages and joint measurements. The sign products in the proof of (T5) only use the finite matrix \(C\) and the strict inequality in (D8). A fixed rational approximation to the coefficient matrix retaining the gap is also sufficient. For fixed \(p,d\) the total cost of the prescribed model in preparation cycles, storage, controls and measurements is linear in \(n\). The only comparison of computational resources claimed here concerns interlaboratory communication.

## 6. A monotone alternative

The same sharp threshold can be attained with a smooth, strictly increasing calibration on \([-1,1]\) if the polynomial degree bound is unnecessary. Use the normalized intensity powers \(f_k\) of PROTOCOL (3) and set \(K_k(t)=f_k(\cos t)\). Each has only odd cosine modes. The coefficients are absolutely summable by two integrations by parts. As \(k\to\infty\) these functions converge pointwise away from \(\cos t=0\) to \(\operatorname{sgn}(\cos t)\). For any fixed odd \(h\), the cosine coefficient consequently converges to \(4\sin(h\pi/2)/(\pi h)\) by dominated convergence. The sum \(L_k\) of the absolute cosine coefficients therefore tends to infinity by taking any fixed sufficiently long initial list. Choose a finite integer \(k\) with \(L_k>2d-1\), and put
\[
          f=(1-\epsilon) f_1+\epsilon f_k,\qquad
             \epsilon=(2d-2)/(L_k-1).
\]
The fundamental coefficient of \(K_k\) is positive by its integral against \(\cos t\). Thus the mixed law has absolute coefficient sum \(2d-1\) exactly. Strict monotonicity follows from monotonicity of \(f_k\) and the positive linear part. The no-alias identity (D8) becomes a limit as \(q\to\infty\). Absolute summability proves the limit as in THRESHOLD §3. A finite grid therefore still suffices for every strict \(p>p_*\).

## 7. The exact threshold for an individual mixed state

The dimension bound has a state-specific version. For the actual input \(\rho\) at conversion define
\[
 S(\rho)=\min\left\{\sum_j |c_j|:\ \rho=\sum_j c_j\tau_j,\quad
      c_j\in\mathbb R,\quad \tau_j\text{ a pure product state}\right\}.
                                                                    \tag{D9}
\]
Equivalently \(S=1+2R_{\rm sep}\), where the standard robustness \(R_{\rm sep}\) is the least \(t\ge0\) with \((\rho+t\sigma)/(1+t)\) separable for some separable \(\sigma\). Indeed the negative coefficients sum in absolute value to \(t\) and the positive coefficients to \(1+t\). Thus \(S=1\) exactly for separable states.

Within the comparison class of §1 the sharp retention threshold for this state is
\[
                              p_*(\rho)=1/S(\rho).                 \tag{D10}
\]
The lower limit on usable retention follows by the signed simulation of §2 with (D9). For the converse one may choose the conversion for the intended input. It must be a single fixed positive affine law for *all* inputs, independent of any decomposition or message.

To prove existence, work in the finite-dimensional real space of Hermitian matrices. Pure product projectors span it since local rank-one projectors span each Hermitian factor. Their convex hull with their negatives is a centrally symmetric compact convex body containing zero in its interior. Its gauge is (D9), with a minimum attained by compactness and finite convex representation. A supporting functional at \(\rho/S(\rho)\) gives a Hermitian \(W\) satisfying
\[
       |\operatorname{tr}(W\tau)|\le1\ \text{for every product state},
                   \qquad \operatorname{tr}(W\rho)=S(\rho).       \tag{D11}
\]
By (D2), \(\|W\|_{\rm op}\le 2d-1\), since both signs of every pure-state expectation obey this bound.

Keep exactly (D6) and take the contrast observable in (D3) to be \(L=W/(2d-1)\). This extension permits a contact-specific observable in place of the matched-weight dependence in §3. It is an additional calibration freedom. On an arbitrary input \(\omega_{AGR}\), let \(S_R=\operatorname{tr}_{AG}[(L\otimes I)\omega_{AGR}]\). The output
\[
        \tfrac12(\omega_R+S_R)\otimes B_1+
        \tfrac12(\omega_R-S_R)\otimes B_{-1}
\]
is positive because \(-I\le L\le I\). It is affine and preserves all remote marginals. The hidden two weights are those of the local binary effects \((I\pm L)/2\). No separate access to that label is supplied. Every separable input still satisfies (D7), with the same spectator qualification, by (D11). The intended input after delivery gives \(\|C\|_*/q=pS(\rho)\) on the fixed grid of §5. Hence every strict violation of (D10) yields the same fixed-success communication separation. At \(p=1\) every entangled state can be used by some such converter. This statement allows the choice of \(W\) to depend on the intended state. It makes no claim that ordinary entangled states alone exceed any ordinary quantum bound.

For pure states (D2) is optimal without a general witness search. In Schmidt bases take \(W=2d\Pi-I\), which obeys the product bound by Cauchy–Schwarz. Its expectation is \(2(\sum_i\lambda_i)^2-1\). In particular (D3) already realizes the optimum in those bases. The maximally entangled case gives (D1).

Finally, a specified input can be prepared without supplying it as a free shared resource. In §3 the kinetic plateaus may implement arbitrary phases on the \(d^2\) path-packet labels. Conjugating such a diagonal unitary by a single local basis change implements any two-level unitary between labels in the same row or column. To see this, diagonalize the desired two-level operator and apply its eigenvalue phases only on the chosen row or column. The basis change cancels on all others. These pairs form a connected graph, so their swaps route any two labels to a common row or column. Ordinary two-level elimination then constructs any required joint unitary. Apply it to a product input for each desired pure preparation and randomize classically for a mixed state. Each nonlocal operation in the path-packet factorization uses the mass–potential pulses at one site. The cost is finite and independent of the communication instance size for fixed \(d\) and fixed input. This preparation and the choice of local converter end before the questions arrive. All bounds in (D10) concern the state **after** preparation, exactly at entry into the converter.

## 8. Optional ordinary recovery on the same ports

One may retain the incompatible readout choice of [CHOICE](CHOICE.md) without changing (D10) for a fixed input. Use its operator-valued port families with \(d\)-dimensional ordinary systems. At the source use (C3) with \(L=W/(2d-1)\) and the kernel of §4. Thus the ordinary pair is exactly the original quantum input. Each angular sign taken alone is uniform and leaves the opposite ordinary qudit and the spectator in their ordinary marginal. Two angles give the operator-valued version of (D3). The partial trace identities and positivity follow as in CHOICE §§2–3 since \(-I\le L\le I\). No physical measurement of the contrast takes place before the choice. The rank-one Choi argument of CHOICE §5 excludes prior extraction of a nonconstant contrast while preserving ordinary recovery on every input.

**Simulation for separable inputs at perfect delivery.** It suffices first to take \(\sigma_{AR}\otimes\tau_G\). Write \(L_\tau=\operatorname{tr}_G[(I\otimes\tau)L]\), so \(\|L_\tau\|_{\rm op}\le\mu\) by (D11). Draw \(h\) with probability \(\mu|a_h|\) from (D5) and share one auxiliary ordinary Bell pair. Its qubit observables \(M_h(\theta),N_h(\eta)\) are the equatorial tests in the reflected convention at angles \(h\theta,h\eta\). They have zero means and correlation \(\cos(h(\theta-\eta))\). Each ordinary recovery just returns the original local qudit and forgets the auxiliary half. Use the local angular sign observables
\[
           \operatorname{sgn}(a_h)(L_\tau/\mu)\otimes M_h(\theta)
                 \quad\text{and}\quad I_G\otimes N_h(\eta).
\]
They are contractions. Mixed choices give the correct uniform sign independent of the retained systems. With both angular choices the correlation operator after averaging is \(K(\theta-\eta)\operatorname{tr}_A[(L_\tau\otimes I_R)\sigma_{AR}]\), as required. These local maps into the port families are positive with all quantum spectators, since each choice is a local quantum operation. Thus they also simulate arbitrary block effects by the POVM pullback in CHOICE §4. Convexity and closure give the same for the separable cuts in §4 above. This simulation uses ordinary prior entanglement, already granted to the benchmark. It does not require the stronger shared-randomness-only estimate in CHOICE.

**Loss with no flag and a fixed input.** Move the complete field port to the receiving mass on success. On failure discard the field port and prepare a blank with ordinary state \(\omega_B\) and uniform angular sign. For a fixed source \(\rho\) without external reference the delivered ordinary pair is therefore
\[
                      \widetilde\rho=p\rho+(1-p)\rho_A\otimes\omega_B .
\]
Either lone angular sign remains independent of the ordinary marginal at the other end. The two-angle correlation is \(p\operatorname{tr}(L\rho)K\). If \(pS(\rho)\le1\), share \(\widetilde\rho\) together with an independent harmonic quantum simulation of the angular pair, possible by \(|\operatorname{tr}(W\rho)|\le S(\rho)\). Ordinary recovery uses the first resource, and angular readout uses the second. A local choice consumes both local parts. This gives the entire port family including mixed choices. The same construction applies to any affine contact with this ordinary and mixed behavior, using the §2 simulation of the angular table whenever the product-input simulations respect the angular reversal and continuity on all auxiliary states. In particular these conditions hold for the odd harmonic construction here. Above threshold, the two angular choices already suffice by §5 and (D11). The fixed-input simulation does not assert a single ordinary channel reproducing the converter on all unknown input states.
