# PC-2476 (Partial, Model-Dependent Result): Operational One-Way Communication Advantage in a Specified Post-Quantum Scalar-Contact Extension

- **Problem**: PC-2476 (*Operational computational advantage from a post-quantum gravitational interaction*)
- **Scope**: **Partial, model-dependent result** (not a full affirmative resolution of PC-2476 from gravity alone).
- **Author**: Bo Chen (University of Hong Kong, `bochencs`)
- **AI Assistance**: GPT-6 series (`trace/session_trace.jsonl`, `AI_TRAJECTORY.md`)

## Scope and Postulates Up Front

This work establishes a **partial, model-dependent** operational separation within an explicitly specified post-quantum extension of quantum mechanics:

- **Ordinary entanglement from the scalar coupling**: The local differential mass--scalar-potential coupling (`PROTOCOL.md` §2) prepares only **ordinary quantum entanglement** (a standard mass--carrier Bell state).
- **Separately postulated conversion law**: The stronger-than-quantum correlation comes from a **separately postulated** completely positive affine two-port conversion law (`AFFINE.md`, equations A4--A5). This law is **not derived from gravity** and depends only on the input state, not on how that state was entangled.
- **Separately postulated delivery**: Finite-time carrier transport and reception to the second probe (`DYNAMICS.md`) is an additional operational postulate of the model.
- **Prior communication-complexity results**: Once the resulting two-port correlation is assumed (single-pair 2-bit random-access success probability $(1 + 2\sqrt{2}/3)/2 \approx 0.9714$, above the $\approx 90.8\%$ threshold of Brassard et al., Theorem 1, `quant-ph/0508042`, and violating Information Causality, Pawłowski et al., `arXiv:0905.2292`), constant-success one-bit communication complexity already follows from those prior results. The claimed new contribution here is the specific scalar-contact operational model (`AFFINE.md`, `DYNAMICS.md`, `CHOICE.md`)—which preserves linear mixing, complete positivity on quantum spectators, no-signalling block marginals, and exact reduction to ordinary quantum simulation when the mass coupling is turned off—together with the explicit recursive protocol and pair count ($48^{\lceil\log_{16} N\rceil} - 1$) within it.

## Main Construction

1. **Local mass--field interaction, affine conversion, and delivery (`PROTOCOL.md`, `AFFINE.md`, `DYNAMICS.md`, `paper.pdf`)**:
   A differential mass--scalar-potential coupling generates ordinary mass--carrier entanglement without direct mass--mass interaction. The separately postulated completely positive affine two-port conversion law (`AFFINE.md`, A4--A5) maps two quantum ports into angular response ports, and postulated nearest-neighbor carrier hopping (`DYNAMICS.md`) transfers the port to a remote blank mass with delivery probability $\ge 0.999$ at fixed path length without post-selection. Disabling the mass coupling restores exact ordinary quantum simulation including spectators.
2. **Explicit protocol and pair count (`PROTOCOL.md` §§4--5, `THRESHOLD.md`, `ANGLES.md`, `DIMENSION.md`, `scripts/check.py`)**:
   - **Single-pair 2-bit random access**: At perfect transfer, succeeds with probability $(1 + 2\sqrt{2}/3)/2 \approx 0.9714$ (above the ordinary quantum one-bit optimum $(1 + 1/\sqrt{2})/2 \approx 0.8536$ and above the $90.8\%$ threshold of Brassard et al., Theorem 1).
   - **Arbitrary $N$-bit worst-case random access**: Uses **1 classical bit** from Alice, $48^{\lceil\log_{16}N\rceil} - 1$ fresh pairs, and polynomial local work to achieve worst-case success probability $\ge 2/3$ on every input (exact recursive rational probability $44071021056117020090665631/65917968750000000000000000 \approx 0.66857 > 2/3$ at link bias $47/50$), versus $\Omega(N)$ bits in ordinary quantum mechanics.
3. **Incompatible-readout variant (`CHOICE.md`)**: Analyzes a distinct incompatible-readout variant within the same operational framework.

## References

- G. Brassard, H. Buhrman, N. Linden, A. A. Méthot, A. Tapp, and F. Unger, *A limit on nonlocality in any world in which communication complexity is not trivial*, Phys. Rev. Lett. 96, 250401 (2006), `doi:10.1103/PhysRevLett.96.250401`, https://arxiv.org/abs/quant-ph/0508042.
- M. Pawłowski, T. Paterek, D. Kaszlikowski, V. Scarani, A. Winter, and M. Żukowski, *Information Causality as a Physical Principle*, Nature 461, 1101 (2009), `doi:10.1038/nature08400`, https://arxiv.org/abs/0905.2292.
- C. Marletto and V. Vedral, *Quantum-information methods for quantum gravity laboratory-based tests*, Reviews of Modern Physics (2025), https://arxiv.org/abs/2410.07262.
- OpenPhysics Commons Issue #6662, https://github.com/OpenRSI-Foundation/physics-commons/issues/6662.

## Verification

```bash
uv run --with numpy,scipy,sympy python3 -B scripts/check.py
shasum -a 256 -c SHA256SUMS
```
