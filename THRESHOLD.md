# Weak deformations and exact operational thresholds

This note uses the scalar contacts of [AFFINE](AFFINE.md) and the one-way communication benchmark of [PROTOCOL](PROTOCOL.md). At the ideal phase, **any fixed nonzero fraction** of the proposed deformation suffices for a sublinear number of bits at constant worst-case success. We also classify exactly when all the angular statistics of the resulting pairs have an ordinary quantum realization.

## 1. A variable local calibration

For \(0\le\epsilon\le1\) take the elementary calibrated response
\[
     f_\epsilon(u)=(1-\epsilon)u+\epsilon\,\frac{2u}{1+u^2},
         \qquad K_\epsilon(t)=f_\epsilon(\cos t).
\]
This convention uses a subscript for the mixing fraction, distinct from the integer power in PROTOCOL. The value \(+1\) still forces \(u=1\), and the response is odd. The pure conditional calibration and perfect steering therefore give \(K_\epsilon\) by the same uniqueness argument. The affine contact on arbitrary quantum inputs, positive spectator extension and local readout consistency of AFFINE §§1–3 are unchanged, replacing \(K\) throughout by \(K_\epsilon\). The Fourier coefficient absolute sum is now
\[
                    L_\epsilon=1+(\sqrt2-1)\epsilon .               \tag{T1}
\]
Indeed only the first harmonic changes apart from scaling, and its original coefficient is positive. Thus the classical product decomposition for separable inputs in AFFINE §4 still works.

For fresh independent pairs let the actual available correlator be \(vK_\epsilon(\theta-\eta)\), with uniform marginals and \(0\le v\le1\). In AFFINE the visibility \(v\) is the product of the input contrast and the transfer probability on the positive-contrast family. In [DYNAMICS](DYNAMICS.md) include all success probabilities, with failures unconditionally replaced by blanks. All inputs to the communication task arrive later. We first use only angular readout on the delivered pairs. The simulation in §3 extends to the full positive destructive block effects of the enlarged table model. The processor has no access to extra flags or the pre-loss pairs.

## 2. Fixed success for the four settings

For the two settings on each side in PROTOCOL (5), the error bias is
\[
                       \gamma=\frac{v}{\sqrt2}(1+\epsilon/3).
\]
If \(\gamma\le1/\sqrt2\), ordinary quantum pairs simulate all four-setting statistics exactly. Use an ordinary maximally entangled pair with the same axes and replace the signs by independent uniform signs in a fraction \(1-\sqrt2\gamma\) of trials. Thus no separation by classical wirings of independent such devices is possible. If \(\gamma>1/\sqrt2\), one copy suffices for the two-bit separation. The following weaker-noise requirement than PROTOCOL (6) suffices for a scalable separation.

Pad to \(n=2^j\) bits with \(N\le n<2N\). Evaluate a single binary selector tree of \(n-1\) copies, without the majority gates of PROTOCOL §4. Bob knows the address. At each node his address bit selects one of two shared child answers. The selected child bit incurs one fresh XOR error. Conditional on the full history, every new device has the same error distribution. Only the \(j\) errors on the selected path enter the final parity. One bit from Alice thus gives a bit at Bob of bias \(\gamma^j\) for every input and index.

Repeat with independent prior pairs
\[
                  m=\left\lceil 2\log(3)\,\gamma^{-2j}\right\rceil
\]
times. Alice sends the \(m\) shares in one message. Bob takes a local majority. The probability of error, counting ties as errors, is at most \(\exp(-m\gamma^{2j}/2)\le1/3\) by Hoeffding's inequality. The number of independent devices is \(m(n-1)\). Excluding local integer indexing, the number of local Boolean operations is \(O(mn)\). Thus the number of message bits and pairs respectively are
\[
           O(N^{1-\delta}),\qquad O(N^{2-\delta}),\qquad
           \delta=\log_2(2\gamma^2)>0 .                             \tag{T2}
\]
The quantum lower bound for success \(2/3\) is linear even with unlimited prior entanglement and arbitrary computation. For \(v=1\) we have \(\delta=2\log_2(1+\epsilon/3)\), positive for every \(\epsilon>0\).

