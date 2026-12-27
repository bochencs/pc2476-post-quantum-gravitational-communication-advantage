# Local finite-rate dynamics for the affine scalar-contact model

This is a version of [AFFINE](AFFINE.md) with an interruptible source, transport and receiver. Only the ordinary scalar preparation and its controls use amplitudes. The new irreversible interaction is specified on states of the theory at **all intermediate times**. It acts in one cell. The conclusion is conditional on the post-quantum calibration stated below. The static energy principle alone does not imply it.

## 1. Kinematics and available operations

Use a finite chain of cells. There are two path-mass probes, one near either end of the chain. Each has a quantum flag sector and an angular response sector. The scalar gravitational field has quantum canonical coordinates, and the occupied scalar packet has an additional angular response sector. A receiver may also be blank, and packet slots may be empty. Flags are classical direct sums, with no interference between sectors.

At a fixed pattern of flags, allow one ordinary global quantum state jointly with a continuous nonsignalling angular table on the occupied response ports. Take products and convex mixtures of such products as in PROTOCOL §3. The two factors may each have correlations across cells. On the table side allow all positive normalized measurements on a local block, discards, local randomizations and permutations. On the quantum side allow ordinary instruments on the processor and its memories. Classical outcomes may control later permitted operations. These rules need no unrestricted joint quantum-table measurements. If an angular port has been destructively read, it becomes empty. Consumable systems can be replaced locally by blanks.

For the task the scalar field starts independent of matter and of the processor. Its quantum controls are field-only, and the mass controls are matter-only, except for the gravitational contacts specified here. A general quantum ancilla may not be coupled freely first to matter and then to the field. Besides the contacts, paths and scalar packets do not share a quantum input. We specify the conversion for arbitrary input and spectators to test consistency even under external extensions. This does not grant a free supply of entangled matter-field inputs. The only free angular preparations are single-port states, products and their classical mixtures. Even within one cell, an entangled angular table can enter the processor only through (1). After preparation all contacts cease and the transmission line is inaccessible.

The ordinary gated part is the scalar lattice of PROTOCOL §2. Its mass coupling and field controls on the quantum flag sector give the pulse \(e^{-i\phi Z_A Z_G}\) there, with two disjoint momentum bands for the two values of each mass path. On a fresh product of positive \(X\) qubits this pulse and the stated rotations yield
\[
                       |\psi_\phi\rangle=\cos\phi|00\rangle
                                          +\sin\phi|11\rangle .
\]
The translations, kinetic plateaus and single-bit rotations here are ordinary unitaries. They can be used for finite time and interrupted as ordinary quantum operations. The conversion stage uses the two-dimensional field packet code. For an input outside this code, project onto the code versus its complement. In the complement retain only the spectator marginal and produce independent uniform responses. The sum of the two subchannels is a positive normalized extension, also with spectators. The intended input lies in the code exactly.

## 2. Contact conversion

During a conversion contact the two participants are in one cell. The ordinary pulse is off in that time slot. Let \(g\) denote the strength of the switched mass-field contact and put \(\Gamma=\kappa g^2\), \(\kappa>0\). This rate is a model parameter. When the contact is disabled the conversion rate is zero. Keep the ordinary and response sectors of the source pair as an unnormalized quantum state \(\rho\) and an unnormalized table \(W\), including spectators by linearity. Define the local equations
\[
                  \dot\rho=-\Gamma\rho,\qquad
                  \dot W=\Gamma\,\mathcal C(\rho).                  \tag{1}
\]
The conversion \(\mathcal C\) uses a spatially co-located mass and field. Its input calibration is the shared-axis twirl (A2) of AFFINE. Its output calibrations are the following.

1. At zero twirled contrast give independent uniform responses.
2. At maximal contrast the signs are unbiased and always agree for equal axes. Each conditional single-port response belongs to the closed convex hull of
\[
                   h(\theta)=\frac{2u}{1+u^2},\qquad
                           u=r\cos(\theta-\alpha),\quad0\le r\le1 .
\]
3. The conversion respects ordinary probabilistic mixtures on the twirled interval, including forgotten preparations.

No input bits or communication game occur in these calibrations. There is a unique response in that conditional hull equal to \(+1\) at a given angle. Indeed the extremal value forces the defining measure to be concentrated on \(r=1\) and that angle. The analogous negative response is its opposite. By conditioning on one output, the correlation at maximal contrast must therefore be \(K(\theta-\eta)\) with \(K(t)=2\cos t/(1+\cos^2t)\). Affinity on the twirled interval fixes the law also for negative contrast. Writing \(D=(4|\Phi\rangle\langle\Phi|-I)/3\) with \(|\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2\), the unnormalized formula is
\[
 [\mathcal C(\rho)]_{ab}(\theta,\eta)
       =\tfrac14\{\operatorname{tr}\rho
                   +ab K(\theta-\eta)\operatorname{tr}(D\rho)\}.     \tag{2}
\]
The conditional hull requirement at the endpoint is needed because the full enlarged table space by itself does not give uniqueness.

