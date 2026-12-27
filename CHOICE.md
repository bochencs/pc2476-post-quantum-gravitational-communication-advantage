# An optional stronger model with an undisturbed ordinary readout

## 1. Purpose

The contact in [AFFINE](AFFINE.md) admits a hidden Bell test followed by table preparation. A different model can rule out that explanation experimentally. At each output allow a **choice** of recovering the ordinary qubit or using the angular detector. These operations consume the same port. Recovering both ordinary qubits gives back the entire two-qubit input, with any spectator correlations intact. Choosing both angular detectors still gives the full communication advantage on the intended source state. Any separable mass–field input gives classically simulable correlations as specified below.

This extension uses a slightly different calibration at low contrast. We specify the change because it permits a second test against simulations with separate quantum instruments and prior classical-interface boxes. Neither the change nor the existence of incompatible readouts follows from scalar gravity alone.

Keep the local scalar mass force, packet code, input restrictions, nearest-neighbor transport, and local state-transfer assumption of [PROTOCOL](PROTOCOL.md) §§1–2. A fresh mass–mode contact prepares the amplitudes (2) there. The new conversion acts while both systems are still in one cell. Its output consists of two identical types of port, one on the mass, the other on the mobile field mode. The receiving switch relabels the **whole** incoming port as a blank mass's state. At the resource level this is a state transfer, with no copy left on the carrier. No other quantum–field interface or supply of correlated non-quantum tables is allowed. The assignments below define this model directly. It need not be combined with the irreversible transition in DYNAMICS.

## 2. State space and measurement consistency

For a finite set of output ports and a quantum spectator \(R\), keep the following family of states. For every subset \(J\) of ports record a continuous table
\[
    H_J(a_J|\theta_J)
\]
of positive trace-class operators on \(R\) and all qubits **outside** \(J\). The signs \(a_i=\pm1\) correspond to the angular choice on \(J\). An angle increase by \(\pi\) reverses its sign. \(H_\emptyset\) is a density operator. Require
\[
        \sum_{a_i} H_J(a_J|\theta_J)
           =\operatorname{tr}_i H_{J\setminus\{i\}}
               (a_{J\setminus\{i\}}|\theta_{J\setminus\{i\}})
                              \qquad(i\in J).                      \tag{C1}
\]
Subnormalized families are also allowed. These constraints are linear and the positive cone is convex.

Recovering an ordinary qubit just keeps the entries with that index outside \(J\), retaining the qubit as an ordinary system. An angular test fixes its sign and angle in the entries containing its index. Equation (C1) makes the two choices identical when their outputs are discarded. Ordinary quantum instruments on recovered systems and spectators act on each remaining operator entry. Each choice preserves positivity and (C1), as do appending independent preparations, permuting ports and discarding. Arbitrary sequences with classical control and destructive readout are consistent.

The model can also admit all positive block effects on a laboratory's ports, bounded by normalization. For fixed outside settings, outcomes and a positive quantum test on the remaining ordinary systems, the input to such an effect is a subnormalized local family. Its value is nonnegative. As a function of the outside quantum test it is linear and bounded above, on positive tests, by the unconditioned outside marginal. It is therefore normal and represented by a positive trace-class operator. Indeed on increasing sequences convergence follows from domination by the trace-class marginal. Equivalently test first against rank-one projectors and sum over a basis. The resulting outside family obeys (C1) by linearity, is continuous in the settings by boundedness, and sums over a complete measurement to the untouched outside marginal. For this continuity, a local block has finite qubit dimension and finitely many subsets. Use the maximum of the uniform trace norms on its entries. The constant completely mixed family is an interior order unit in this norm on the space satisfying (C1), so positive effects are continuous. The preceding tests give weak continuity against every quantum effect. Domination by a trace-norm continuous positive marginal then gives trace-norm continuity by finite-dimensional truncation. For disjoint finite blocks the effect contractions commute. Extend each bounded functional to the finite direct sum of continuous matrix functions on compact angle sets. Expanding in matrix units and applying the Riesz representation theorem gives integration against finitely many finite signed or complex measures. Fubini interchanges the two contractions. Testing on slices in the original spaces removes dependence on the extensions. This covers arbitrary Bob measurements within the port model.

## 3. A local linear contact

