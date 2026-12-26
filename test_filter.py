from audio_processing import load_audio, save_audio
from filter_processing import apply_filter
from visualization import plot_waveform, plot_frequency_spectrum

import matplotlib.pyplot as plt
import sounddevice as sd
import os


# membaca audio
audio, sample_rate = load_audio(
    "assets/audio/Sound Test 1.wav"
)

print("Audio berhasil dimuat")
print(f"Sample rate: {sample_rate} Hz")


# menerapkan band-stop filter
filtered_audio = apply_filter(
    audio,
    sample_rate,
    "Band-stop",
    [1000, 3000],
    order=4
)

print("Low-pass filtering berhasil")


# menampilkan waveform
waveform = plot_waveform(
    audio,
    filtered_audio,
    sample_rate
)

# menampilkan frequency spectrum
spectrum = plot_frequency_spectrum(
    audio,
    filtered_audio,
    sample_rate
)

plt.show()


# menyimpan hasil filter
os.makedirs("output/filtered_audio", exist_ok=True)

save_audio(
    filtered_audio,
    sample_rate,
    "output/filtered_audio/test_bandstop.wav"
)

print("Audio hasil filter berhasil disimpan")