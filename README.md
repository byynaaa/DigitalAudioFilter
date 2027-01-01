# 🎧 Digital Audio Filter

**Aplikasi Pemrosesan Audio Digital Menggunakan Ideal dan Non-Ideal Digital Filter**

Digital Audio Filter merupakan project pemrosesan sinyal digital (*Digital Signal Processing/DSP*) untuk menerapkan dan membandingkan dua pendekatan filtering, yaitu **Ideal Filter** dan **Non-Ideal Filter**.

Aplikasi menyediakan empat jenis filter:

- Low-pass
- High-pass
- Band-pass
- Band-stop

Aplikasi berbasis web ini dibuat menggunakan Python dan Streamlit. Pengguna dapat mengunggah audio sendiri atau memilih audio bawaan, menentukan metode serta parameter filter, melihat perbandingan waveform dan frequency spectrum, mendengarkan hasil pemrosesan, serta mengunduh audio hasil filtering.

---

## 1. Informasi Project

| Keterangan | Detail |
|---|---|
| Nama Project | Digital Audio Filter |
| Kategori | Digital Signal Processing |
| Bahasa Pemrograman | Python |
| Metode Filtering | Ideal Filter dan Non-Ideal Filter |
| Jenis Filter | Low-pass, High-pass, Band-pass, Band-stop |
| Platform | Web Application |
| Framework Web | Streamlit |
| Visualisasi | Matplotlib |
| Pengolahan Sinyal | NumPy dan SciPy |
| Audio Processing | Librosa dan SoundFile |
| Sample Rate Target | 44.100 Hz |

## 2. Latar Belakang

Audio merupakan sinyal yang tersusun atas berbagai komponen frekuensi. Dalam suatu rekaman, suara dapat mengandung komponen frekuensi rendah, menengah, maupun tinggi. Digital filtering digunakan untuk mengatur komponen frekuensi tersebut sehingga frekuensi tertentu dapat dilewatkan atau diredam sesuai karakteristik filter.

Project ini menyediakan dua pendekatan filtering. **Ideal Filter** menggunakan pemrosesan pada domain frekuensi dengan Fast Fourier Transform (FFT) dan mask frekuensi berbentuk batas tegas. Sementara itu, **Non-Ideal Filter** menggunakan filter Butterworth yang memiliki daerah transisi sehingga perubahan antara frekuensi yang dilewatkan dan diredam berlangsung secara bertahap.

Kedua pendekatan dapat digunakan untuk mengolah audio dan mengamati perbedaan hasilnya melalui waveform serta frequency spectrum.

## 3. Tujuan Project

1. Mengimplementasikan Ideal Filter dan Non-Ideal Filter pada sinyal audio digital.
2. Menerapkan Low-pass, High-pass, Band-pass, dan Band-stop Filter.
3. Memahami perbedaan karakteristik filter ideal dan non-ideal.
4. Mengamati perubahan sinyal audio pada domain waktu (*time domain*) dan domain frekuensi (*frequency domain*).
5. Memberikan pilihan pengaturan frekuensi cutoff dan parameter filter yang sesuai dengan metode.
6. Membandingkan audio asli dengan audio hasil filtering.
7. Menyediakan fasilitas pemutaran dan pengunduhan audio hasil pemrosesan.

## 4. Metode Filtering

### 4.1 Ideal Filter

Ideal Filter pada project ini diterapkan menggunakan FFT. Sinyal audio diubah ke domain frekuensi, kemudian dikalikan dengan mask frekuensi untuk menentukan komponen yang dilewatkan dan diredam. Setelah itu, Inverse FFT digunakan untuk mengembalikan sinyal ke domain waktu.

Karena mask memiliki batas frekuensi yang tegas, pemisahan frekuensi pada pendekatan ini bersifat tajam secara teoritis. Dalam domain waktu, pemotongan frekuensi yang tajam dapat menimbulkan efek *ringing* pada hasil sinyal.

Empat jenis Ideal Filter yang tersedia:

- **Low-pass:** melewatkan frekuensi di bawah atau sama dengan cutoff.
- **High-pass:** melewatkan frekuensi di atas atau sama dengan cutoff.
- **Band-pass:** melewatkan frekuensi di antara lower cutoff dan upper cutoff.
- **Band-stop:** melewatkan frekuensi di luar rentang lower cutoff dan upper cutoff.

