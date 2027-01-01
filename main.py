
import os
import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd

from tkinter import Tk, filedialog

from audio_processing import load_audio, save_audio
from filter_processing import apply_filter
from ideal_filter import apply_ideal_filter
from visualization import plot_waveform, plot_frequency_spectrum


def main():

    print("=" * 50)
    print("       DIGITAL AUDIO FILTER")
    print("=" * 50)

    # memilih file audio
    root = Tk()
    root.withdraw()

    file_path = filedialog.askopenfilename(
        title="Pilih File Audio",
        filetypes=[
            ("Audio Files", "*.wav *.flac *.ogg"),
            ("All Files", "*.*")
        ]
    )

    root.destroy()

    if not file_path:
        print("Tidak ada file audio yang dipilih")
        return

    audio, sample_rate = load_audio(file_path)

    print(f"\nFile Audio : {os.path.basename(file_path)}")
    print(f"Sample Rate: {sample_rate} Hz")
    print(f"Durasi     : {len(audio) / sample_rate:.2f} detik")

    # memilih metode filter
    print("\nPilih Metode Filter:")
    print("1. Ideal Filter")
    print("2. Non-Ideal Filter")

    method = input("Masukkan pilihan (1-2): ")

    if method not in ["1", "2"]:
        print("Pilihan metode tidak valid")
        return

    # memilih jenis filter
    print("\nPilih Jenis Filter:")
    print("1. Low-pass")
    print("2. High-pass")
    print("3. Band-pass")
    print("4. Band-stop")

    choice = input("Masukkan pilihan (1-4): ")

    filter_options = {
        "1": "Low-pass",
        "2": "High-pass",
        "3": "Band-pass",
        "4": "Band-stop"
    }

    if choice not in filter_options:
        print("Pilihan filter tidak valid")
        return

    filter_type = filter_options[choice]

    nyquist = sample_rate / 2

    # memasukkan cutoff
    if filter_type in ["Low-pass", "High-pass"]:

        cutoff = float(
            input("Masukkan cutoff frequency (Hz): ")
        )

    else:

        low = float(input("Masukkan lower cutoff (Hz): "))
        high = float(input("Masukkan upper cutoff (Hz): "))

        cutoff = [low, high]

    try:

        if method == "1":

            filtered_audio = apply_ideal_filter(
                audio,
                sample_rate,
                filter_type,
                cutoff
            )

            method_name = "ideal"

        else:

            order = int(
                input("Masukkan filter order (misalnya 4): ")
            )

            filtered_audio = apply_filter(
                audio,
                sample_rate,
                filter_type,
                cutoff,
                order
            )

            method_name = "non_ideal"

    except (ValueError, TypeError) as error:

        print(f"Terjadi kesalahan: {error}")
        return

    print("\nFiltering berhasil dilakukan")

    # menampilkan grafik
    plot_waveform(audio, filtered_audio, sample_rate)
    plot_frequency_spectrum(audio, filtered_audio, sample_rate)

    plt.show()

    # memutar audio
    print("\nMemutar audio asli...")
    sd.play(audio, sample_rate)
    sd.wait()

    print("Memutar audio hasil filter...")
    sd.play(filtered_audio, sample_rate)
    sd.wait()

    # menyimpan audio
    output_folder = "output/filtered_audio"
    os.makedirs(output_folder, exist_ok=True)

    filter_name = filter_type.lower().replace("-", "_")

    output_path = os.path.join(
        output_folder,
        f"{method_name}_{filter_name}.wav"
    )

    save_audio(filtered_audio, sample_rate, output_path)

    print(f"\nAudio berhasil disimpan di: {output_path}")
    print("\nProgram selesai")


if __name__ == "__main__":
    main()
