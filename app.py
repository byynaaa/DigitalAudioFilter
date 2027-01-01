
import streamlit as st
import numpy as np
import os
import tempfile
import io
import soundfile as sf
import matplotlib.pyplot as plt

from audio_processing import load_audio
from filter_processing import apply_filter
from ideal_filter import apply_ideal_filter
from visualization import plot_waveform, plot_frequency_spectrum


st.set_page_config(
    page_title="Digital Audio Filter",
    page_icon="🎧",
    layout="wide"
)

st.title("🎧 Digital Audio Filter")
st.write(
    "Aplikasi pemrosesan audio digital menggunakan "
    "Ideal Filter dan Non-Ideal Filter"
)

st.divider()

# ==========================================
# 1. MEMILIH METODE FILTER
# ==========================================

st.header("1. Filter Method")

filter_method = st.radio(
    "Pilih metode filtering",
    ["Ideal Filter", "Non-Ideal Filter"],
    horizontal=True
)

if filter_method == "Ideal Filter":
    st.info(
        "Ideal Filter menggunakan FFT dengan respons frekuensi "
        "berbentuk persegi dan batas cutoff yang tajam"
    )
else:
    st.info(
        "Non-Ideal Filter menggunakan Butterworth dengan "
        "transisi frekuensi yang lebih bertahap"
    )

# ==========================================
# 2. SUMBER AUDIO
# ==========================================

st.header("2. Audio Source")

audio_source = st.radio(
    "Pilih sumber audio",
    ["Upload Audio", "Built-in Audio"],
    horizontal=True
)

audio = None
sample_rate = None
audio_name = None

if audio_source == "Upload Audio":

    uploaded_file = st.file_uploader(
        "Upload file audio",
        type=["wav", "flac", "ogg"]
    )

    if uploaded_file is not None:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=os.path.splitext(uploaded_file.name)[1]
        ) as temp_file:

            temp_file.write(uploaded_file.getbuffer())
            temp_path = temp_file.name

        try:
            audio, sample_rate = load_audio(temp_path)
            audio_name = uploaded_file.name

        finally:
            os.remove(temp_path)

else:

    audio_folder = "assets/audio"

    audio_files = [
        file for file in os.listdir(audio_folder)
        if file.lower().endswith((".wav", ".flac", ".ogg"))
    ] if os.path.exists(audio_folder) else []

    if audio_files:

        selected_audio = st.selectbox(
            "Pilih audio bawaan",
            audio_files
        )

        audio_path = os.path.join(
            audio_folder,
            selected_audio
        )

        audio, sample_rate = load_audio(audio_path)
        audio_name = selected_audio

    else:
        st.warning(
            "Belum ada audio bawaan. "
            "Masukkan file audio ke folder assets/audio"
        )

# ==========================================
# 3. KONFIGURASI FILTER
# ==========================================

