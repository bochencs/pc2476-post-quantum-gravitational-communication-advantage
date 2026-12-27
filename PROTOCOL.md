# One-bit random access through a scalar gravitational carrier

## 1. Result and physical assumptions

PC-002476 asks for an operational separation in a specified extension of quantum theory. The motivating review, arXiv:2410.07262, asks whether the gravitationally induced entanglement experiment could help information processing in a post-quantum scenario. We give an existence result for a **hypothetical gated model**. The task is one-way communication complexity. No improvement in total running time is asserted.

Two mass probes have separate local contacts with a propagating mode of a scalar gravitational potential. After the last contact the field is inaccessible. Only then does Alice receive a string of \(N\) bits and Bob a position in that string. They must output the indexed bit at Bob. For each \(N\), one classical bit from Alice suffices for success at least \(2/3\) on **every input**. The protocol uses \(O(N^{\log_{16}48})\) fresh probe pairs. All per-pair parameters can be independent of \(N\), with a nonzero tolerance in the observed correlations. Any ordinary one-way quantum protocol with arbitrary prior entanglement requires at least
\[
 N(1-h_2(1/3))
\]
classical message bits, or half that many qubits. Here \(h_2\) denotes binary entropy in bits. The two-bit instance already separates the theories with a single pair.

The assumptions responsible for the separation are explicit.

* There is a protected scalar-field mode and ideal local control of force pulses, kinetic phases and rotations. Transport is by nearest-neighbor steps.
* The mass and mode ports support a modified interference law in a restricted sector. The integer \(k=1\) gives the ordinary quantum statistics of these experiments. We take \(k=2\). This changes the state space as well as the calibrated probabilities. Probabilities of classical mixtures always mix linearly.
* The available two-port operations in this sector are a preparation on fresh systems and a local state exchange. The pulse sequences below specify these devices. Their interior stages cannot be interrupted or used as arbitrary gates on externally supplied systems. Ideal storage, independent repetitions and noiseless classical controls are allowed.

In particular the theory does not permit taking an unknown quantum density operator, choosing a decomposition and applying a nonlinear pure-state rule to that decomposition. Nor do we assume that arbitrary interactions in a relativistic quantum field theory admit this deformation. We give a positive, composable operational model with a Newton-type scalar static sector. The existence of these devices in nature and the recovery of full general relativity are open.

## 2. Local contact and transport

Use \(\hbar=1\). As in [the earlier scalar model for this problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/6662), use a finite spatial lattice with a scalar gravitational potential \(Q_i\), conjugate \(P_i\), local mass coupling and a positive Dirichlet lattice Laplacian \(K\). The static energy
\[
              \tfrac12 Q^T K Q+\sum_i m_i Q_i
\]
has minimum \(-m^TK^{-1}m/2\). The Dirichlet Green function is positive between connected sites, by the discrete maximum principle. The cross energy is attractive. The static calculation identifies the scalar model. During the experiment one can switch off other terms and use only local controls and transports. No instantaneous interaction via \(K^{-1}\) is available. In each laboratory a mass can occupy two paths with different couplings at one cell. Subtract the known common force by a field drive. The differential force is proportional to \(Z_M Q\), with \(Z_M\) taking values \(z=\pm1\) on the two paths. Interchanging paths reverses it.

Here is a finite-energy implementation of a controlled phase in the amplitude description of a closed pulse. Encode a field bit \(s=\pm1\) in translates of one normalized smooth wave packet supported in \((-\epsilon,\epsilon)\) in momentum, centered at \(sd\). Take \(d=3,\ g=1,\ 0<\epsilon<1/4\) in fixed units. Translate momentum by \(gz\) with \(\exp(i g Z_M Q)\). All four translated supports are disjoint. Take an even smooth bounded real function \(F(P)\) equal to \(+1\) on the two bands near \(\pm4\) and \(-1\) on those near \(\pm2\). Apply a field-only kinetic phase \(\exp(-i\phi F(P))\) and undo the translation. A constant added to the kinetic generator would change only an overall phase. On the two path and two packet amplitudes the net action is exactly
\[
                    U(\phi)=\exp(-i\phi Z_M Z_G),                 \tag{1}
\]
where \(Z_G\) acts by \(s\). Without the differential force the translation is absent and the field-only phase cannot entangle. One may take \(F=0\) near \(\pm3\). Packet rotations are local controls on the span of the two smooth states, extended as the identity on its orthogonal complement. The spatial ports and packets have fixed scales.