The ideal link is unnecessary. For example, in DYNAMICS choose the maximal phase and give each of the \(J\) transition slots integrated hazard \(\log(8J/\epsilon)\). The resulting visibility is at least \(1-\epsilon/8\) by the union bound. Then \(v(1+\epsilon/3)\ge1+\epsilon/6\) on \(0<\epsilon\le1\). For fixed \(\epsilon\) this uses fixed rates and times across all task sizes. Even for a known family \(\epsilon=\epsilon_N\downarrow0\) the count is \(o(N)\) message bits if \(\epsilon_N\log N\to\infty\), using the explicit formula for \(m\). The slot time grows as \(O(\log(1/\epsilon_N))\) for fixed positive rates and path length. The permitted visibility error in that varying family shrinks with \(\epsilon_N\).

## 3. All angular settings

For the entire pair table with arbitrary angular readout the exact quantum condition is
\[
                                vL_\epsilon\le1 .                  \tag{T3}
\]
To see sufficiency, write \(K_\epsilon(t)=\sum_{h\ge1} a_h\cos(ht)\) using (A6) and (T1). With probability \(v|a_h|\) share an ordinary quantum Bell pair, use the angles multiplied by \(h\), and reverse one sign if \(a_h<0\). Use uniform independent signs with the leftover probability. This gives the whole table, since both marginals are uniform. The countable mixture is also a normal shared classical flag on a separable quantum space. Truncation has exponentially small tails.

For necessity sample both angles on the \(q\)-th roots of unity and put
\[
           C_{xy}=vK_\epsilon(2\pi(x-y)/q),\quad 0\le x,y<q.
\]
In an ordinary quantum realization a purification and the two families of Hermitian sign contractions give vectors \(u_x,v_y\) of norm at most one with \(C_{xy}=\operatorname{Re}\langle u_x,v_y\rangle\). Use the underlying real Hilbert space. The product bound for Hilbert–Schmidt matrices implies \(\|C\|_*\le q\), where the star denotes the sum of singular values. On the other hand, if \(d_{\pm h}=a_h/2\) and \(d_0=0\), the circulant eigenvalues give
\[
        q^{-1}\|C\|_* = v\sum_{r=0}^{q-1}
                    \left|\sum_{h\equiv r\bmod q}d_h\right|
                    \longrightarrow vL_\epsilon .
\]
For a fixed finite truncation the residues are distinct for all sufficiently large \(q\). Its error is bounded uniformly by the absolute tail sum. This proves (T3). In particular some finite list of angles always witnesses strict failure.

The region \(1/L_\epsilon<v\le1/(1+\epsilon/3)\) is nonempty for every \(\epsilon>0\). The particular four-setting experiment has an ordinary quantum realization there. The unrestricted angular experiment does not.

**An explicit finite list.** For odd \(q\ge3\) we can evaluate the sum exactly. Write \(r=3-2\sqrt2\). Then
\[
   q^{-1}\|C\|_* =
       v\left[1-\epsilon+
          \sqrt2\,\epsilon\,\frac{1-r^q}{1+r^q}\right].            \tag{T3a}
\]
Indeed the first \(q\) positive odd modes \(2j+1\), \(0\le j<q\), occupy all residues. The corresponding negative modes in the same residues have indices \(q-1-j\). They have the same coefficient sign since \(q\) is odd. In the deformed component, increasing the index by \(q\) multiplies a coefficient by \(-r^q\). Thus the grouped coefficients have their initial signs, with a factor \(1/(1+r^q)\) from the geometric tails. The initial absolute sum is \(\sqrt2(1-r^q)\) by (A6). The original cosine adds in phase at the two fundamental residues. This proves (T3a). For \(\xi=vL_\epsilon-1>0\), any odd \(q\ge3\) with \(2\sqrt2\,r^q\le \xi/2\) gives \(q^{-1}\|C\|_*\ge1+\xi/2\). One can always choose \(q=O(1+\log(1/\xi))\).

