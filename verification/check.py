"""Validate Fourier addition, conditional rotations and thermal populations."""
from math import comb
import numpy as np

K, M, WIDTH = 11, 32, 3
THRESHOLD = (K + 1) // 2
labels = np.arange(M)
identity = np.eye(2)
z_gate = np.diag([1.0, -1.0])
x_gate = np.array([[0, 1], [1, 0]])
rotation = (identity - 1j * x_gate) / np.sqrt(2)
fourier = np.exp(2j * np.pi * np.outer(labels, labels) / M) / np.sqrt(M)


def controlled(mask, gate):
    return np.kron(np.diag(mask), gate) + np.kron(np.diag(~mask), identity)


def comparator(weight):
    phase = np.exp(2j * np.pi * weight * labels / M)
    shift = fourier.conj().T @ np.diag(phase) @ fourier
    assert np.allclose(shift, np.roll(np.eye(M), weight, axis=0), atol=1e-12)
    shift = np.kron(shift, identity)
    result = np.eye(2 * M)
    for start in range(0, M, WIDTH):
        end = min(M, start + WIDTH)
        first = controlled((labels >= start) & (labels < end), z_gate)
        translated = (labels - start - THRESHOLD) % M
        mask = translated <= end - 1 + K - start - THRESHOLD
        second = shift.conj().T @ controlled(mask, rotation) @ shift
        result = first @ second @ first.conj().T @ second.conj().T @ result
    return result


def main():
    worst = 0.0
    trials = 0
    outputs = []
    for weight in range(K + 1):
        matrix = comparator(weight)
        outputs.append(np.sum(abs(matrix[1::2, :]) ** 2, axis=0))
        if THRESHOLD - WIDTH < weight < THRESHOLD:
            continue
        for offset in range(M):
            for target in range(2):
                original = weight if target == 0 else K - weight
                majority = int(original > K / 2)
                amplitude = matrix[2 * offset + majority, 2 * offset + target]
                worst = max(worst, abs(1 - abs(amplitude) ** 2))
                trials += 1
    print(f"{trials} promised cases, maximum probability error {worst:.3g}")
    assert worst < 2e-12

    p = 0.15
    weights = [comb(K, i) * p**i * (1 - p)**(K - i) for i in range(K + 1)]
    upper = sum(weights[THRESHOLD - WIDTH:])
    offsets = [p**j.bit_count() * (1 - p)**(5 - j.bit_count()) for j in range(M)]
    error = sum(
        weights[i] * offsets[j]
        * ((1 - p) * outputs[i][2 * j] + p * outputs[K - i][2 * j + 1])
        for i in range(K + 1) for j in range(M)
    )
    print(f"Excitation probability {error:.8f}, tail bound {upper:.8f}")
    assert 0 <= error <= upper + 1e-12


if __name__ == "__main__":
    main()
