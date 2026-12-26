# 🎧 Non-Ideal Digital Audio Filter

**Aplikasi Pemrosesan Audio Digital Menggunakan Empat Jenis Filter Butterworth**

Non-Ideal Digital Audio Filter merupakan project pemrosesan sinyal digital (*Digital Signal Processing/DSP*) yang dirancang untuk menerapkan dan menganalisis empat jenis filter digital, yaitu **Low-pass Filter, High-pass Filter, Band-pass Filter, dan Band-stop Filter**.

Project ini menggunakan bahasa pemrograman Python dengan library SciPy, NumPy, Matplotlib, Librosa, SoundFile, dan Streamlit. Sistem dirancang dalam dua bentuk aplikasi, yaitu aplikasi berbasis web dan aplikasi desktop, sehingga pengguna dapat melakukan proses filtering audio, membandingkan karakteristik sinyal sebelum dan sesudah filtering, mendengarkan hasil pemrosesan, serta menyimpan audio yang telah difilter.

Aplikasi ini juga bertujuan memberikan pemahaman mengenai karakteristik filter digital non-ideal, khususnya bagaimana filter mempertahankan atau melemahkan komponen frekuensi tertentu berdasarkan frekuensi cutoff yang ditentukan.

---

## 1. Informasi Project

| Keterangan | Detail |
|---|---|
| Nama Project | Non-Ideal Digital Audio Filter |
| Kategori | Digital Signal Processing |
| Bahasa Pemrograman | Python |
| Metode Filtering | Butterworth Digital Filter |
| Jenis Filter | Low-pass, High-pass, Band-pass, Band-stop |
| Platform | Web Application dan Desktop Application |
| Framework Web | Streamlit |
| Visualisasi | Matplotlib |
| Pengolahan Sinyal | NumPy dan SciPy |
| Audio Processing | Librosa dan SoundFile |
| Sample Rate Target | 44.100 Hz |

## 2. Latar Belakang

Audio merupakan sinyal yang tersusun atas berbagai komponen frekuensi. Dalam suatu rekaman, suara yang dihasilkan dapat mengandung komponen frekuensi rendah, menengah, maupun tinggi. Tidak semua komponen frekuensi tersebut selalu dibutuhkan dalam suatu proses pengolahan audio.

Digital filtering merupakan salah satu teknik dalam pemrosesan sinyal digital yang digunakan untuk mengatur komponen frekuensi pada suatu sinyal. Melalui proses filtering, frekuensi tertentu dapat dipertahankan, sedangkan frekuensi lainnya dapat dilemahkan sesuai dengan karakteristik filter yang digunakan.

Dalam implementasinya, filter digital tidak selalu memiliki batas pemisahan frekuensi yang benar-benar tajam seperti filter ideal. Filter non-ideal memiliki daerah transisi (*transition band*), sehingga perubahan antara frekuensi yang dilewatkan dan frekuensi yang diredam berlangsung secara bertahap.

Pada project ini digunakan Butterworth Filter sebagai metode perancangan filter digital. Butterworth dipilih karena memiliki karakteristik respons frekuensi yang relatif datar pada passband atau daerah frekuensi yang dilewatkan.

Melalui aplikasi ini, pengguna dapat mengamati pengaruh penggunaan berbagai jenis filter terhadap sinyal audio melalui perbandingan waveform dan frequency spectrum sebelum serta sesudah proses filtering.

## 3. Tujuan Project

Project ini memiliki beberapa tujuan, yaitu:

1. Mengimplementasikan empat jenis filter digital menggunakan metode Butterworth.
2. Memahami karakteristik Low-pass, High-pass, Band-pass, dan Band-stop Filter.
3. Mengamati perubahan sinyal audio pada domain waktu (*time domain*) dan domain frekuensi (*frequency domain*).
4. Memberikan kemampuan kepada pengguna untuk mengatur frekuensi cutoff dan filter order.
5. Membandingkan sinyal audio asli dengan sinyal audio hasil filtering.
6. Mengimplementasikan pemrosesan audio dalam aplikasi berbasis web dan desktop.
7. Menyediakan fasilitas pemutaran dan pengunduhan hasil pemrosesan audio.