Only the following sealed devices use (1).

**Preparation in Alice's cell.** Start the mass and field in the positive \(X\) amplitudes. Apply (1), then Hadamards on both and a phase \(i\) on the second coordinate of the mass. The resulting normalized amplitudes are
\[
                    \cos\phi\,|00\rangle+\sin\phi\,|11\rangle ,
                  \qquad 0\le\phi\le\pi/4 .                       \tag{2}
\]
Here and below the ordered basis is the \(Z\) basis. Both participants in this interaction are in one cell. The operational rule assigning a state to (2) is given in §3.

**Transport and reception.** Transfer the occupied mode by successive neighbor exchanges along a fixed finite path. This takes positive time per step. At Bob's cell exchange the mode and a blank mass bit. In the amplitude circuit a local rotation of each bit conjugates \(ZZ\) to \(XX\) or \(YY\). These products commute, and
\[
 e^{-i(\pi/4)(XX+YY+ZZ)}=e^{-i\pi/4}\,\mathrm{SWAP}.
\]
This follows from \(XX+YY+ZZ=2\,\mathrm{SWAP}-I\). Thus three contacts (1) suffice using the same mass force. The operational exchange transports the entire local state, including correlations with spectators, by relabeling. It is a permutation on the identical port types in §3. An imperfect receiver can randomly pass the state with probability \(\lambda\) and otherwise replace it by the uniform state. With the mass force absent at Bob the blank stays independent. No mode readout is available in the protocol.

These are local mass–field interactions. There is no mass–mass gate. At \(k=1\) all internal amplitude operations and their endpoint statistics have the indicated ordinary quantum realization. For \(k=2\) the preparation rule and the state exchange are physical postulates at the ports. The internal matrices in the closed pulses specify amplitude calculations, with no claim of a universal reversible gate calculus for arbitrary post-quantum states.

## 3. The probabilistic theory

Write
\[
 f_k(u)=\frac{(1+u)^k-(1-u)^k}{(1+u)^k+(1-u)^k},\quad -1\le u\le1,
 \qquad f_1(u)=u,\quad f_2(u)=\frac{2u}{1+u^2}.
\]
A binary detector at angle \(\theta\) has signs \(a=\pm1\). A calibrated single-port preparation with equatorial projection \(r(\cos\alpha,\sin\alpha)\), \(0\le r\le1\), has response
\[
 h(\theta)=\mathbb E[a|\theta]=f_k(r\cos(\theta-\alpha)).
 \tag{3}
\]
For pure equatorial inputs this amounts to weighting the two intensities \(\cos^2((\theta-\alpha)/2)\) and \(\sin^2((\theta-\alpha)/2)\) by their \(k\)-th powers and renormalizing. For a general calibrated pure input \(r\) is the length of its equatorial projection. These are calibration rules for elementary preparations. The operational state is the entire response function. Equal responses are indistinguishable. Convex randomization mixes the functions.

Apply the same intensity law to the **local preparation** (2). Take equatorial tests \(X\cos\theta+Y\sin\theta\) on the first bit and \(X\cos\eta-Y\sin\eta\) on the second, using a reflected angular convention. The four amplitude intensities computed from (2) are
\[
                 I_{ab}=\tfrac14(1+ab\,v\cos(\theta-\eta)),
                       \qquad v=\sin(2\phi).
\]
Assigning weights \(I_{ab}^k/\sum_{a',b'}I_{a'b'}^k\) defines the emitted two-port response
\[
 p_{ab}(\theta,\eta)=\tfrac14\left(1+ab\,f_k(v\cos(\theta-\eta))\right).
 \tag{4}
\]
This specifies the state for **all** angles before either setting is chosen. The two equal pairs of intensities are essential. Both marginals are uniform for any settings, even at partial contact. Conditional on one axis outcome, the other state has response (3) with a possible sign reversal. It is therefore an allowed single-port state. At the receiver multiply the correlator by \(\lambda\). Both marginals remain uniform. At zero source coupling the joint state is a product. All mixtures of preparations use the convex combination of (4). There is no prescription for taking powers of probabilities in an arbitrary ensemble or after local filtering.