Use \(\Pi=|\Phi\rangle\langle\Phi|\) and \(K(t)=2\cos t/(1+\cos^2 t)\) as in AFFINE. Let
\[
              L=(1+\mu)\Pi-\mu I,\qquad
                \frac13<\mu\le\frac1{2\sqrt2}.                    \tag{C2}
\]
For definiteness \(\mu=7/20\) works. The matched amplitude has angular contrast \(1\) and its orthogonal subspace has contrast \(-\mu\). The first calibration is the one derived in AFFINE from perfect steering and the single-port law. In this model the second is an additional local calibration. The angular contrast uses only the matched weight \(F\) in (A1). Affinity then fixes the angular law. No physical twirl or projective measurement is made, since that would disturb the ordinary readout.

On input \(\rho_{AGR}\), write \(\rho_R=\operatorname{tr}_{AG}\rho\) and \(S_R=\operatorname{tr}_{AG}[(L\otimes I_R)\rho]\). Define
\[
 \begin{split}
 H_\emptyset&=\rho,\\
 H_A(a|\theta)&=\tfrac12\operatorname{tr}_A\rho,\qquad
 H_G(b|\eta)=\tfrac12\operatorname{tr}_G\rho,\\
 H_{AG}(a,b|\theta,\eta)&=\tfrac14(\rho_R+abK(\theta-\eta)S_R).
 \end{split}                                                       \tag{C3}
\]
The mixed choices give a uniform angular sign independent of the recovered ordinary qubit and spectator. Positivity follows from \(-I\le L\le I\) and \(|K|\le1\). Summation checks (C1) exactly. In a larger system apply (C3) entrywise to the pre-existing port family, treating each remaining quantum system as a spectator. The positive formulas and partial trace identities still hold. Thus this is a deterministic local contact with arbitrary extensions. Coherent recovery of **both** input qubits is compatible with the theory because angular and ordinary readout on a given port are mutually exclusive.

For the state after the pulse the contrast is
\[
             s_*=(1+\mu)\frac{1+\sin(2\phi)}2-\mu .
\]
At \(\phi=\pi/4\), \(s_*=1\). Equations (5)–(6) of PROTOCOL now apply unchanged. Communication and resource counts are identical. At zero force \(s_*=(1-\mu)/2\), within the separable range below. Taking the ordinary option at the two masses allows an independent check of the pulse on repeated preparations.

## 4. Simulation for separable input, including ordinary choices

For \(\rho=\sigma_{AR}\otimes\tau_G\) set
\[
 L_\tau=\operatorname{tr}_G[(I\otimes\tau)L].
\]
Its expectations on all mass states lie in \([-\mu,(1-\mu)/2]\) by the product overlap bound \(F\le1/2\). Hence \(\|L_\tau\|\le\mu\). This gives the following local simulation of the entire family (C3).

Use the Fourier coefficients \(c_j\) from (A6) of AFFINE. With probability \(\mu|c_j|\) each, choose the mode \(u(t)=\cos((2j+1)t)\) or \(u(t)=\sin((2j+1)t)\). This is possible since \(2\mu\sum |c_j|\le1\). Share also a uniform random sign \(l\). For the remaining probability take zero angular responses. The ordinary qubits are always retained unchanged when that option is selected.

For a chosen mode use the following local descriptions.

* At \(G\) retain \(\tau\) as ordinary state and return angular mean \(l\,u(\eta)\).
* At \(A\) keep \(\sigma_{AR}\) on ordinary recovery. For an angular test on \(A\) use the local quantum effects
\[
       \tfrac12\left(I+
           a l\,\operatorname{sgn}(c_j)\,u(\theta)L_\tau/\mu\right).
\]
  They are positive on every quantum input. This defines a local map into a port with (C1), even on a system entangled with \(R\).

Averaging over \(l\) makes either mixed choice unbiased and leaves the opposite qubit and \(R\) unchanged in their joint marginal. For two angular choices the product term carries
\[
 |c_j|\operatorname{sgn}(c_j)\,u(\theta)u(\eta)
          \operatorname{tr}_A[(L_\tau\otimes I_R)\sigma_{AR}].
\]
Summing the two modes at every frequency gives exactly \(K(\theta-\eta) S_R\). The four families therefore agree on every entry, which proves agreement also for arbitrary positive block effects. More explicitly, for each classical label the local maps are positive on arbitrary quantum extensions. Pullback of a laboratory block measurement gives an ordinary quantum POVM. This remains true for many independent copies by applying the maps successively with spectators.