## 4. Jenis Filter yang Digunakan

Project ini menggunakan empat jenis filter digital Butterworth.

### 4.1 Low-pass Filter

Low-pass Filter merupakan filter yang melewatkan komponen frekuensi di bawah frekuensi cutoff dan meredam komponen frekuensi di atasnya.

Filter ini dapat digunakan untuk mengurangi komponen frekuensi tinggi pada suatu sinyal audio.

**Parameter:**
- Cutoff Frequency: batas frekuensi yang menjadi acuan proses filtering.
- Filter Order: menentukan karakteristik dan ketajaman transisi filter.

**Contoh pengaturan:** 1.000 Hz dengan filter order 4.

### 4.2 High-pass Filter

High-pass Filter merupakan filter yang melewatkan komponen frekuensi di atas frekuensi cutoff dan meredam komponen frekuensi di bawahnya.

Filter ini dapat digunakan untuk mengurangi komponen frekuensi rendah pada suatu sinyal audio.

**Parameter:**
- Cutoff Frequency: batas frekuensi yang menjadi acuan proses filtering.
- Filter Order: menentukan karakteristik dan ketajaman transisi filter.

**Contoh pengaturan:** 1.000 Hz dengan filter order 4.

### 4.3 Band-pass Filter

Band-pass Filter merupakan filter yang melewatkan komponen frekuensi dalam rentang tertentu dan meredam komponen frekuensi di luar rentang tersebut.

Filter ini menggunakan dua frekuensi cutoff, yaitu lower cutoff dan upper cutoff.

**Parameter:**
- Lower Cutoff: batas bawah rentang frekuensi yang dilewatkan.
- Upper Cutoff: batas atas rentang frekuensi yang dilewatkan.
- Filter Order: menentukan karakteristik transisi filter.

**Contoh pengaturan:** 500–3.000 Hz dengan filter order 4.

### 4.4 Band-stop Filter

Band-stop Filter merupakan filter yang meredam komponen frekuensi dalam rentang tertentu dan melewatkan komponen frekuensi di luar rentang tersebut.

Filter ini juga menggunakan dua frekuensi cutoff.

**Parameter:**
- Lower Cutoff: batas bawah rentang frekuensi yang diredam.
- Upper Cutoff: batas atas rentang frekuensi yang diredam.
- Filter Order: menentukan karakteristik transisi filter.

**Contoh pengaturan:** 1.000–3.000 Hz dengan filter order 4.

### Ringkasan Karakteristik Filter

| Jenis Filter | Frekuensi yang Dilewatkan | Frekuensi yang Diredam |
|---|---|---|
| Low-pass | Di bawah cutoff | Di atas cutoff |
| High-pass | Di atas cutoff | Di bawah cutoff |
| Band-pass | Di antara dua cutoff | Di luar rentang cutoff |
| Band-stop | Di luar rentang cutoff | Di antara dua cutoff |

**Catatan:** Batas cutoff pada filter Butterworth bukan batas pemisahan yang benar-benar tajam. Respons filter berubah secara bertahap pada daerah transisi.

## 5. Metode dan Teknologi

### 5.1 Butterworth Digital Filter

Butterworth merupakan metode perancangan filter yang menghasilkan respons frekuensi dengan karakteristik *maximally flat* pada passband.

Pada project ini, Butterworth digunakan untuk membangun filter digital dengan empat konfigurasi berbeda.

Perancangan filter dilakukan menggunakan fungsi `butter()` dari library SciPy.

### 5.2 Second-Order Sections (SOS)

Filter dirancang menggunakan representasi Second-Order Sections atau SOS.

Representasi ini membagi sistem filter menjadi beberapa bagian orde dua sehingga proses komputasi dapat memiliki stabilitas numerik yang lebih baik, khususnya untuk filter dengan orde lebih tinggi.

### 5.3 Zero-Phase Filtering

Proses filtering dilakukan menggunakan fungsi `sosfiltfilt()` dari SciPy.

Fungsi tersebut menerapkan filtering maju dan mundur (*forward-backward filtering*) sehingga menghasilkan pemrosesan offline dengan fase bersih atau tanpa pergeseran fase bersih secara keseluruhan.