The ideal correlation in (4) has another derivation. In the closed convex hull of (3), there is only one response that is \(+1\) at \(\theta\). It has \(r=1,\alpha=\theta\). This follows because \(f_k(u)=1\) only at \(u=1\), and any state in this hull is a barycenter over the compact parameter disk. The negative extreme is its opposite. Assume the unbiased outputs and the perfect equal-angle correlation of (2) at \(\phi=\pi/4\), which the intensity law preserves. In any nonsignalling realization on this calibrated state space with valid conditional states, conditioning on a \(+\) outcome at \(\theta\) forces exactly the unique response just identified at the other port. The same holds for a \(-\) outcome. This forces (4) for every pair of axes. Thus at the operating point the cross-angle statistics already follow from the single-port deformation and the perfect steering calibration. In this smaller state space take the actual angular tests, their randomizations, their coarse grainings and classical controls as the available measurements.

### Consistency even with an enlarged measurement class

We also give a version at \(k=2\) allowing **all** positive local effects, to check that no hidden choice of measurement can signal. Enlarge the normalized single-port state space to all continuous responses of supremum norm at most one satisfying \(h(\theta+\pi)=-h(\theta)\). Keep (4) for the source. The uniqueness argument in the preceding paragraph was for the smaller space only.

For any finite set of ports use continuous normalized nonsignalling tables, with angle translation by \(\pi\) reversing the corresponding outcome. Positivity means that every probability is nonnegative. Allow subnormalized tables and their linear span. This is a maximal nonsignalling state space for the binary tests. All positive linear effects bounded by the normalization, including effects on a laboratory's full block, are consistent. Here is a direct proof.

Record any table by its all-plus function \(H\) on a product of circles. Other probabilities are translates by \(\pi\) in selected coordinates. The span is an ordered subspace of continuous functions, with pointwise order and containing the constant functions. A positive linear functional \(\ell\) on it has norm \(\ell(1)\) in the supremum norm. Hahn–Banach extends it with the same norm and the same value on the constant one. The extension is positive, as is seen by testing \(1-F\) for \(0\le F\le1\). Hence \(\ell\) acts by a finite positive measure on angle tuples. This applies to each effect separately. On a joint state, contracting that block with the effect gives a continuous nonnegative table for the remaining ports. All their nonsignalling and outcome-reversal identities survive integration. The result is independent of the chosen extension since every slice at fixed outside outcomes and angles belongs to the block span. Summing a complete local measurement contracts with the normalization and gives precisely the unchanged outside marginal. This proof handles arbitrary Bob effects, including joint effects on his copies. It also covers measurable outcome tests by applying the argument to events.

The physical operations used here are preparations on fresh ports, transport and permutations, local relabelings of axes, destructive measurements, discards, and classical control with local memory. Each preserves positive tables with arbitrary spectators. Preparations append an independent table, optionally after discarding the replaced ports. No effect can condition the remote marginal when the outcome is forgotten. A realized branch of an adaptive protocol contracts the original table with its successive effects, and summing the branches preserves normalization by induction. This includes the wirings in §4 even when the two laboratories use different physical readout times.

Include all ordinary quantum systems and instruments as a separate sector with arbitrary classical control in either direction. Mixed-sector states can be convex combinations of products of a global quantum state and a global table, with shared classical flags. On such states the sector operations and classical conditioning are well defined by linearity on the joint statistics. No coherent conversion from an arbitrary quantum state into a deformed port is supplied. At \(k=1\) the calibrated preparation and test sector embeds directly in quantum theory. At \(k=2\) the extension preserves ordinary quantum experiments but adds the specified force devices. The extra one-port preparations of the enlarged version can be made locally. Entangled table preparations are available to the processor only through §2. In either version, if all contacts give separable outputs, such resources can be simulated by shared randomness and local computations. With ordinary quantum ancillas they are then covered by the quantum bound below.

