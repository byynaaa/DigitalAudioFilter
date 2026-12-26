import os
import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd

from tkinter import Tk, filedialog

from audio_processing import load_audio, save_audio
from filter_processing import apply_filter
from visualization import plot_waveform, plot_frequency_spectrum


def main():
    print("=" * 50)
    print("       NON-IDEAL DIGITAL AUDIO FILTER")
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

    # membaca audio
    audio, sample_rate = load_audio(file_path)

    print(f"\nFile Audio : {os.path.basename(file_path)}")
    print(f"Sample Rate: {sample_rate} Hz")
    print(f"Durasi     : {len(audio) / sample_rate:.2f} detik")

    # memilih jenis filter
    print("\nPilih Jenis Filter:")
    print("1. Low-pass")
    print("2. High-pass")
    print("3. Band-pass")
    print("4. Band-stop")

    choice = input("\nMasukkan pilihan (1-4): ")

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

    # memasukkan frekuensi cutoff
    if filter_type in ["Low-pass", "High-pass"]:
        cutoff = float(input("Masukkan cutoff frequency (Hz): "))
    else:
        low = float(input("Masukkan lower cutoff (Hz): "))
        high = float(input("Masukkan upper cutoff (Hz): "))

        if low >= high:
            print("Lower cutoff harus lebih kecil dari upper cutoff")
            return

        cutoff = [low, high]

    # memasukkan orde filter
    order = int(input("Masukkan filter order (misalnya 4): "))

    if order < 1:
        print("Filter order minimal 1")
        return

    # proses filtering
    try:
        filtered_audio = apply_filter(
            audio,
            sample_rate,
            filter_type,
            cutoff,
            order
        )
    except ValueError as error:
        print(f"Terjadi kesalahan: {error}")
        return

    print("\nFiltering berhasil dilakukan")

    # menampilkan grafik
    waveform_fig = plot_waveform(
        audio,
        filtered_audio,
        sample_rate
    )

    spectrum_fig = plot_frequency_spectrum(
        audio,
        filtered_audio,
        sample_rate
    )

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

    output_path = os.path.join(
        output_folder,
        f"filtered_{filter_type.lower().replace('-', '_')}.wav"
    )

    save_audio(filtered_audio, sample_rate, output_path)

    print(f"\nAudio berhasil disimpan di: {output_path}")
    print("\nProgram selesai")


if __name__ == "__main__":
    main()