Pendekatan ini sesuai untuk pengolahan audio yang sudah tersedia sebagai file, bukan untuk pemrosesan audio real-time.

### 5.4 Fast Fourier Transform (FFT)

Untuk menganalisis komponen frekuensi pada audio, digunakan Fast Fourier Transform atau FFT.

FFT mengubah representasi sinyal dari domain waktu menjadi domain frekuensi sehingga distribusi magnitudo frekuensi dapat diamati.

Hasil FFT digunakan untuk membuat grafik Frequency Spectrum sebelum dan sesudah filtering.

## 6. Alur Kerja Sistem

Secara umum, sistem bekerja melalui tahapan berikut:

1. Pengguna memilih sumber audio.
2. Sistem membaca file audio yang dipilih.
3. Audio stereo dikonversi menjadi mono.
4. Sample rate audio disesuaikan menjadi 44.100 Hz apabila diperlukan.
5. Pengguna memilih jenis filter yang ingin digunakan.
6. Pengguna menentukan frekuensi cutoff dan filter order.
7. Sistem melakukan proses perancangan Butterworth Filter.
8. Sistem menerapkan filtering terhadap sinyal audio.
9. Sistem menampilkan waveform dan frequency spectrum sebelum serta sesudah filtering.
10. Pengguna dapat memutar audio asli dan hasil filtering.
11. Pengguna dapat mengunduh atau menyimpan hasil audio yang telah diproses.

### Diagram Alur Sistem

```text
             START
               |
               v
        Select Audio Source
               |
               v
          Load Audio
               |
               v
       Audio Preprocessing
       - Convert to Mono
       - Resample to 44.1 kHz
               |
               v
       Select Filter Type
               |
               v
       Set Filter Parameters
       - Cutoff Frequency
       - Filter Order
               |
               v
       Butterworth Filter
               |
               v
        Apply Filtering
               |
               v
       Generate Visualization
       - Waveform
       - Frequency Spectrum
               |
               v
        Play Audio Result
               |
               v
        Save / Download Audio
               |
               v
              END
```

## 7. Fitur Aplikasi

### 7.1 Web Application

Aplikasi berbasis web dibuat menggunakan Streamlit dan dapat diakses melalui browser.

Fitur yang tersedia:

- **Audio Source:** memilih sumber audio melalui upload file atau audio bawaan.
- **Upload Audio:** mengunggah file audio milik pengguna.
- **Built-in Audio:** memilih audio yang telah disediakan di dalam project.
- **Filter Configuration:** memilih jenis filter yang akan digunakan.
- **Filter Order:** mengatur orde filter dari 1 sampai 10.
- **Cutoff Frequency:** menentukan frekuensi cutoff sesuai jenis filter.
- **Waveform Comparison:** membandingkan bentuk gelombang audio asli dan hasil filtering.
- **Frequency Spectrum Comparison:** membandingkan distribusi frekuensi audio asli dan hasil filtering.
- **Audio Playback:** memutar audio asli dan audio hasil filtering.
- **Download Result:** mengunduh audio hasil filtering dalam format WAV.

### 7.2 Desktop Application

Aplikasi desktop dibuat menggunakan Python dengan antarmuka pemilihan file melalui Tkinter dan visualisasi menggunakan Matplotlib.

Fitur yang tersedia:

- Memilih file audio melalui file dialog.
- Memilih empat jenis filter digital.
- Mengatur frekuensi cutoff.
- Mengatur filter order.
- Menampilkan waveform audio asli dan hasil filtering.
- Menampilkan frequency spectrum audio asli dan hasil filtering.
- Memutar audio asli dan hasil filtering.
- Menyimpan hasil filtering dalam format WAV.

## 8. Struktur Folder Project

Berikut merupakan struktur folder utama project:

```text
Non-Ideal-Digital-Audio-Filter/
│
├── assets/
│   └── audio/
│       ├── Sound Test 1.wav
│       ├── Sound Test 2.wav
│       └── Sound Test 3.wav
│
├── output/
│   └── filtered_audio/
│
├── app.py
├── main.py
├── audio_processing.py
├── filter_processing.py
├── visualization.py
├── test_filter.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Penjelasan File

| File / Folder | Fungsi |
|---|---|
| `app.py` | Program utama aplikasi berbasis web menggunakan Streamlit. |
| `main.py` | Program utama aplikasi desktop. |
| `audio_processing.py` | Mengelola pembacaan, konversi, resampling, dan penyimpanan audio. |
| `filter_processing.py` | Mengimplementasikan empat jenis Butterworth Filter. |
| `visualization.py` | Membuat visualisasi waveform dan frequency spectrum. |
| `test_filter.py` | Melakukan pengujian fungsi filtering. |
| `requirements.txt` | Menyimpan daftar library Python yang dibutuhkan. |
| `assets/audio/` | Menyimpan file audio bawaan yang digunakan aplikasi. |
| `output/filtered_audio/` | Menyimpan hasil audio filtering dari aplikasi desktop dan pengujian. |
| `.gitignore` | Mengatur file dan folder yang tidak perlu diunggah ke GitHub. |
| `README.md` | Dokumentasi project. |

## 9. Persyaratan Sistem

Untuk menjalankan project secara lokal, diperlukan:

- Python 3.12 atau versi kompatibel.
- pip sebagai pengelola package Python.
- Visual Studio Code atau editor Python lainnya.
- Browser untuk menjalankan aplikasi web.
- Perangkat audio atau speaker/headphone untuk mendengarkan hasil pemrosesan.

Library utama yang digunakan:

| Library | Kegunaan |
|---|---|
| NumPy | Operasi numerik dan pengolahan array audio. |
| SciPy | Perancangan dan penerapan filter digital. |
| Matplotlib | Visualisasi waveform dan frequency spectrum. |
| Librosa | Resampling audio. |
| SoundFile | Membaca dan menyimpan file audio. |
| Streamlit | Membangun aplikasi berbasis web. |
| SoundDevice | Memutar audio pada aplikasi desktop. |

## 10. Cara Instalasi dan Menjalankan Project

### 10.1 Clone Repository

Buka terminal atau PowerShell, kemudian jalankan:

```bash
git clone https://github.com/byynaaa/NonIdealDigitalAudioFilter.git
```

Masuk ke folder project:

```bash
cd NonIdealDigitalAudioFilter
```

### 10.2 Membuat Virtual Environment

Buat lingkungan Python terpisah menggunakan perintah:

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

### 10.3 Menginstal Dependencies

Pastikan virtual environment sudah aktif, kemudian jalankan:

```bash
python -m pip install --upgrade pip
```

Instal seluruh library utama:

```bash
pip install -r requirements.txt
```

Untuk menjalankan aplikasi desktop, instal tambahan library SoundDevice:

```bash
pip install sounddevice
```

### 10.4 Menjalankan Web Application

Untuk menjalankan aplikasi berbasis web, gunakan:

```bash
streamlit run app.py
```

Setelah proses berhasil, Streamlit akan menampilkan alamat aplikasi lokal, biasanya:

```text
http://localhost:8501
```

Buka alamat tersebut melalui browser untuk menggunakan aplikasi.

### 10.5 Menjalankan Desktop Application

Untuk menjalankan aplikasi desktop, gunakan:

```bash
python main.py
```

Aplikasi akan menampilkan jendela pemilihan file audio. Pilih file audio yang ingin diproses, kemudian ikuti instruksi pada terminal untuk memilih jenis filter dan parameter filtering.

## 11. Cara Menggunakan Web Application

### Langkah 1 — Membuka Aplikasi

Buka link aplikasi web melalui browser:

**[Buka Non-Ideal Digital Audio Filter](MASUKKAN_LINK_STREAMLIT_KAMU)**

Aplikasi dapat digunakan melalui komputer, laptop, maupun perangkat seluler selama tersedia koneksi internet.

### Langkah 2 — Memilih Sumber Audio

Pada bagian **Audio Source**, tersedia dua pilihan:

- **Upload Audio:** mengunggah file audio dari perangkat pengguna.
- **Built-in Audio:** memilih salah satu file audio bawaan yang tersedia di dalam project.

Format audio yang didukung pada aplikasi adalah WAV, FLAC, dan OGG.

### Langkah 3 — Mengatur Filter

Pada bagian **Filter Configuration**, pengguna dapat menentukan:

1. Jenis filter yang ingin digunakan.
2. Filter order.
3. Frekuensi cutoff sesuai jenis filter.

Untuk Low-pass dan High-pass, pengguna menentukan satu nilai cutoff frequency.

Untuk Band-pass dan Band-stop, pengguna menentukan lower cutoff dan upper cutoff. Nilai lower cutoff harus lebih kecil daripada upper cutoff.

### Langkah 4 — Melakukan Filtering

Klik tombol **Apply Filter** untuk memulai proses filtering.

Sistem akan memproses sinyal audio menggunakan konfigurasi Butterworth Filter yang telah dipilih.

### Langkah 5 — Mengamati Hasil Filtering

Pada bagian **Filtering Results**, pengguna dapat melihat:

- Audio asli.
- Audio hasil filtering.
- Waveform Comparison.
- Frequency Spectrum Comparison.

Kedua grafik digunakan untuk mengamati perubahan karakteristik sinyal sebelum dan sesudah proses filtering.

### Langkah 6 — Mendengarkan dan Mengunduh Hasil

Pengguna dapat memutar audio asli dan audio hasil filtering melalui pemutar audio yang tersedia.

Untuk menyimpan hasilnya, klik tombol **Download Filtered Audio**.

File hasil filtering akan diunduh dalam format WAV.

## 12. Contoh Parameter Pengujian

Berikut merupakan konfigurasi awal yang dapat digunakan untuk menguji setiap jenis filter.

| Jenis Filter | Cutoff Frequency | Filter Order |
|---|---:|---:|
| Low-pass | 1.000 Hz | 4 |
| High-pass | 1.000 Hz | 4 |
| Band-pass | 500–3.000 Hz | 4 |
| Band-stop | 1.000–3.000 Hz | 4 |

Parameter tersebut merupakan contoh konfigurasi pengujian, bukan nilai yang wajib digunakan untuk seluruh file audio.

Hasil filtering dapat berbeda tergantung karakteristik sinyal audio yang digunakan.

## 13. Analisis Hasil Visualisasi

Project ini menyediakan dua bentuk visualisasi utama.

### 13.1 Waveform

Waveform menggambarkan perubahan amplitudo sinyal audio terhadap waktu.

Melalui grafik ini, pengguna dapat membandingkan bentuk gelombang audio asli dengan audio setelah filtering.

Perubahan bentuk waveform dapat menunjukkan adanya perubahan komponen sinyal akibat proses filtering.

### 13.2 Frequency Spectrum

Frequency Spectrum menggambarkan distribusi magnitudo komponen frekuensi pada sinyal audio.

Grafik ini dibuat menggunakan FFT dan digunakan untuk mengamati frekuensi yang dipertahankan atau dilemahkan oleh filter.

Contohnya:

- Low-pass cenderung mengurangi magnitudo komponen frekuensi tinggi.
- High-pass cenderung mengurangi magnitudo komponen frekuensi rendah.
- Band-pass cenderung mempertahankan komponen pada rentang frekuensi tertentu.
- Band-stop cenderung mengurangi komponen pada rentang frekuensi tertentu.

Dengan membandingkan kedua grafik, pengguna dapat memahami pengaruh konfigurasi filter terhadap sinyal audio.

## 14. Pengujian Sistem

Pengujian dilakukan untuk memastikan setiap jenis filter dapat diterapkan terhadap sinyal audio dan menghasilkan file audio yang dapat digunakan.

Empat jenis filter yang diuji adalah:

1. Low-pass Filter dengan cutoff 1.000 Hz dan order 4.
2. High-pass Filter dengan cutoff 1.000 Hz dan order 4.
3. Band-pass Filter dengan rentang 500–3.000 Hz dan order 4.
4. Band-stop Filter dengan rentang 1.000–3.000 Hz dan order 4.

Pengujian dilakukan melalui file `test_filter.py` dengan memanfaatkan fungsi pada `audio_processing.py`, `filter_processing.py`, dan `visualization.py`.

Hasil pengujian disimpan pada folder `output/filtered_audio/`.

Keberhasilan pengujian dilihat dari:
- Audio berhasil dimuat.
- Proses filtering dapat dijalankan.
- Grafik waveform berhasil ditampilkan.
- Grafik frequency spectrum berhasil ditampilkan.
- File hasil filtering berhasil disimpan.

## 15. Keterbatasan Sistem

Beberapa batasan implementasi project ini adalah:

1. Sistem menggunakan pemrosesan audio offline, bukan pemrosesan real-time.
2. Audio stereo dikonversi menjadi mono sebelum proses filtering.
3. Audio dengan sample rate berbeda akan disesuaikan menjadi 44.100 Hz.
4. Filter menggunakan metode Butterworth dengan karakteristik filter non-ideal.
5. Proses `sosfiltfilt()` membutuhkan sinyal dengan panjang yang memadai untuk proses filtering.
6. Hasil filtering bergantung pada karakteristik audio dan parameter yang digunakan.
7. Aplikasi web memerlukan koneksi internet ketika diakses melalui layanan Streamlit Community Cloud.

## 16. Teknologi yang Digunakan

- **Python:** bahasa pemrograman utama.
- **NumPy:** pengolahan data numerik.
- **SciPy:** perancangan dan pemrosesan filter digital.
- **Librosa:** pengolahan dan resampling audio.
- **SoundFile:** pembacaan dan penyimpanan file audio.
- **Matplotlib:** pembuatan grafik.
- **Streamlit:** pengembangan aplikasi web.
- **Tkinter:** pemilihan file pada aplikasi desktop.
- **SoundDevice:** pemutaran audio pada aplikasi desktop.
- **Git dan GitHub:** pengelolaan versi dan penyimpanan repository.
- **Streamlit Community Cloud:** deployment aplikasi web.

## 17. Akses Aplikasi

### Web Application

Aplikasi dapat diakses melalui tautan berikut:

**[Non-Ideal Digital Audio Filter — Web Application](MASUKKAN_LINK_STREAMLIT_KAMU)**

Aplikasi web dapat digunakan tanpa melakukan instalasi Python selama link aplikasi dapat diakses secara publik.

### GitHub Repository

Repository project:

**https://github.com/byynaaa/NonIdealDigitalAudioFilter**

Repository GitHub digunakan untuk menyimpan source code, dokumentasi, dan file pendukung project.

**Catatan akses:** Repository GitHub saat ini menggunakan pengaturan private. Oleh karena itu, akses terhadap source code repository dibatasi untuk pengguna yang memiliki izin. Pengaturan akses aplikasi web di Streamlit dapat berbeda dari pengaturan akses repository GitHub.

## 18. Pengembangan Selanjutnya

Beberapa pengembangan yang dapat dilakukan untuk meningkatkan kemampuan aplikasi antara lain:

1. Menambahkan visualisasi respons frekuensi (*frequency response*) dari setiap filter.
2. Menambahkan pengaturan gain dan parameter filter yang lebih lengkap.
3. Mengembangkan tampilan visualisasi agar lebih interaktif.
4. Menambahkan dukungan pemrosesan audio stereo tanpa konversi mono.
5. Mengembangkan pemrosesan audio secara real-time.
6. Menambahkan analisis numerik untuk membandingkan sinyal sebelum dan sesudah filtering.
7. Menambahkan fitur penyimpanan konfigurasi filter.

## 19. Kesimpulan

Non-Ideal Digital Audio Filter merupakan aplikasi pemrosesan sinyal digital yang mengimplementasikan empat jenis filter Butterworth, yaitu Low-pass, High-pass, Band-pass, dan Band-stop.

Melalui aplikasi berbasis web dan desktop, pengguna dapat memproses file audio dengan menentukan jenis filter, frekuensi cutoff, serta filter order.

Hasil pemrosesan dapat diamati melalui perbandingan waveform dan frequency spectrum, didengarkan secara langsung, serta disimpan dalam format WAV.

Project ini diharapkan dapat membantu memahami penerapan digital filtering serta karakteristik filter non-ideal dalam pengolahan sinyal audio.

---

**Project:** Non-Ideal Digital Audio Filter  
**Category:** Digital Signal Processing  
**Language:** Python  
**Repository:** https://github.com/byynaaa/NonIdealDigitalAudioFilter