## 4. One-bit protocol and a scalable family

Use \(\phi=\pi/4,\lambda=1\) first. Give the two laboratories private bits \(x,y\). They choose \(\theta_x=x\pi/2,\eta_y=(-1)^y\pi/4\). Write their output signs as \((-1)^a,(-1)^b\) for bits \(a,b\). Equation (4) implies
\[
 a\oplus b=xy\oplus E,\qquad
 \mathbb E[(-1)^E\mid x,y]=\gamma=f_2(1/\sqrt2)=2\sqrt2/3 .        \tag{5}
\]
In fact \(a\) and \(b\) are each uniform. The error-bit distribution is independent of the inputs. With independent fresh copies it stays independent of all earlier outcomes even when inputs are computed adaptively. This follows by conditioning on the entire earlier history. For imperfect devices the same proof works with the common bias \(\lambda f_2(v/\sqrt2)\). More generally, one can symmetrize an input-dependent binary error law. Use fresh shared fair masks \(r,s\), input \(x\oplus r,y\oplus s\) and add \(sx\oplus rs\) and \(ry\) to the two outputs, respectively. The resulting bias is the average original bias independently of \(x,y\).

The CHSH combination is \(4\gamma>2\sqrt2\). In particular the mass output is entangled in the operational sense. A mixture of product states would have CHSH value at most two, by optimizing two local numbers in \([-1,1]\) on either side. At \(k=1\), the identical contacts yield \(2\sqrt2\). Turning off either contact gives no correlation.

**One pair.** Alice receives \(X_0,X_1\), Bob receives \(y\). Use (5) at \(x=X_0\oplus X_1\). Alice sends \(X_0\oplus a\). Bob adds \(b\), giving \(X_y\oplus E\). Success is \((1+\gamma)/2\) on every input. With arbitrary shared quantum entanglement and one classical bit the optimal average for uniform inputs is at most \((1+1/\sqrt2)/2\). Indeed let \(A_X\) be the difference of Alice's two message effects and \(B_{m,y}\) Bob's sign observable on message \(m\). They are Hermitian contractions. The message-independent term averages to zero in the bias, leaving
\[
 \frac18\sum_{X,y}(-1)^{X_y}
      \langle A_X\otimes B_y\rangle,\qquad B_y=(B_{0,y}-B_{1,y})/2 .
\]
On a purification the two Bob vectors \(b_y=B_y|\psi\rangle\) have norms at most one. Cauchy–Schwarz bounds the display by
\((\|b_0+b_1\|+\|b_0-b_1\|)/4\le1/\sqrt2\).
The \(k=1\) protocol attains this bound.

**Error control.** A shared bit \(c\) means \(c=c_A\oplus c_B\), with one share at each laboratory. XOR operations are local. If Bob knows \(y\), the shared selector of \(c,d\) is \(c\oplus y(c\oplus d)\). The term \(y(c_B\oplus d_B)\) is local to Bob, and (5) handles \(y(c_A\oplus d_A)\) with one error bit. Thus the output equals the selected bit with a fresh XOR error. Similarly a product of two shared bits needs two copies of (5) for the cross terms and local products for the other terms. A majority of three shared bits is
\[
                    c\oplus(c\oplus d)(c\oplus e).
\]
It incurs just the two product errors. No message has been sent.

Pad the string with zeros to \(16^j\), where \(j=\lceil\log_{16} N\rceil\). A length-one string starts with the share at Alice and zero at Bob. For each next level, split into 16 blocks and compute shared candidate answers for all 16 blocks at the lower index digits. Use a four-level binary selector tree with Bob's current four index bits to choose the right block. Repeat this entire construction independently three times, then take the shared majority. For fixed data and index, the selected path contains four independent new errors. Only the selected lower answer contributes to the output bit of this tree. Thus if \(b\) is the common bias for the lower answer, each candidate has bias \(\gamma^4 b\). The candidates have independent errors. Majority on three such answers has bias \((3\gamma^4 b-\gamma^{12}b^3)/2\) before the two fresh errors. Hence
\[
 b_0=1,\qquad b_{j+1}=\frac{3\gamma^6 b_j-\gamma^{14}b_j^3}{2}.
 \tag{6}
\]
This map increases in \(b\in[0,1]\). At \(b=1/3\) it is at least \(1/3\) whenever \(\gamma\ge47/50\). Indeed \(3\gamma^6-\gamma^{14}/9\) increases on that interval and exceeds 2 at its left endpoint. Thus every level succeeds with probability at least \(2/3\). Alice sends her final share as the sole message and Bob reconstructs the result.

