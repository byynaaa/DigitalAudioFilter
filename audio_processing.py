import numpy as np
import soundfile as sf
import librosa


def load_audio(file_path, target_sr=44100):
    audio, sample_rate = sf.read(file_path)

    # mengubah audio stereo menjadi mono
    if audio.ndim > 1:
        audio = np.mean(audio, axis=1)

    # mengubah sample rate jika berbeda
    if sample_rate != target_sr:
        audio = librosa.resample(
            audio,
            orig_sr=sample_rate,
            target_sr=target_sr
        )
        sample_rate = target_sr

    return audio.astype(np.float32), sample_rate


def save_audio(audio, sample_rate, output_path):
    sf.write(output_path, audio, sample_rate)


def get_audio_duration(audio, sample_rate):
    duration = len(audio) / sample_rate
    return duration