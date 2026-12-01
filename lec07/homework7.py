
import numpy as np


def major_chord(f, Fs):
    n = np.arange(int(Fs / 2))
    f2 = f * 2**(4/12)
    f3 = f * 2**(7/12)

    return (np.cos(2*np.pi*f*n/Fs)
            + np.cos(2*np.pi*f2*n/Fs)
            + np.cos(2*np.pi*f3*n/Fs))


def dft_matrix(N):
    n = np.arange(N)
    k = n[:, None]
    theta = 2 * np.pi * k * n / N

    return np.cos(theta) - 1j * np.sin(theta)


def spectral_analysis(x, Fs):
    N = len(x)
    magnitude = np.abs(np.fft.rfft(x))
    frequencies = []

    for i in range(3):
        k = np.argmax(magnitude)
        frequencies.append(k * Fs / N)
        magnitude[k] = 0

    return tuple(sorted(frequencies))