If \(C_j\) counts pairs, then \(C_0=0\) and
\[
         C_{j+1}=3(16 C_j+15)+2=48C_j+47,
 \qquad C_j=48^j-1 .
\]
The total number of local binary operations is of the same order. There are \(O(\log N)\) sequential layers given parallel access to independent devices and address bits. Serial evaluation also has polynomial cost. One can use a fixed finite lattice path repeatedly, storing the delivered mass ports, or independent parallel copies. All transmissions of the scalar mode finish **before** the inputs arrive. There are a constant number of force pulses, smooth packet controls and neighbor steps per pair. Packet preparation energy and energy scales of the applied controls can be fixed independently of \(N\). The tolerance \(2\sqrt2/3-47/50>0\) concerns the effective bias of independently prepared and operated devices. Fixed memory lifetimes or a fault model with correlated errors would require separate analysis.

## 5. Quantum comparison and scope

Let \(X\) be uniformly random with independent bits. Suppose a quantum protocol achieves the stated worst-case success. Bob's pre-message quantum system \(B\) is independent of \(X\) by no signalling. For a classical message \(M\) of \(c\) bits, \(I(X;BM)=I(X;M|B)\le c\), since \(H(M|XB)\ge0\) and \(H(M|B)\le c\). For \(c\) qubits the analogous bound is \(2c\), by the two entropy bounds for a system of dimension \(2^c\). These inequalities hold with arbitrary prior entanglement. One can use finite-dimensional approximations of the prior state if needed, since the number of inputs is finite and all outcome probabilities are trace-norm continuous. With no communication from Bob his index-dependent operations can be delayed until receipt of \(M\). Data processing for each possible index and the binary error bound give \(H(X_i|BM)\le h_2(1/3)\). The chain rule and strong subadditivity imply
\[
 I(X;BM)\ \ge\ \sum_i I(X_i;BM)
        \ \ge\ N(1-h_2(1/3)).
\]
This proves the claim even with unlimited quantum computation, storage, contacts and prior entanglement. Without the final bit the deformed devices also leave Bob entirely ignorant of \(X\).

The communication ingredients are familiar. The two-bit selector is the random-access task of information causality (Pawłowski et al., arXiv:0905.2292). The noisy distributed majority uses the principle of Brassard et al., *Limit on Nonlocality in Any World in Which Communication Complexity Is Not Trivial*, arXiv:quant-ph/0508042. The derivation here specifies the available response law, a fixed four-level grouping and the total number of **physical pair preparations**. The lower bound is the usual random-access entropy argument. We make no priority claim about the communication primitives.

The earlier [#6662](https://github.com/OpenRSI-Foundation/physics-commons/issues/6662) and its [discussion](https://github.com/OpenRSI-Foundation/physics-commons/issues/6662) explicitly note that a single probe suffices for its mean-field oracle test. That discussion also cites Fox, Karamchedu and Mygdalas, arXiv:2606.14806, for gravitational mean-field state discrimination. We use the earlier gated scalar setting, with different controls and a different post-quantum law. Here the random inputs are entirely classical, independent of the preparations, and chosen after the field has left. Every individual local detector has an input-independent uniform marginal on the resource state. Removing the entangling output or replacing it by any mixture of product states eliminates the advantage even with arbitrary prior ordinary entanglement.

The model answers the specified-theory existence question only. The extra interference law is testable through single-port calibration and the two-port correlations. It is not implied by the Newtonian static limit, local propagation, or the mere observation of gravitationally induced entanglement. No general claim about actual gravity, post-quantum devices constrained by additional axioms, or time complexity follows.