The same construction works after exchanging \(A,G\). Convex mixtures and trace-norm limits give the result for separable inputs across either cut with the spectator on the other side. In the limit, operational probabilities converge by positivity and normalization of the contact and the subsequent effects. For the task, any required shared randomness and correlated prior quantum states are already granted to the benchmark. In particular, without the initial mass–field entangling pulse, independent fresh field inputs cannot give the claimed communication separation.

## 5. What the additional experiments exclude

**No prior measurement with a retained record of the contrast.** Suppose for every input the device preserved the ordinary pair and additionally made a record independently readable without disturbing that pair. If the record has outcome \(z\), the corresponding unnormalized quantum map \(\mathcal T_z\) on the recovered pair is completely positive. Its sum is the identity channel. The Choi operator of the identity is rank one. Positivity forces every event map to be a scalar multiple of the identity, also for arbitrary event sets of a continuous record. Thus no compatible record can have probabilities depending on \(F\). This excludes (A5) as a simulation of (C3). A measurement followed by re-preparation of the entire quantum output also fails directly on an input entangled with an external reference.

**A test against input-independent boxes and separate quantum apparatus.** Use both angular detectors at equal axes and record agreement. As a quantum effect on the initial mass and field, this is
\[
              E=\frac{I+L}{2}
                =\frac{1-\mu}{2}I+\frac{1+\mu}{2}\Pi .             \tag{C4}
\]
Its partial transpose has eigenvalue \((1-3\mu)/4<0\) on the antisymmetric vector because \(\Pi^{T_G}=\mathrm{SWAP}/2\). For \(\mu=7/20\) this eigenvalue is \(-1/80\). Product input tomography suffices to reconstruct the effect.

Suppose a simulation used only separate ordinary instruments on the two inputs, local quantum ancillas unentangled across that cut, classical communication, and any input-independent shared nonsignalling boxes with classical interfaces. In every full transcript the local branches are fixed CP maps. The box responses and classical randomization contribute nonnegative scalar weights. Consequently the quantum effect of that transcript is proportional to a product of positive operators. Summing the agreeing transcripts gives a separable effect, impossible by (C4). Integrals and limits obey the same partial-transpose inequality. This test is on the **conversion** with arbitrary quantum inputs at the cell. It is separate from the communication comparison after the inputs to the random access problem arrive.

The restrictions in this second test matter. At \(\mu=1/3\) the angular rule of AFFINE could be imitated using an independently supplied table of correlation \(K\). One could choose a shared random matched Pauli axis and multiply the local table signs by the two local Pauli outcomes. This explains the strict lower bound in (C2). The exclusion fails if one also supplies shared quantum entanglement. Here is an explicit counterexample for all the individual ordinary and angular choices in (C3). Supply an EPR pair, two perfect Popescu–Rohrlich boxes and a table of correlation \(K\), all independent of the input. Either laboratory choosing ordinary recovery simply returns its qubit. A laboratory choosing an angular measurement makes a Bell test of its qubit and its EPR half. If both do this, their two-bit Bell labels \(p,q\) have equality effect \(\Pi\). Indeed use the same real Bell basis \((I\otimes U_p)|\Phi\rangle\), with \(U_p=I,X,Z,XZ\). Contracting the two Bell bras with the EPR state gives \(\langle\Phi|/2\) for each matching pair, by orthogonality of the real \(U_p\). Summing the four effects gives \(\Pi\).

The two labs can XOR-share the equality bit by multiplying \(1\oplus p_1\oplus q_1\) and \(1\oplus p_2\oplus q_2\) as in PROTOCOL §4, using the two perfect boxes for the cross products. With a shared sign of mean \(-\mu\), produce two signs whose product is one on equality and the shared sign otherwise. When the sign is positive take both signs positive. Otherwise use shares of the complement of equality as the two sign exponents. Multiply the outputs by the angular table signs. Its uniform marginals erase all local labels, including when only one angular test is chosen. The product moment is exactly (C3), also with quantum spectators. This example only concerns the stated one-port choices. No such post-quantum supply is available to the processor. The communication lower bound for ordinary protocols still allows **arbitrary** prior quantum entanglement.