**The full table measurement class.** The simulation below (T3) also works with all destructive block effects in PROTOCOL §3. Condition on the shared harmonic labels for all pairs. For each label, the angular quantum effects used above reverse sign outcomes under angle translation by \(\pi\), since every frequency is odd. For the independent-sign branch use the effects \(I/2\). On any quantum density operator of a local block, including states entangled across copies, the product angular measurements define a positive normalized table in the enlarged state space. The map from the density operator to this table is linear on subnormalized inputs. Therefore each complete block measurement pulled back by this map is a quantum POVM. One may also append fixed local table states to the map before the measurement.

On joint systems the simulation reproduces every conditional table on unmeasured ports. For fixed outside settings and signs, the outside product quantum effects first give a subnormalized input on the measured block. The pulled-back local effect acts on precisely its table. Consequently the conditional unmeasured quantum state represents the desired contracted table. Destructive block measurements can thus be used successively with classical control. Local permutations and angular relabelings just change the input maps. Averaging over the original labels gives the claimed simulation by linearity for complete protocols. This argument requires the independent delivered pairs and the specified enlarged table operations. In particular it does not address the extra coherent recovery option of [CHOICE](CHOICE.md).

## 4. One-way tasks for the full angular threshold

There is a communication test at **every** violation of (T3), including that intervening region. The additive advantage of the following repeated task can decrease to zero. Its quantitative comparison is at matched bias, separate from the constant-success guarantee (T2).

Choose a finite \(q\) with \(\|C\|_*>q\). In its real orthogonal eigendecomposition replace each eigenvalue by its sign, taking zero at zero, to obtain \(G\). Then \(\|G\|_{\rm op}=1\), \(\sum G_{xy}C_{xy}=\|C\|_*\). Put \(Z=\sum|G_{xy}|\). Draw \(x,y\) with law \(|G_{xy}|/Z\). The goal at Bob is the sign of \(G_{xy}\). Zero entries never occur. Alice sends her sign from a measurement at \(x\). Bob multiplies it by his sign at \(y\). Their mean bias is \(\alpha=\|C\|_*/Z>q/Z\).

Now draw \(j\) independent challenges and ask for the product of the target signs. With \(j\) pairs, Alice sends the product of her \(j\) signs, still one bit. The bias is \(\alpha^j\). The inputs and local work are linear in \(j\) for each fixed \(q\). Equivalently this is an XOR game with its answer delivered at Bob.

For an ordinary quantum protocol with a \(c\)-bit classical message, let \(E_{m|x}\) be Alice's POVM for each input string \(x\). Bob's sign contractions are \(B_{m,y}\). On a purification form the direct-sum vectors
\[
        u_x=\bigoplus_m (E_{m|x}\otimes I)\psi,\qquad
        w_y=\bigoplus_m (I\otimes B_{m,y})\psi .
\]
Their norms are at most \(1\) and \(2^{c/2}\), respectively, by \(E_m^2\le E_m\) and completeness. Their scalar products give the expected outputs. Pairing with \(G^{\otimes j}\) and using its norm one bounds the bias by
\[
                            2^{c/2}(q/Z)^j .
\]
Consequently matching the actual bias requires \(c\ge 2j\log_2(\|C\|_*/q)\). The benchmark again permits unlimited prior ordinary entanglement. The finite challenge law can be replaced, if desired, by a rational coefficient matrix arbitrarily close to \(G\). Keep the strict inequality \(\sum G_{xy}C_{xy}>q\|G\|_{\rm op}\) and include \(\|G\|_{\rm op}\) in the quantum estimate. The law can then have fixed finite denominator. This yields finite tests on both sides of the full angular threshold without claiming constant success for this last family.

## 5. Fixed success at the exact threshold with two local answers

A second task has a constant success requirement at **every** violation of (T3). Here each laboratory must deliver its answers to the referee. The referee uses both answer strings and sends no information back. This change from §4 is essential to the comparison proved below.

