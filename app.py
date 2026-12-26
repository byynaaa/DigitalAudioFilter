import streamlit as st
import numpy as np
import os
import tempfile

from audio_processing import load_audio, save_audio
from filter_processing import apply_filter
from visualization import plot_waveform, plot_frequency_spectrum


st.set_page_config(
    page_title="Non-Ideal Digital Audio Filter",
    page_icon="🎧",
    layout="wide"
)

st.title("🎧 Non-Ideal Digital Audio Filter")
st.write(
    "Aplikasi pemrosesan audio digital menggunakan "
    "empat jenis filter Butterworth"
)

st.divider()

# pilihan sumber audio
st.header("1. Audio Source")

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

        audio_path = os.path.join(audio_folder, selected_audio)
        audio, sample_rate = load_audio(audio_path)
        audio_name = selected_audio
    else:
        st.warning(
            "Belum ada audio bawaan. "
            "Masukkan file audio ke folder assets/audio terlebih dahulu"
        )

# proses jika audio tersedia
if audio is not None:
    st.success(f"Audio berhasil dimuat: {audio_name}")

    st.write(f"Sample Rate: {sample_rate} Hz")
    st.write(f"Durasi: {len(audio) / sample_rate:.2f} detik")

    st.audio(audio, sample_rate=sample_rate)

    st.divider()

    # pengaturan filter
    st.header("2. Filter Configuration")

    filter_type = st.selectbox(
        "Pilih jenis filter",
        ["Low-pass", "High-pass", "Band-pass", "Band-stop"]
    )

    order = st.slider(
        "Filter Order",
        min_value=1,
        max_value=10,
        value=4
    )

    nyquist = sample_rate / 2

    if filter_type in ["Low-pass", "High-pass"]:
        cutoff = st.number_input(
            "Cutoff Frequency (Hz)",
            min_value=1.0,
            max_value=float(nyquist - 1),
            value=float(min(1000, nyquist - 1))
        )

    else:
        low = st.number_input(
            "Lower Cutoff (Hz)",
            min_value=1.0,
            max_value=float(nyquist - 2),
            value=float(min(500, nyquist - 2))
        )

        high = st.number_input(
            "Upper Cutoff (Hz)",
            min_value=2.0,
            max_value=float(nyquist - 1),
            value=float(min(3000, nyquist - 1))
        )

        cutoff = [low, high]

    # proses filtering
    if st.button("Apply Filter", type="primary"):
        try:
            if isinstance(cutoff, list) and cutoff[0] >= cutoff[1]:
                st.error("Lower cutoff harus lebih kecil dari upper cutoff")
            else:
                filtered_audio = apply_filter(
                    audio,
                    sample_rate,
                    filter_type,
                    cutoff,
                    order
                )

                st.session_state["filtered_audio"] = filtered_audio
                st.session_state["original_audio"] = audio
                st.session_state["sample_rate"] = sample_rate
                st.session_state["filter_type"] = filter_type

                st.success("Filtering berhasil dilakukan!")

        except Exception as error:
            st.error(f"Terjadi kesalahan: {error}")

    # hasil filtering
    if "filtered_audio" in st.session_state:
        filtered_audio = st.session_state["filtered_audio"]
        original_audio = st.session_state["original_audio"]

        st.divider()
        st.header("3. Filtering Results")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Original Audio")
            st.audio(original_audio, sample_rate=sample_rate)

        with col2:
            st.subheader("Filtered Audio")
            st.audio(filtered_audio, sample_rate=sample_rate)

        st.subheader("Waveform Comparison")

        waveform_fig = plot_waveform(
            original_audio,
            filtered_audio,
            sample_rate
        )

        st.pyplot(waveform_fig)
        import matplotlib.pyplot as plt
        plt.close(waveform_fig)

        st.subheader("Frequency Spectrum Comparison")

        spectrum_fig = plot_frequency_spectrum(
            original_audio,
            filtered_audio,
            sample_rate
        )

        st.pyplot(spectrum_fig)
        plt.close(spectrum_fig)

        # download hasil
        st.subheader("4. Download Result")

        import io
        output_buffer = io.BytesIO()

        import soundfile as sf
        sf.write(
            output_buffer,
            filtered_audio,
            sample_rate,
            format="WAV"
        )

        st.download_button(
            label="Download Filtered Audio",
            data=output_buffer.getvalue(),
            file_name="filtered_audio.wav",
            mime="audio/wav"
        )