### 4.2 Non-Ideal Filter (Butterworth)

Non-Ideal Filter menggunakan metode Butterworth dari library SciPy. Filter Butterworth memiliki respons yang relatif datar pada passband dan daerah transisi antara frekuensi yang dilewatkan dan diredam.

Perancangan filter dilakukan menggunakan fungsi `butter()` dengan representasi **Second-Order Sections (SOS)**. Filtering diterapkan menggunakan `sosfiltfilt()` untuk pemrosesan maju dan mundur (*forward-backward filtering*), sehingga tidak menghasilkan pergeseran fase bersih secara keseluruhan pada pemrosesan offline.

Empat jenis Non-Ideal Filter yang tersedia:

- **Low-pass:** melewatkan frekuensi rendah dan meredam frekuensi tinggi.
- **High-pass:** melewatkan frekuensi tinggi dan meredam frekuensi rendah.
- **Band-pass:** melewatkan rentang frekuensi tertentu.
- **Band-stop:** meredam rentang frekuensi tertentu.

## 5. Karakteristik Jenis Filter

| Jenis Filter | Frekuensi yang Dilewatkan | Frekuensi yang Diredam |
|---|---|---|
| Low-pass | Di bawah cutoff | Di atas cutoff |
| High-pass | Di atas cutoff | Di bawah cutoff |
| Band-pass | Di antara dua cutoff | Di luar rentang cutoff |
| Band-stop | Di luar rentang cutoff | Di antara dua cutoff |

Untuk Low-pass dan High-pass, pengguna mengatur satu nilai cutoff frequency. Untuk Band-pass dan Band-stop, pengguna mengatur lower cutoff dan upper cutoff, dengan syarat lower cutoff lebih kecil daripada upper cutoff.

**Catatan:** Karakteristik batas frekuensi Ideal Filter dan Non-Ideal Filter berbeda. Ideal Filter menggunakan mask frekuensi dengan batas tegas, sedangkan Butterworth memiliki daerah transisi.

## 6. Teknologi yang Digunakan

| Library / Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| NumPy | Operasi numerik dan pengolahan array audio |
| SciPy | Perancangan dan penerapan Butterworth Filter |
| Matplotlib | Visualisasi waveform dan frequency spectrum |
| Librosa | Resampling audio |
| SoundFile | Membaca dan menyimpan file audio |
| Streamlit | Membangun aplikasi berbasis web |
| Git dan GitHub | Pengelolaan versi dan repository |
| Streamlit Community Cloud | Deployment aplikasi web |

## 7. Alur Kerja Sistem

1. Pengguna membuka aplikasi melalui browser.
2. Pengguna memilih metode **Ideal Filter** atau **Non-Ideal Filter**.
3. Pengguna memilih sumber audio: upload file atau audio bawaan.
4. Sistem membaca file audio.
5. Audio stereo dikonversi menjadi mono.
6. Sample rate disesuaikan menjadi 44.100 Hz apabila diperlukan.
7. Pengguna memilih jenis filter.
8. Pengguna menentukan cutoff frequency sesuai jenis filter.
9. Jika menggunakan Non-Ideal Filter, pengguna juga mengatur filter order.
10. Sistem menerapkan metode filtering yang dipilih.
11. Sistem menampilkan waveform dan frequency spectrum sebelum serta sesudah filtering.
12. Pengguna dapat memutar audio asli dan hasil filtering.
13. Pengguna dapat mengunduh hasil audio dalam format WAV.

## 8. Fitur Aplikasi Web

- **Filter Method:** memilih Ideal Filter atau Non-Ideal Filter.
- **Audio Source:** memilih sumber audio melalui upload file atau audio bawaan.
- **Upload Audio:** mengunggah file audio dari perangkat pengguna.
- **Built-in Audio:** memilih audio yang telah disediakan di dalam project.
- **Filter Type:** memilih Low-pass, High-pass, Band-pass, atau Band-stop.
- **Cutoff Frequency:** mengatur batas frekuensi sesuai jenis filter.
- **Filter Order:** mengatur orde filter pada metode Non-Ideal Butterworth.
- **Waveform Comparison:** membandingkan bentuk gelombang audio asli dan hasil filtering.
- **Frequency Spectrum Comparison:** membandingkan distribusi frekuensi audio asli dan hasil filtering.
- **Audio Playback:** memutar audio asli dan audio hasil filtering.
- **Download Result:** mengunduh audio hasil filtering dalam format WAV.

