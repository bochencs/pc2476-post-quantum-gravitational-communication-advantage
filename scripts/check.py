"""Small independent checks for the PC2476 notes. Uses the standard library only."""

from cmath import exp
from fractions import Fraction
from itertools import product
from math import cos, pi, sin, sqrt

bits = (0, 1)
signs = (-1, 1)
tolerance = 2e-13
basis = list(product(bits, repeat=2))
pauli = (
    ((0, 1), (1, 0)),
    ((0, -1j), (1j, 0)),
    ((1, 0), (0, -1)),
)

# The translated momentum bands are disjoint, and an even kinetic phase suffices.
bands = []
for mass, packet in product(signs, repeat=2):
    center = 3 * packet + mass
    kinetic = 1 if abs(center) > 3 else -1
    assert kinetic == mass * packet
    bands.append(center)
assert min(b - a for a, b in zip(sorted(bands), sorted(bands)[1:])) > 2 * 0.25

# Multiply the three contact matrices on all incoming basis vectors.
for incoming in basis:
    state = [int(label == incoming) for label in basis]
    for matrix in pauli:
        state = [
            (state[i] - 1j * sum(
                matrix[a][c] * matrix[b][d] * amplitude
                for (c, d), amplitude in zip(basis, state)
            )) / sqrt(2)
            for i, (a, b) in enumerate(basis)
        ]
    for label, amplitude in zip(basis, state):
        assert abs(amplitude - exp(-1j * pi / 4) * (label == incoming[::-1])) < tolerance

# Compute the contact, Hadamards, phase, equatorial readouts and deformed law.
for coupling in [0, 0.071, 0.42, pi / 4]:
    phases = [exp(-1j * coupling * (-1) ** (a + b)) / 2 for a, b in basis]
    state = [
        (1j ** a) * sum((-1) ** (a * c + b * d) * amplitude / 2
                         for (c, d), amplitude in zip(basis, phases))
        for a, b in basis
    ]
    target = [cos(coupling), 0, 0, sin(coupling)]
    assert max(abs(x - y) for x, y in zip(state, target)) < tolerance
    for i, j in product(range(16), repeat=2):
        theta, eta = i * pi / 8, j * pi / 8
        powers = {}
        for a, b in product(signs, repeat=2):
            amplitude = sum(
                state[n] * (a * exp(-1j * theta)) ** c * (b * exp(1j * eta)) ** d / 2
                for n, (c, d) in enumerate(basis)
            )
            powers[a, b] = abs(amplitude) ** 4
        table = {pair: val / sum(powers.values()) for pair, val in powers.items()}
        assert abs(sum(table[1, b] for b in signs) - 0.5) < tolerance
        assert abs(sum(table[a, 1] for a in signs) - 0.5) < tolerance
        linear = sin(2 * coupling) * cos(theta - eta)
        corr = sum(a * b * table[a, b] for a, b in table)
        assert abs(corr - 2 * linear / (1 + linear ** 2)) < tolerance
        if coupling == pi / 4 and i in (0, 4) and j in (2, 14):
            assert abs(corr - (-1) ** ((i == 4) * (j == 14)) * 2 * sqrt(2) / 3) < tolerance

# Test all local shares, outputs and error inputs for the two distributed circuits.
for ca, cb, da, db, index, out_a, err in product(bits, repeat=7):
    out_b = out_a ^ ((ca ^ da) & index) ^ err
    alice = ca ^ out_a
    bob = cb ^ ((cb ^ db) & index) ^ out_b
    assert alice ^ bob == ((da ^ db) if index else (ca ^ cb)) ^ err

for ca, cb, da, db, ea, eb, a1, a2, err1, err2 in product(bits, repeat=10):
    ua, ub, va, vb = ca ^ da, cb ^ db, ca ^ ea, cb ^ eb
    b1 = a1 ^ (ua & vb) ^ err1
    b2 = a2 ^ (va & ub) ^ err2
    alice = ca ^ (ua & va) ^ a1 ^ a2
    bob = cb ^ (ub & vb) ^ b1 ^ b2
    majority = int((ca ^ cb) + (da ^ db) + (ea ^ eb) >= 2)
    assert alice ^ bob == majority ^ err1 ^ err2

# Exhaust every combination of the three selected-path errors, candidate errors
# and majority errors at the worst stated parameter and invariant boundary.
gamma = Fraction(47, 50)
incoming_bias = Fraction(1, 3)
path_error = sum(
    ((1 - gamma) / 2) ** sum(errors) * ((1 + gamma) / 2) ** (4 - sum(errors))
    for errors in product(bits, repeat=4) if sum(errors) % 2
)
candidate_error = path_error * (1 + incoming_bias) / 2 + (1 - path_error) * (1 - incoming_bias) / 2
success = 0
for e1, e2, e3, p, q in product(bits, repeat=5):
    if int(e1 + e2 + e3 >= 2) ^ p ^ q:
        continue
    wrong = e1 + e2 + e3
    success += (candidate_error ** wrong * (1 - candidate_error) ** (3 - wrong)
                * ((1 - gamma) / 2) ** (p + q) * ((1 + gamma) / 2) ** (2 - p - q))
