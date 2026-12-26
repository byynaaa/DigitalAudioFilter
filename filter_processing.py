import numpy as np
from scipy.signal import butter, sosfiltfilt


def apply_filter(audio, sample_rate, filter_type, cutoff, order=4):
    nyquist = sample_rate / 2

    normalized_cutoff = np.array(cutoff) / nyquist

    if np.any(normalized_cutoff <= 0) or np.any(normalized_cutoff >= 1):
        raise ValueError("Frekuensi cutoff harus berada di antara 0 dan Nyquist")

    if filter_type == "Low-pass":
        btype = "lowpass"

    elif filter_type == "High-pass":
        btype = "highpass"

    elif filter_type == "Band-pass":
        btype = "bandpass"

    elif filter_type == "Band-stop":
        btype = "bandstop"

    else:
        raise ValueError("Jenis filter tidak dikenal")

    sos = butter(
        order,
        normalized_cutoff,
        btype=btype,
        output="sos"
    )

    filtered_audio = sosfiltfilt(sos, audio)

    return filtered_audio