## 9. Struktur Folder Project

```text
DigitalAudioFilter/
├── assets/
│   └── audio/
│       ├── Sound Test 1.wav
│       ├── Sound Test 2.wav
│       └── Sound Test 3.wav
├── output/
├── app.py
├── main.py
├── audio_processing.py
├── filter_processing.py
├── ideal_filter.py
├── visualization.py
├── test_filter.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Penjelasan File dan Folder

| File / Folder | Fungsi |
|---|---|
| `app.py` | Program utama aplikasi web menggunakan Streamlit |
| `main.py` | Program aplikasi desktop/command-line pendukung project |
| `audio_processing.py` | Mengelola pembacaan, konversi, resampling, dan penyimpanan audio |
| `filter_processing.py` | Mengimplementasikan Non-Ideal Butterworth Filter |
| `ideal_filter.py` | Mengimplementasikan Ideal Filter menggunakan FFT |
| `visualization.py` | Membuat visualisasi waveform dan frequency spectrum |
| `test_filter.py` | File pengujian fungsi filtering |
| `requirements.txt` | Daftar library Python yang dibutuhkan |
| `assets/audio/` | Menyimpan file audio bawaan |
| `output/` | Folder untuk file hasil pemrosesan |
| `.gitignore` | Mengatur file dan folder yang tidak perlu diunggah ke GitHub |
| `README.md` | Dokumentasi project |

## 10. Persyaratan Sistem

Untuk menjalankan project secara lokal, diperlukan:

- Python 3.12 atau versi yang kompatibel.
- pip sebagai pengelola package Python.
- Visual Studio Code atau editor Python lainnya.
- Browser untuk menjalankan aplikasi web.
- Speaker atau headphone untuk mendengarkan hasil pemrosesan.

## 11. Instalasi dan Menjalankan Project

### 11.1 Clone Repository

Buka terminal atau PowerShell, kemudian jalankan:

```bash
git clone https://github.com/byynaaa/DigitalAudioFilter.git
cd DigitalAudioFilter
```

### 11.2 Membuat Virtual Environment

```bash
python -m venv .venv
```

Aktifkan virtual environment pada Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Jika PowerShell menolak aktivasi script, jalankan:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Kemudian aktifkan kembali virtual environment.

### 11.3 Menginstal Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 11.4 Menjalankan Web Application

```bash
streamlit run app.py
```

Setelah berhasil, Streamlit akan menampilkan alamat aplikasi lokal, biasanya:

```text
http://localhost:8501
```

Buka alamat tersebut melalui browser.

## 12. Cara Menggunakan Aplikasi

1. **Buka aplikasi** melalui browser.
2. **Pilih metode filter:** Ideal Filter atau Non-Ideal Filter.
3. **Pilih sumber audio:** upload file sendiri atau pilih audio bawaan.
4. **Pilih jenis filter:** Low-pass, High-pass, Band-pass, atau Band-stop.
5. **Atur cutoff frequency** sesuai jenis filter. Untuk Band-pass dan Band-stop, masukkan lower cutoff dan upper cutoff.
6. **Atur filter order** jika menggunakan Non-Ideal Filter.
7. **Klik Apply Filter** untuk memproses audio.
8. **Amati hasil** melalui audio player, waveform, dan frequency spectrum.
9. **Unduh hasil** melalui tombol download yang tersedia.

Format audio yang dapat dipilih pada aplikasi bergantung pada format yang dikonfigurasi di uploader. File audio bawaan disimpan di folder `assets/audio/`.

## 13. Contoh Parameter Pengujian

Berikut contoh nilai awal yang dapat digunakan. Nilai cutoff harus berada di bawah frekuensi Nyquist, yaitu setengah dari sample rate audio.

| Jenis Filter | Cutoff Frequency | Filter Order Non-Ideal |
|---|---:|---:|
| Low-pass | 1.000 Hz | 4 |
| High-pass | 1.000 Hz | 4 |
| Band-pass | 500–3.000 Hz | 4 |
| Band-stop | 1.000–3.000 Hz | 4 |

Nilai tersebut merupakan contoh konfigurasi, bukan nilai wajib untuk seluruh file audio. Hasil filtering dapat berbeda bergantung pada karakteristik audio dan parameter yang digunakan.

## 14. Analisis Hasil Visualisasi

### 14.1 Waveform

Waveform menggambarkan perubahan amplitudo sinyal audio terhadap waktu. Grafik ini digunakan untuk membandingkan bentuk gelombang audio asli dengan audio setelah filtering. Perubahan waveform dapat menunjukkan perubahan sinyal akibat proses filtering.

### 14.2 Frequency Spectrum

Frequency Spectrum menggambarkan distribusi magnitudo komponen frekuensi pada sinyal audio. Grafik dibuat menggunakan FFT untuk mengamati komponen frekuensi yang dipertahankan atau dilemahkan.

Secara umum:

- Low-pass mengurangi komponen frekuensi tinggi.
- High-pass mengurangi komponen frekuensi rendah.
- Band-pass mempertahankan komponen pada rentang frekuensi tertentu.
- Band-stop mengurangi komponen pada rentang frekuensi tertentu.

Perbandingan hasil Ideal Filter dan Non-Ideal Filter dapat membantu menunjukkan perbedaan batas frekuensi yang tegas pada mask ideal dan daerah transisi pada filter Butterworth.

## 15. Keterbatasan Sistem

1. Sistem menggunakan pemrosesan audio offline, bukan pemrosesan real-time.
2. Audio stereo dikonversi menjadi mono sebelum proses filtering.
3. Audio dengan sample rate berbeda disesuaikan menjadi 44.100 Hz apabila diperlukan.
4. Ideal Filter menggunakan mask frekuensi dengan batas tegas dan dapat menimbulkan efek ringing pada domain waktu.
5. Non-Ideal Filter menggunakan metode Butterworth yang memiliki daerah transisi.
6. `sosfiltfilt()` membutuhkan sinyal dengan panjang yang memadai untuk proses filtering.
7. Hasil filtering bergantung pada karakteristik audio dan parameter yang digunakan.
8. Aplikasi web yang di-host melalui Streamlit Community Cloud memerlukan koneksi internet untuk diakses.

## 16. Akses Aplikasi

### Web Application

[**Buka Digital Audio Filter**](https://nonidealdigitalaudiofiltergit-73xytaen6emwcaq4yqidhx.streamlit.app/)

Aplikasi dapat diakses melalui browser pada komputer, laptop, maupun perangkat seluler selama aplikasi tersedia secara publik dan perangkat terhubung ke internet.

### GitHub Repository

[**DigitalAudioFilter**](https://github.com/byynaaa/DigitalAudioFilter)

Repository digunakan untuk menyimpan source code, dokumentasi, dan file pendukung project. Jika repository diatur sebagai private, akses source code hanya tersedia bagi pengguna yang memiliki izin. Pengaturan akses repository GitHub berbeda dari pengaturan akses aplikasi web di Streamlit.

## 17. Pengembangan Selanjutnya

Beberapa pengembangan yang dapat dilakukan antara lain:

1. Menambahkan visualisasi frequency response untuk setiap filter.
2. Menambahkan pengaturan gain dan parameter filter yang lebih lengkap.
3. Mengembangkan visualisasi agar lebih interaktif.
4. Menambahkan dukungan pemrosesan audio stereo tanpa konversi mono.
5. Mengembangkan pemrosesan audio secara real-time.
6. Menambahkan analisis numerik untuk membandingkan sinyal sebelum dan sesudah filtering.
7. Menambahkan fitur penyimpanan konfigurasi filter.

## 18. Kesimpulan

Digital Audio Filter merupakan aplikasi pemrosesan sinyal digital yang menyediakan dua pendekatan filtering, yaitu Ideal Filter berbasis FFT dan Non-Ideal Filter menggunakan metode Butterworth. Kedua metode mendukung empat jenis filter: Low-pass, High-pass, Band-pass, dan Band-stop.

Melalui aplikasi berbasis web, pengguna dapat memilih audio, menentukan metode serta parameter filtering, kemudian mengamati hasilnya melalui waveform dan frequency spectrum. Audio hasil pemrosesan juga dapat didengarkan dan diunduh dalam format WAV.

Project ini diharapkan dapat membantu memahami penerapan digital filtering serta perbedaan karakteristik filter ideal dan non-ideal dalam pengolahan sinyal audio.

---

**Project:** Digital Audio Filter  
**Category:** Digital Signal Processing  
**Language:** Python  
**Repository:** [https://github.com/byynaaa/DigitalAudioFilter]