For an arbitrary quantum spectator use partial traces in (2). In the notation of AFFINE (A5), the resulting state is \(R_+\otimes B_1+R_-\otimes B_{-1/3}\), with \(R_\pm\) positive and \(R_++R_-\) the original spectator marginal. Multiply by all pre-existing spectator tables on product inputs and extend linearly to mixtures. Thus this is a positive normalization-preserving operation with spectators, including systems in other cells. There is no branch on which the controller is given the projector outcome.

For \(G(t)=\int_0^t\Gamma(u)\,du\), the solution of (1) is
\[
       (\rho_t,W_t)=
       \big(e^{-G(t)}\rho_0,\ W_0+(1-e^{-G(t)})\mathcal C(\rho_0)\big).
                                                                    \tag{3}
\]
It is positive and normalized on the direct sum. The same formula acts on spectators jointly and preserves their total marginal. Equations (1)–(3) are compatible with interruption, reading the sector or applying any permitted local instrument to its live systems. They can be restarted on each subnormalized branch. A quantum branch on which an input has been removed has rate zero until both required inputs are present. Each permission is a local operation. Composing such maps and summing over discarded outcomes cannot signal to untouched ports. The two field bands and the rate \(\Gamma\) need no precision that grows with the input size.

## 3. Transport and reception

In an enabled link slot only two neighboring packet slots interact. On the sector with an occupied sender and an empty receiver use
\[
                  \dot W_{\rm in}=-\gamma W_{\rm in},\qquad
                  \dot W_{\rm out}=\gamma\,\mathcal R(W_{\rm in}),   \tag{4}
\]
where \(\mathcal R\) changes the port label and the occupation flags, vacating the sender. All other sectors are stationary. At the receiving cell use exactly (4) with an occupied scalar port and a blank second mass. Its transfer rate \(\gamma=\kappa_B g_B^2\) vanishes when the mass-field contact is off. This replaces a purported coherent implementation of a response-state swap by a specified local irreversible transfer. There is no entangled preparation in (4). It only moves an existing state between ports, including its spectator correlations.

In each slot the solution is (3) with the corresponding relabeling replacing \(\mathcal C\). Positivity and normalization follow in the same way. Activate the links in spatial order for disjoint finite time slots. A completed transfer cannot be triggered again within the same slot, even if an interrupted protocol reloads the vacated endpoint. In particular an occupied port can advance at most one lattice spacing per slot. Only the final local mass responses can be read for the task.

## 4. No success conditioning

Take one source conversion, \(l\) links and one reception, for \(J=l+2\) slots. For the intended quantum input and fixed rates choose each integrated hazard to be \(\log(1000J)\). This is a constant for a fixed path. Leave a uniform response at any failed endpoint and discard all flags, unconverted systems and undelivered packets. On failure at a link the remaining mass has uniform marginal, and the blank at Bob's end has independent uniform response. At source failure replace both endpoint responses by independent uniforms. No run is selected or discarded. The success weight for a delivered pair is
\[
                p=(1-1/(1000J))^J\ge 999/1000.
\]
For \(\phi=\pi/4\) the effective error bias in PROTOCOL (5) is consequently
\[
                  p\,2\sqrt2/3>47/50 .
\]
The same strict inequality holds in a neighborhood of these settings. Independent initial states, fresh devices or resets, and independent slot dynamics give the independence required by the recurrence. With all transitions before the private inputs, neither a failure label nor extra communication is used. The original one-bit task succeeds with probability at least \(2/3\) for every input, using \(O(N^{\log_{16}48})\) pairs. The resource being separated is communication after input arrival. The ordinary quantum benchmark already grants unlimited preparation and shared entanglement.

## 5. Interpretation

The extra probability law enters only at the local contact conversion. Under ordinary quantum calibration \(h(\theta)=u\), the same argument gives \(K(t)=\cos t\) at unit contrast. In contrast, the deformed single-port calibration together with perfect steering implies a correlation beyond the quantum bound. This dependence is unavoidable in the following sense. If all pre-input operations gave only an ordinary quantum state plus shared randomness, and the later separate readouts were positive quantum effects or classical controls, the one-bit quantum upper bound in PROTOCOL §4 would apply directly. Changing that bound requires a new physical assumption somewhere.

Here the instantaneous conversion channel, written as (A5), is operationally equivalent to a joint Bell-sector test followed by emission of two different table states with a hidden label. The finite-rate dynamics never derives this emission from ordinary scalar gravity. It derives the complete two-axis law from the stated post-quantum calibration, while supplying a consistent local evolution between all measurement times. Without entanglement across the field versus the rest at each independent source switch, (A7) gives a shared-randomness simulation in the specified fresh-field comparison. Without the receiving switch the transported port is inaccessible. These are separate checks of which assumptions cause the advantage.
