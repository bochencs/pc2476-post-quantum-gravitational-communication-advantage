# PC-2476: Operational One-Way Communication Advantage from a Specified Post-Quantum Gravitational Interaction

- **Problem**: PC-2476 (*Operational computational advantage from a post-quantum gravitational interaction*)
- **Author**: Bo Chen (University of Hong Kong, `bochencs`)
- **AI Assistance**: GPT-6 series (`trace/session_trace.jsonl`, `AI_TRAJECTORY.md`)

## Main Result

We resolve PC-2476 in the affirmative within an explicitly specified non-classical extension of quantum mechanics:

1. **Local mass–field interaction & affine conversion (`PROTOCOL.md`, `AFFINE.md`, `DYNAMICS.md`, `paper.pdf`)**:
   A differential mass–scalar-potential coupling generates a Bell state between a two-path mass and a scalar gravitational packet without direct mass–mass interaction. An explicit completely positive affine two-port conversion law (`AFFINE.md`, equations A4–A5) converts the two quantum ports into angular response ports, and finite-time nearest-neighbor carrier hopping (`DYNAMICS.md`) transfers the port to a remote blank mass with delivery probability $\ge 0.999$ at fixed path length without post-selection. Disabling the mass coupling restores exact ordinary quantum simulation including spectators.
2. **Quantitative operational communication advantage (`PROTOCOL.md` §§4–5, `THRESHOLD.md`, `ANGLES.md`, `DIMENSION.md`, `scripts/check.py`)**:
   - **Single-pair 2-bit random access**: At perfect transfer, succeeds with probability $(1 + 2\sqrt{2}/3)/2 \approx 0.9714$ (strictly exceeding the ordinary quantum one-bit optimum $(1 + 1/\sqrt{2})/2 \approx 0.8536$).
   - **Arbitrary $N$-bit worst-case random access**: Reduces one-way communication from $\Omega(N)$ bits (in ordinary quantum mechanics) to **1 classical bit** with worst-case success probability $\ge 2/3$ on every input (exact recursive success $44071021056117020090665631/65917968750000000000000000 \approx 0.66857 > 2/3$ at link bias $47/50$), using $48^{\lceil\log_{16}N\rceil} - 1$ fresh pairs and polynomial local work.
3. **Additional variant (`CHOICE.md`)**: Analyzes a distinct incompatible-readout variant within the same framework.

## Verification

```bash
uv run --with numpy,scipy,sympy python3 -B scripts/check.py
shasum -a 256 -c SHA256SUMS
```