assert success > Fraction(2, 3)
assert 2 * success - 1 == (3 * gamma**6 * incoming_bias - gamma**14 * incoming_bias**3) / 2
assert Fraction(8, 9) > gamma**2
print("Packet bands and four SWAP columns passed.")
print("1024 contact/angle tables, 128 selector cases and 1024 majority cases passed.")
print("Exact success at bias 1/3 and link bias 47/50:", success)
print("Decimal success:", float(success))

# Directly check Bell overlap and the diagonal correlation observable in (A1).
for vec in [(1, 0, 0, 1j), (1j, -4+1j, 3j, 2+1j), (0, 1, -1, 0), (1, 0, 0, 1)]:
    norm = sqrt(sum(abs(x)**2 for x in vec))
    psi = [x / norm for x in vec]
    fidelity = abs(psi[0] + psi[3])**2 / 2
    matched = 0j
    for weight, matrix in zip((1, -1, 1), pauli):
        matched += weight * sum(
            psi[i].conjugate() * matrix[a][c] * matrix[b][d] * psi[j]
            for i, (a, b) in enumerate(basis)
            for j, (c, d) in enumerate(basis)
        )
    assert abs((4 * fidelity - 1) - matched) < tolerance

# Compute the actual mixture of products in (A6). Test negative and positive
# contrasts and retain a uniform analytic tail bound for the truncated series.
radius = 3 - 2 * sqrt(2)
coeffs = [sqrt(2) * (1 - radius) * (-radius)**j for j in range(24)]
assert sqrt(2) * radius**len(coeffs) < tolerance
for contrast in [-1/3, 0, 0.14, 1/3]:
    remaining = 1 - 2 * sum(abs(contrast * c) for c in coeffs)
    assert remaining >= 0
    for i, j in product(range(17), repeat=2):
        theta, eta = 2 * pi * i / 17, 2 * pi * j / 17
        table = {pair: remaining / 4 for pair in product(signs, repeat=2)}
        for m, coefficient in enumerate(coeffs):
            freq = 2*m + 1
            factor = contrast * coefficient
            for axis, label in product((cos, sin), signs):
                u = label * axis(freq * theta)
                v = label * (1 if factor >= 0 else -1) * axis(freq * eta)
                for a, b in table:
                    table[a, b] += abs(factor) * (1 + a*u) * (1 + b*v) / 8
        z = cos(theta - eta)
        for a, b in table:
            assert abs(table[a, b] - (1 + a*b*contrast*2*z/(1 + z*z)) / 4) < tolerance
print("Four raw amplitude states and 1156 separable tables passed.")

# Project the input and external EPR pair onto all 16 real Bell label pairs.
# Summing the four matching effects must produce exactly the input Bell effect.
bell_integer = (
    ((1, 0), (0, 1)),
    ((0, 1), (1, 0)),
    ((1, 0), (0, -1)),
    ((0, -1), (1, 0)),
)
total = [[Fraction(0) for _ in basis] for _ in basis]
matched = [[Fraction(0) for _ in basis] for _ in basis]
for p, q in product(range(4), repeat=2):
    numerators = [sum(bell_integer[p][t][a] * bell_integer[q][t][b] for t in bits)
                  for a, b in basis]
    for i, j in product(range(4), repeat=2):
        weight = Fraction(numerators[i] * numerators[j], 8)
        total[i][j] += weight
        if p == q:
            matched[i][j] += weight
for i, j in product(range(4), repeat=2):
    assert total[i][j] == (i == j)
    assert matched[i][j] == Fraction((i in (0, 3)) and (j in (0, 3)), 2)
mu = Fraction(7, 20)
assert 8 * mu**2 < 1
antisymmetric = (0, 1, -1, 0)
for i, (a, b) in enumerate(basis):
    transposed = sum(matched[2*a+d][2*c+b] * antisymmetric[j]
                     for j, (c, d) in enumerate(basis))
    value = ((1-mu) * antisymmetric[i] + (1+mu) * transposed) / 2
    assert value == -Fraction(antisymmetric[i], 80)
print("Sixteen real Bell contractions and the partial transpose witness passed.")

# Compute singular sums independently from the sampled angle tables.
for q, fraction in product(range(3, 22, 2), (0, 0.07, 0.5, 1)):
    values = []
    for i in range(q):
        z = cos(2*pi*i/q)
        values.append((1-fraction)*z + fraction*2*z/(1+z*z))
    eigenvalues = [
        sum(value * exp(2j*pi*i*j/q) for i, value in enumerate(values))
        for j in range(q)
    ]
    expected = 1 - fraction + fraction * sqrt(2) * (1-radius**q)/(1+radius**q)
    assert abs(sum(abs(z) for z in eigenvalues)/q - expected) < tolerance

