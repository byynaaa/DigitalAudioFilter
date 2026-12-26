import numpy as np
import matplotlib.pyplot as plt


def plot_waveform(original_audio, filtered_audio, sample_rate):
    time_original = np.arange(len(original_audio)) / sample_rate
    time_filtered = np.arange(len(filtered_audio)) / sample_rate

    fig, axes = plt.subplots(2, 1, figsize=(12, 7))

    axes[0].plot(time_original, original_audio)
    axes[0].set_title("Original Audio Waveform")
    axes[0].set_xlabel("Time (seconds)")
    axes[0].set_ylabel("Amplitude")
    axes[0].grid(True)

    axes[1].plot(time_filtered, filtered_audio)
    axes[1].set_title("Filtered Audio Waveform")
    axes[1].set_xlabel("Time (seconds)")
    axes[1].set_ylabel("Amplitude")
    axes[1].grid(True)

    plt.tight_layout()
    return fig


def plot_frequency_spectrum(original_audio, filtered_audio, sample_rate):
    def calculate_spectrum(audio):
        n = len(audio)
        frequencies = np.fft.rfftfreq(n, d=1 / sample_rate)
        spectrum = np.abs(np.fft.rfft(audio)) / n

        return frequencies, spectrum

    freq_original, spec_original = calculate_spectrum(original_audio)
    freq_filtered, spec_filtered = calculate_spectrum(filtered_audio)

    fig, axes = plt.subplots(2, 1, figsize=(12, 7))

    axes[0].plot(freq_original, spec_original)
    axes[0].set_title("Original Audio Frequency Spectrum")
    axes[0].set_xlabel("Frequency (Hz)")
    axes[0].set_ylabel("Magnitude")
    axes[0].grid(True)

    axes[1].plot(freq_filtered, spec_filtered)
    axes[1].set_title("Filtered Audio Frequency Spectrum")
    axes[1].set_xlabel("Frequency (Hz)")
    axes[1].set_ylabel("Magnitude")
    axes[1].grid(True)

    plt.tight_layout()
    return fig