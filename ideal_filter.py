
import numpy as np


def apply_ideal_filter(audio, sample_rate, filter_type, cutoff):
    """
    Menerapkan ideal digital filter menggunakan FFT
    """

    audio = np.asarray(audio, dtype=np.float64)

    if audio.ndim != 1:
        raise ValueError("Audio harus berupa sinyal mono")

    nyquist = sample_rate / 2

    # Membuat sumbu frekuensi
    frequencies = np.fft.rfftfreq(
        len(audio),
        d=1 / sample_rate
    )

    # Mengubah audio ke domain frekuensi
    spectrum = np.fft.rfft(audio)

    # Membuat mask respons frekuensi ideal
    if filter_type == "Low-pass":
        if not 0 < cutoff < nyquist:
            raise ValueError("Cutoff harus berada di antara 0 dan Nyquist")

        mask = frequencies <= cutoff

    elif filter_type == "High-pass":
        if not 0 < cutoff < nyquist:
            raise ValueError("Cutoff harus berada di antara 0 dan Nyquist")

        mask = frequencies >= cutoff

    elif filter_type == "Band-pass":
        low, high = cutoff

        if not 0 < low < high < nyquist:
            raise ValueError("Cutoff harus memenuhi 0 < low < high < Nyquist")

        mask = (frequencies >= low) & (frequencies <= high)

    elif filter_type == "Band-stop":
        low, high = cutoff

        if not 0 < low < high < nyquist:
            raise ValueError("Cutoff harus memenuhi 0 < low < high < Nyquist")

        mask = (frequencies <= low) | (frequencies >= high)

    else:
        raise ValueError("Jenis filter tidak dikenal")

    # Menghilangkan frekuensi yang tidak dilewatkan filter
    filtered_spectrum = spectrum * mask

    # Mengembalikan sinyal ke domain waktu
    filtered_audio = np.fft.irfft(
        filtered_spectrum,
        n=len(audio)
    )

    return filtered_audio.astype(np.float32)