# Rational challenge with an ordinary four-setting realization.
visibility = Fraction(73, 100)
assert visibility * Fraction(4, 3) < 1
score = Fraction(0)
weight_sum = Fraction(0)
for i, j in product(range(3), repeat=2):
    z = Fraction(1) if i == j else -Fraction(1, 2)
    c = visibility * 2*z/(1+z*z)
    g = int(i == j) - Fraction(2, 3)
    score += c*g
    weight_sum += abs(g)
assert weight_sum == 5
assert score / weight_sum == Fraction(1533, 2500) > 3 / weight_sum
print("Forty odd angular grids and the rational three-angle challenge passed.")

# Direct finite phase averages for the Schmidt decomposition (D2).
for eigen_amplitudes in ((3, 4), (3, 4, 12), (1, 1, 1, 1)):
    d = len(eigen_amplitudes)
    norm = sqrt(sum(x*x for x in eigen_amplitudes))
    amplitudes = [x/norm for x in eigen_amplitudes]
    average = [[0j] * d**2 for _ in range(d**2)]
    for powers in product(range(3), repeat=d):
        vector = [sqrt(amplitudes[i]*amplitudes[j]) *
                  exp(2j*pi*(powers[i]-powers[j])/3) for i, j in product(range(d), repeat=2)]
        for row, col in product(range(d*d), repeat=2):
            average[row][col] += vector[row]*vector[col].conjugate()/3**d
    for i, j, k, l in product(range(d), repeat=4):
        value = average[i*d+j][k*d+l]
        if i == k and j == l and i != j:
            value -= amplitudes[i]*amplitudes[j]
        expected = amplitudes[i]*amplitudes[k] if i == j and k == l else 0
        assert abs(value-expected) < tolerance
    witness = 2*sum(average[i*d+i][j*d+j] for i, j in product(range(d), repeat=2)) - 1
    assert abs(witness-(2*sum(amplitudes)**2-1)) < tolerance

# Rudin-Shapiro signs independently by the parity of overlapping 11 pairs.
# Sample (D6) before extracting its spectrum on the smallest no-alias grid.
for d in (2, 3):
    count = 1 << ((8*(2*d-2)**2-1).bit_length())
    q = 2*(8*count+1)+1
    coefficients = [(-1)**bin((j & (j >> 1))).count("1") for j in range(count)]
    tables = []
    for x in range(q):
        angle = 2*pi*x/q
        h = sum(s*cos((8*j+7)*angle) for j, s in enumerate(coefficients))
        tables.append(cos(angle)+(2*d-2)/count*sin(angle)**2*h)
    assert tables[0] == 1 and max(abs(y) for y in tables[1:]) < 1
    # A real, even, circulant matrix has these real eigenvalues.
    spectrum = [sum(y*cos(2*pi*i*j/q) for j, y in enumerate(tables)) for i in range(q//2+1)]
    trace_norm_ratio = (abs(spectrum[0])+2*sum(abs(y) for y in spectrum[1:]))/q
    assert abs(trace_norm_ratio-(2*d-1)) < 1e-10
print("Three Schmidt decompositions and two finite polynomial grids passed.")

# Recover H_r from its slope jumps, without the sinc formula (Q6).
# Compare the angular grid matrix on both parities to the continuous l1 sum.
for q in range(2, 15):
    step = pi/q
    offset = 0 if q % 2 else step/2
    grid = [offset + j*step for j in range(2*q)]
    samples = [1 if cos(angle) > 0 else -1 for angle in grid]
    jumps = [(samples[(i+1) % (2*q)] - 2*samples[i] + samples[i-1])/step
             for i in range(2*q)]
    bound = sum(1/sin(pi*k/(2*q)) for k in range(1, 2*q, 2))/q
    grid_sign_norm = sum(abs(sum(w*exp(-1j*k*i*step) for i, w in enumerate(samples)))
                         for k in range(2*q))/(2*q)
    assert abs(grid_sign_norm-bound) < tolerance
    for radius in (0.65, 0.91):
        spectrum = [
            -radius**k*sum(jump*exp(-1j*k*t) for t, jump in zip(grid, jumps))/(pi*k*k)
            for k in range(1, 513, 2)
        ]
        assert max(abs(value.imag) for value in spectrum) < tolerance
        normalization = sum(spectrum).real
        cosine_coefficients = [value.real/normalization for value in spectrum]
        assert 1 < sum(abs(x) for x in cosine_coefficients) < bound
        table = [sum(x*cos((2*k+1)*t) for k, x in enumerate(cosine_coefficients))
                 for t in grid]
        assert max(abs(x) for x in table) <= 1+tolerance
        eigenvalues = []
        for freq in range(1, 2*q, 2):
            vec = [exp(1j*freq*j*step) for j in range(q)]
            image = [sum(table[(i-j) % (2*q)]*v for j, v in enumerate(vec))
                     for i in range(q)]
            eigenvalues.append(image[0])
            assert max(abs(y - image[0]*v) for y, v in zip(image, vec)) < tolerance
        assert abs(sum(abs(z) for z in eigenvalues)/q -
                   sum(abs(x) for x in cosine_coefficients)) < tolerance
print("Twenty-six odd and staggered monotone grids passed.")
