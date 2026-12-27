# A linear port rule for arbitrary quantum inputs and spectators

## 1. What this strengthens

This version of [the PC-002476 protocol](PROTOCOL.md) takes **every** density operator of a two-path mass \(A\) and scalar-field packet \(G\) as input, including entanglement with other quantum systems. The preparation rule is affine in the full input, also for mixtures with a forgotten classical label. The rule has no choice of pure-state decomposition. It has the following properties.

* For an ideal gravitational contact the output is exactly the resource used by the one-bit protocol. The quantum and post-quantum success bounds are unchanged.
* If \(G\) is separable from the mass and all quantum spectators upon conversion, the outputs, with the spectators, are simulable by ordinary quantum systems and shared classical randomness. The same conclusion holds if the mass is separable from the field and all spectators.
* The two-port law is positive with arbitrary quantum spectators, with arbitrary additional table systems of the stated theory and under all permitted local effects. Ignoring any one port leaves its partner uniform and uncorrelated with the quantum spectators.
* The extra physical assumption is a joint conversion law on a mass and a gravitational mode **in contact in one cell**. The thermal or vacuum behavior of actual gravity does not imply it. No operation on spatially separated inputs realizes this conversion by fiat.

The arbitrary input is the domain of the conversion law. The processor starts each gravitational carrier in a fresh independent packet state. It has no free operation between matter and the field, no entangled matter–field supply and no other way to inject a Bell pair into a converter. Matter, field and classical controls separately may prepare their local factors. Only the prescribed mass–potential interaction creates the initial amplitude entanglement. Conversion is an additional co-located post-quantum contact law. The range of ordinary quantum theory would not suffice for this step.

Use the enlarged response space and instruments of PROTOCOL §3. Replace its elementary preparation rule (4) by the one below. They agree exactly for the operating point of §4 and differ at generic partial coupling. They are two separate models. The version here uses ordinary quantum dynamics in the source before conversion. The \(k=1\) comparison uses the ordinary quantum realization of the calibrated sector.

## 2. The source variable

Take the field bit and mass qubit of PROTOCOL §2. Keep their full joint quantum state until the two outputs are released. Write \(|\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2\), \(\Pi=|\Phi\rangle\langle\Phi|\). For a normalized input \(\rho\) define
\[
      D=\frac{4\Pi-I}{3}
       =\frac{X\otimes X-Y\otimes Y+Z\otimes Z}{3},\qquad
      s=\operatorname{tr}D\rho=\frac{4F-1}{3},
      \qquad F=\operatorname{tr}\Pi\rho .                         \tag{A1}
\]
This is the mean matched-axis correlation in three orthogonal directions, in the reflected convention. The calibration has a simple quantum circuit. Average \(U\otimes\overline U\) over shared random Pauli rotations and permutations of the three Pauli axes by proper rotations. Pauli averaging removes the one-body vectors and unmatched two-body coefficients. Permuting the axes makes the three matched coefficients equal. The result is
\[
                 \rho_s=(1-s)I/4+s\Pi,\qquad -1/3\le s\le1 .      \tag{A2}
\]
All these controls are local to the cell. They use no additional mass–field interaction. In particular \(D\) commutes with the averaging and no estimate of \(s\) from copies is required. In the ordinary theory equatorial tests give correlation \(s\cos(\theta-\eta)\) and uniform marginals.

In the post-quantum version suppose a port pair with no contrast at \(s=0\) gives independent uniform signs. At \(s=1\) assume the perfect equal-axis correlation and unbiased marginals retained by the intensity law. Assume each steered conditional output there is one of the calibrated states or mixtures of (3) of PROTOCOL, an explicit single-port calibration requirement. Then the perfect steering argument of its §3 forces correlation \(f_2(\cos(\theta-\eta))\) at \(s=1\). The larger class of effects remains available. Requiring affinity after the actual averaging (A2) now determines **the entire interval** of contrasts, including negative \(s\). With \(a,b\in\{\pm1\}\) the result is
\[
 p_{ab}(\theta,\eta)
  =\tfrac14[1+ab\,sK(\theta-\eta)],\qquad
 K(t)=\frac{2\cos t}{1+\cos^2 t}.                                  \tag{A3}
\]
Negative contrasts are determined by mixing them with the positive endpoint to obtain zero. There is no powering of probabilities of a mixed state. A single physical setting of the conversion device suffices for every input. The law concerns the complete pair at release. It is not the result of applying independent local functions to a quantum Bell test after separation.