Choose \(q,C,G,Z\) as in §4. Write \(\beta=q/Z\), \(\alpha=\|C\|_*/Z>\beta\), and \(\Delta=\alpha-\beta\). Sample \(m\) independent challenges. Give each laboratory its own complete list of questions. They return strings of signs \(A_i,B_i\). Accept if
\[
     \frac1m\sum_{i=1}^m W_i\ \ge\ \tau,\qquad
     W_i=A_i B_i\,\operatorname{sgn}G_{x_i y_i},\qquad
     \tau=(\alpha+\beta)/2 .                                      \tag{T4}
\]
Any fixed rational strictly between \(\alpha,\beta\) can replace the midpoint by adjusting the gaps. The common output cost is \(m\) signs per laboratory. Only the communication **between** laboratories after receiving the questions counts. The referee can evaluate (T4) in linear work at fixed \(q\).

Use \(m\) prior independent pairs, one angular measurement per port and **zero** interlaboratory communication. The \(W_i\) are independent signs of mean \(\alpha\). Hoeffding's inequality gives acceptance at least \(1-\exp(-m\Delta^2/8)\). The number of contacts, storage cells, preparation energy budget and local readouts are \(O(m)\) at fixed parameters and path length.

For an ordinary quantum strategy with no communication, allow arbitrary joint measurements across all questions and all prior entanglement. For each subset \(S\subseteq\{1,\ldots,m\}\),
\[
                   \mathbb E\prod_{i\in S} W_i\le \beta^{|S|}.
\]
Indeed condition on the full questions outside \(S\). They leave the challenge law on \(S\) unchanged. Each laboratory's product of its answer signs in \(S\) is a binary observable for its joint measurement. Apply the tensor matrix estimate of §4 with no message and with one answer at each laboratory. In that case both vectors are contractions applied to a purification. The empty product is one. Expanding the exponential for \(t>0\) with nonnegative coefficients gives
\[
  \mathbb E\exp(t\textstyle\sum_i W_i)
     \le(\cosh t+\beta\sinh t)^m
     \le \exp(m(t\beta+t^2/2)).
\]
The last bound follows by differentiating twice the logarithm of the sign moment generating function. The tilted variance is at most one. Taking \(t=\Delta/2\) gives acceptance at most \(\exp(-m\Delta^2/8)\). No independence of the ordinary strategy's outputs was assumed.

Even **interactive** ordinary quantum communication cannot reach probability \(2/3\) at sublinear cost. Count every signal, with public turn order fixed or determined by the transcript. Pad to the worst-case length. Teleport each transmitted qubit using a prior Bell pair and two classical bits. For \(c\) classical bits and \(d\) qubits this gives a classical transcript of at most \(k=c+2d\) bits. Simulate it without communication by shared independent fair guesses of its successive bits. The sender computes the actual classical outcome while the receiver uses the guess. On a mismatch the laboratories need not detect it. The sender can follow the guessed public history and assign arbitrary actions on locally inconsistent histories. On every correct prefix the local operations reproduce the original branch exactly. Thus the joint probability of acceptance and all correct guesses equals \(2^{-k}\) times the original acceptance probability. The simulated acceptance probability bounds this from above. It follows that
\[
           \Pr_{\rm ordinary}(\text{accept})
                \le 2^{c+2d}e^{-m\Delta^2/8}.                     \tag{T5}
\]
Consequently constant success requires \(c+2d=\Omega(m)\). For the explicit choice (T3a), \(Z\le q\|G\|_{\rm HS}\le q^{3/2}\) gives \(\Delta\ge \xi/(2\sqrt q)\). Sending the full list of Alice's questions suffices with \(O(m)\) ordinary bits, since she can always return positive signs. Below or at (T3), an ordinary pair source reproduces all angle-only experiments by §3. Hence (T3) is the exact boundary for this class of separations using independent pairs, also allowing the enlarged block measurements of §3.

A concrete rational example uses only the angles \(0,2\pi/3,4\pi/3\), with \(\epsilon=1\) and \(v=73/100\). The matrix \(C/v\) has diagonal \(1\) and off-diagonal \(-4/5\). Its eigenvalues are \(-3/5,9/5,9/5\). Thus \(G=I-2\mathbf1\mathbf1^T/3\), \(Z=5\), and \(\beta=3/5\), \(\alpha=1533/2500\). Each diagonal question pair has probability \(1/15\) and each off-diagonal pair has probability \(2/15\). This gives (T4)–(T5) even though the four settings of §2 admit an exact ordinary quantum realization at this visibility.