if audio is not None:

    st.success(f"Audio berhasil dimuat: {audio_name}")

    st.write(f"Sample Rate: {sample_rate} Hz")
    st.write(f"Durasi: {len(audio) / sample_rate:.2f} detik")

    st.subheader("Original Audio")
    st.audio(audio, sample_rate=sample_rate)

    st.divider()

    st.header("3. Filter Configuration")

    filter_type = st.selectbox(
        "Pilih jenis filter",
        ["Low-pass", "High-pass", "Band-pass", "Band-stop"]
    )

    nyquist = sample_rate / 2

    if filter_type in ["Low-pass", "High-pass"]:

        cutoff = st.number_input(
            "Cutoff Frequency (Hz)",
            min_value=1.0,
            max_value=float(nyquist - 1),
            value=float(min(1000, nyquist - 1)),
            step=100.0
        )

    else:

        low = st.number_input(
            "Lower Cutoff (Hz)",
            min_value=1.0,
            max_value=float(nyquist - 2),
            value=float(min(500, nyquist - 2)),
            step=100.0
        )

        high = st.number_input(
            "Upper Cutoff (Hz)",
            min_value=2.0,
            max_value=float(nyquist - 1),
            value=float(min(3000, nyquist - 1)),
            step=100.0
        )

        cutoff = [low, high]

    # Filter order hanya untuk Butterworth
    if filter_method == "Non-Ideal Filter":

        order = st.slider(
            "Filter Order",
            min_value=1,
            max_value=10,
            value=4
        )

    else:
        order = None

    # ==========================================
    # 4. PROSES FILTERING
    # ==========================================

    if st.button("Apply Filter", type="primary"):

        try:

            if isinstance(cutoff, list) and cutoff[0] >= cutoff[1]:

                st.error(
                    "Lower cutoff harus lebih kecil dari upper cutoff"
                )

            else:

                if filter_method == "Ideal Filter":

                    filtered_audio = apply_ideal_filter(
                        audio,
                        sample_rate,
                        filter_type,
                        cutoff
                    )

                else:

                    filtered_audio = apply_filter(
                        audio,
                        sample_rate,
                        filter_type,
                        cutoff,
                        order
                    )

                # Simpan hasil berdasarkan metode dan audio
                st.session_state["filtered_audio"] = filtered_audio.copy()
                st.session_state["original_audio"] = audio.copy()
                st.session_state["sample_rate"] = sample_rate
                st.session_state["filter_type"] = filter_type
                st.session_state["filter_method"] = filter_method
                st.session_state["audio_name"] = audio_name

                st.success("Filtering berhasil dilakukan!")

        except Exception as error:

            st.error(f"Terjadi kesalahan: {error}")

# ==========================================
# 5. HASIL FILTERING
# ==========================================

if "filtered_audio" in st.session_state:

    filtered_audio = st.session_state["filtered_audio"]
    original_audio = st.session_state["original_audio"]
    result_sample_rate = st.session_state["sample_rate"]

    # Pastikan hasil yang ditampilkan sesuai pilihan terbaru
    current_result = (
        st.session_state.get("filter_method") == filter_method
        and st.session_state.get("audio_name") == audio_name
        and st.session_state.get("filter_type") == filter_type
    )

    if audio is not None and current_result:

        st.divider()

        st.header("4. Filtering Results")

        st.write(
            f"Metode: {st.session_state['filter_method']}"
        )

        st.write(
            f"Jenis Filter: {st.session_state['filter_type']}"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Original Audio")

            st.audio(
                original_audio,
                sample_rate=result_sample_rate
            )

        with col2:

            st.subheader("Filtered Audio")

            st.audio(
                filtered_audio,
                sample_rate=result_sample_rate
            )

        # Waveform
        st.subheader("Waveform Comparison")

        waveform_fig = plot_waveform(
            original_audio,
            filtered_audio,
            result_sample_rate
        )

        st.pyplot(waveform_fig)
        plt.close(waveform_fig)

        # Frequency Spectrum
        st.subheader("Frequency Spectrum Comparison")

        spectrum_fig = plot_frequency_spectrum(
            original_audio,
            filtered_audio,
            result_sample_rate
        )

        st.pyplot(spectrum_fig)
        plt.close(spectrum_fig)

        # ==========================================
        # 6. DOWNLOAD
        # ==========================================

        st.divider()

        st.header("5. Download Result")

        output_buffer = io.BytesIO()

        sf.write(
            output_buffer,
            filtered_audio,
            result_sample_rate,
            format="WAV"
        )

        output_buffer.seek(0)

        method_name = (
            "ideal"
            if st.session_state["filter_method"] == "Ideal Filter"
            else "non_ideal"
        )

        filter_name = (
            st.session_state["filter_type"]
            .lower()
            .replace("-", "_")
        )

        st.download_button(
            label="Download Filtered Audio",
            data=output_buffer,
            file_name=f"{method_name}_{filter_name}.wav",
            mime="audio/wav"
        )