For the source of PROTOCOL (1)–(2), \(F=(1+\sin 2\phi)/2\), and \(s=(1+2\sin 2\phi)/3\). Thus it is the mass force in (1) that changes the accessible contrast, from \(1/3\) at zero force to \(1\) at \(\phi=\pi/4\). If a switched-off contact is still twirled and converted, the remaining contrast \(1/3\) is a separable common-cause correlation by §4 below. On a disabled receiving link Bob can only access his independent blank. All contact, conversion and transfer operations precede the two private classical inputs.

## 3. Spectator positivity and local effects

The joint effects on the input amplitude space associated with each pair of later angles are
\[
                M_{ab}=\tfrac14[I+ab\,K(\theta-\eta)D].
\]
They are positive since the eigenvalues of \(D\) are \(1,-1/3\). The sum is the identity, and each one-sided marginal effect is \(I/2\). There is also a direct implementation of this *fixed pair of tests* on co-located input qubits. Choose a uniform matched Pauli axis, include the reflected sign, and take the product of the two results. Multiply this parity by a fresh sign of mean \(K(\theta-\eta)\), and split it into two outputs with a uniform random first sign. That construction depends on both angles. It supplies no local quantum simulation when they are chosen after the two outputs have separated.

Let \(R\) be an arbitrary spectator, possibly infinite dimensional. For any positive trace-class input \(\rho_{AGR}\), set
\[
 \rho_R=\operatorname{tr}_{AG}\rho_{AGR},\qquad
 S_R=\operatorname{tr}_{AG}[(D\otimes I_R)\rho_{AGR}] .
\]
The subnormalized residual state on signs \(a,b\) is
\[
             \frac14\big(\rho_R+ab\,K(\theta-\eta)S_R\big).          \tag{A4}
\]
This assignment is linear. Its positivity follows also by writing
\[
 R_+=\operatorname{tr}_{AG}[(\Pi\otimes I_R)\rho_{AGR}],
 \qquad R_-=\rho_R-R_+ .
\]
Both are positive. Let \(B_s\) denote the normalized table in (A3). The output is precisely
\[
                       R_+\otimes B_1 + R_-\otimes B_{-1/3}.        \tag{A5}
\]
This identity verifies the announced port rule on all inputs, with no accessible measurement flag or postselection. It is a proof of positivity. There is no separately available source of \(B_1\).

Each \(B_s\) is continuous, obeys the angle reversal identity, and is positive and nonsignalling. Equation (A5) belongs to the convex product composition between quantum and table sectors in PROTOCOL §3. It continues to do so for every convex mixture of quantum inputs and additional spectator tables. The same statement holds with classical flags and after conditioning on any allowed effect. Every positive block effect on tables is a positive measure on the all-plus representation when restricted to its span, as proved there. In particular arbitrary Bob effects or joint tests across copies cannot change the marginal at Alice unless an outcome is communicated. For an ordinary quantum spectator any quantum instrument acts linearly on (A4). Each single port alone has reduced state \(\rho_R/2\) for either sign at every angle. These facts rule out dependence on how remote measurements decompose a fixed reduced input.

This is a consistent conversion from ordinary quantum inputs into the enlarged theory with classical interfaces. The conversion is a new gravitational interaction rule at contact. Its statistics cannot be realized as a pair of quantum output states together with separated quantum readouts.

## 4. Why an unentangled source cannot give the advantage

We first give an explicit decomposition into product responses in the enlarged version. Put \(r=3-2\sqrt2\). Then
\[
 K(t)=\frac{4\cos t}{3+\cos(2t)}
   =\sum_{j\ge0} c_j\cos((2j+1)t),\qquad
 c_j=\sqrt2(1-r)(-r)^j,\qquad \sum_{j\ge0}|c_j|=\sqrt2 .            \tag{A6}
\]
For example sum the geometric series for \(\operatorname{Re}(e^{it}/(1+r e^{2it}))\) and use \(1+r^2=6r\). For each odd frequency \(n=2j+1\), include the two following terms with probability \(|s c_j|\) each. In the first, the response functions are \(l\cos(n\theta)\) and \(l\,\operatorname{sgn}(s c_j)\cos(n\eta)\), with \(l\) a shared uniform sign. In the second replace both cosines by sines. Conditional on these choices sample the two outcomes independently with the indicated local means. Each response is continuous and changes sign on adding \(\pi\). These are legitimate product preparations. Their total weight is \(2\sqrt2|s|\). Fill any remaining weight with independent uniform outcomes. Marginals are uniform and (A6) gives exactly \(B_s\) whenever \(2\sqrt2|s|\le1\). In particular this covers \(|s|\le1/3\).

For a product quantum input \(F\le1/2\) by Cauchy–Schwarz on the two amplitude vectors. This persists for separable inputs by convexity and continuity. Thus \(|s|\le1/3\), and no pair prepared this way can beat the quantum comparison. This implication uses the **full** continuous response functions and therefore holds for all allowed effects.

The stronger spectator statement is important. Suppose \(\rho_{AGR}\) is separable across \(G:AR\) or \(A:GR\). Testing \(R\) against any positive effect yields an unnormalized separable \(AG\) state. The preceding contrast bound then gives
\[
              -\rho_R/3\ \le S_R\le\ \rho_R/3.
\]
In place of (A5) the very same output has the decomposition
\[
 \tfrac12(\rho_R+3S_R)\otimes B_{1/3}
       +\tfrac12(\rho_R-3S_R)\otimes B_{-1/3}.                     \tag{A7}
\]
This is an ordinary quantum state with classical randomness and local product preparations, even when \(R\) includes arbitrary prior entanglement shared between laboratories. The sign in this simulation can be generated by an ordinary quantum instrument at the source when one input, for example the field, is independently prepared in a known state \(\tau_G\). Indeed the two effects on the mass are \((I\pm3\operatorname{tr}_G[(I\otimes\tau_G)D])/2\) by the same product bound. More generally the decomposition suffices for the comparison because the entire resource preparation, including any spectators, occurs before the private inputs. The benchmark permits arbitrary prior quantum states and shared randomness.

For repeated conversions a sufficient hypothesis is a fresh independent field at every switch with the differential force disabled. Then the indicated two-effect simulation applies at every step, including within each classical branch of the simulation. For ordinary independent copies one can also tensor the decomposition (A7). These statements require the cut with all spectators. A separable reduced state \(\rho_{AG}\) by itself would not exclude steering into entangled subensembles by a joint spectator measurement.

## 5. Observable threshold

In the four settings of PROTOCOL §4, the effective bias here is
\[
        \gamma=\lambda\frac{1+2\sin(2\phi)}{3}\frac{2\sqrt2}{3}.
\]
All its one-bit and asymptotic conclusions hold at \(\phi=\pi/4,\lambda=1\), and the asymptotic bound holds whenever \(\gamma\ge47/50\) under the stated independent-device assumption. Each copy uses two mass probes, one scalar carrier, one source contact, a constant number of twirling controls, the conversion and the local exchange. No extra copy is needed to infer the contrast. The controls can be fixed across problem sizes.

The observable distinction from ordinary interferometry is the angular function \(K\). The resource requires both the post-quantum conversion and sufficiently entangled quantum inputs created by the mass–potential force. The conclusion is conditional on this specified local interaction theory. It does not attribute post-quantum power to quantum gravitational entanglement alone.
