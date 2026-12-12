# [G] MODUL: mengimpor library supaya fungsinya bisa dipakai
import streamlit as st           # modul eksternal: membuat tampilan web
from datetime import date        # modul bawaan Python: mengambil tanggal hari ini
import base64                    # modul bawaan: mengubah file gambar menjadi teks agar bisa dipasang di CSS
from pathlib import Path         # modul bawaan: menunjuk lokasi folder assets di samping app.py
from contextlib import nullcontext   # modul bawaan: wadah kosong untuk halaman tanpa kotak latar

# ==========================================================
# NUTRIFIT - KALKULATOR GIZI & WORKOUT
# Proyek Mata Kuliah: Dasar Pemrograman (Python + Streamlit)
# Jalankan: streamlit run app.py
#
# PETA MATERI DASAR PEMROGRAMAN (cari tanda [A]-[G] di bawah):
#   [A] Tipe data & Variabel      [B] String, Bilangan & Operator
#   [C] Seleksi Kondisi (percabangan)   [D] Perulangan
#   [E] List dan Tuple            [F] Fungsi
#   [G] Modul & Eksepsi
# ==========================================================

st.set_page_config(page_title="NutriFit | Gizi & Workout", page_icon="🥗",
                   layout="wide", initial_sidebar_state="collapsed")

# ------------------------- KONSTANTA -----------------------

# [A] VARIABEL & TIPE DATA: GOALS adalah variabel bertipe list yang isinya string (teks)
# [E] LIST: kumpulan data berurutan yang bisa diubah; diakses dengan indeks, contoh GOALS[0]
GOALS = ["Menurunkan Berat Badan", "Menjaga Berat Badan", "Menaikkan Berat Badan"]
# [A] DICTIONARY: pasangan kunci -> nilai; kunci bertipe string, nilai bertipe float (desimal)
ACTIVITY_LEVELS = {
    "Jarang olahraga": 1.2,
    "Ringan (1–3 hari/minggu)": 1.375,
    "Sedang (3–5 hari/minggu)": 1.55,
    "Aktif (6–7 hari/minggu)": 1.725,
    "Sangat aktif": 1.9,
}
# [E] LIST berisi string; [A] variabel bertipe list (MEALS, DAYS, PAGES)
MEALS = ["Sarapan", "Makan siang", "Makan malam", "Camilan"]
DAYS = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
PAGES = ["Beranda", "Profile & Target", "Catatan Makanan", "Workout Planner", "Panduan Gerakan", "Tentang"]
# [A] STRING: tiga variabel teks berisi kode warna, diisi sekaligus dalam satu baris
C_PROT, C_KARB, C_LEM = "#D9482B", "#E8A317", "#2F7FB5"

# Data makanan per porsi: (nama, kategori, takaran, kkal, protein g, karbo g, lemak g)
# Nilai adalah perkiraan rata-rata; takaran sebenarnya bisa berbeda.
# [E] LIST berisi TUPLE: setiap makanan adalah tuple (isinya tetap, tidak bisa diubah),
#     lalu semua tuple dikumpulkan dalam satu list bernama FOODS
# [A] Tipe data campuran dalam satu tuple: str (nama), int (kalori), float (protein, lemak)
FOODS = [
    ("Nasi putih", "Makanan pokok", "1 centong (100 g)", 130, 2.7, 28, 0.3),
    ("Nasi merah", "Makanan pokok", "1 centong (100 g)", 111, 2.6, 23, 0.9),
    ("Roti tawar", "Makanan pokok", "1 lembar (30 g)", 80, 2.5, 15, 1),
    ("Oatmeal", "Makanan pokok", "1 mangkuk (40 g kering)", 150, 5, 27, 3),
    ("Kentang rebus", "Makanan pokok", "1 buah sedang (150 g)", 130, 3, 30, 0.2),
    ("Ubi rebus", "Makanan pokok", "1 buah sedang (150 g)", 115, 1.8, 27, 0.2),
    ("Lontong", "Makanan pokok", "1 potong (100 g)", 90, 1.8, 20, 0.2),
    ("Dada ayam rebus/panggang", "Lauk", "1 potong (100 g)", 165, 31, 0, 3.6),
    ("Ayam goreng (paha)", "Lauk", "1 potong (90 g)", 250, 20, 5, 16),
    ("Telur rebus", "Lauk", "1 butir", 78, 6.3, 0.6, 5.3),
    ("Telur dadar", "Lauk", "1 butir", 110, 6.5, 0.7, 8.5),
    ("Ikan bakar/kukus", "Lauk", "1 potong (100 g)", 140, 24, 0, 4),
    ("Lele goreng", "Lauk", "1 potong (100 g)", 230, 19, 3, 15),
    ("Tempe goreng", "Lauk", "1 potong (40 g)", 110, 6, 4, 8),
    ("Tempe kukus", "Lauk", "1 potong (50 g)", 100, 10, 4.5, 5.5),
    ("Tahu goreng", "Lauk", "1 potong (40 g)", 75, 4.5, 2, 5.5),
    ("Rendang sapi", "Lauk", "1 potong (50 g)", 160, 13, 2, 11),
    ("Sate ayam + bumbu kacang", "Lauk", "5 tusuk", 230, 17, 8, 14),
    ("Sayur bening", "Sayur", "1 mangkuk (150 g)", 35, 2, 6, 0.5),
    ("Tumis kangkung", "Sayur", "1 porsi (100 g)", 90, 3, 6, 6),
    ("Brokoli kukus", "Sayur", "1 porsi (100 g)", 35, 2.4, 7, 0.4),
    ("Pisang", "Buah", "1 buah sedang", 90, 1.1, 23, 0.3),
    ("Apel", "Buah", "1 buah (150 g)", 80, 0.4, 21, 0.3),
    ("Jeruk", "Buah", "1 buah (130 g)", 60, 1.2, 15, 0.2),
    ("Pepaya", "Buah", "1 potong (150 g)", 65, 1, 16, 0.3),
    ("Alpukat", "Buah", "1/2 buah (100 g)", 160, 2, 9, 15),
    ("Susu sapi", "Minuman", "1 gelas (200 ml)", 130, 6.5, 10, 7),
    ("Susu rendah lemak", "Minuman", "1 gelas (200 ml)", 100, 7, 10, 3),
    ("Susu kedelai", "Minuman", "1 gelas (200 ml)", 90, 7, 4, 4),
    ("Yogurt tawar", "Minuman", "1 cup (150 g)", 90, 5, 7, 5),
    ("Teh manis", "Minuman", "1 gelas (250 ml)", 100, 0, 25, 0),
    ("Kopi hitam tanpa gula", "Minuman", "1 cangkir", 5, 0.3, 0, 0),
    ("Kacang tanah sangrai", "Camilan", "1 genggam (30 g)", 170, 7.5, 5, 14),
    ("Selai kacang", "Camilan", "1 sdm (16 g)", 95, 4, 3, 8),
    ("Gorengan (bakwan)", "Camilan", "1 buah (50 g)", 130, 2, 13, 8),
    ("Nasi goreng", "Masakan jadi", "1 piring (250 g)", 450, 12, 62, 17),
    ("Mie ayam", "Masakan jadi", "1 mangkuk", 480, 18, 66, 16),
    ("Soto ayam (tanpa nasi)", "Masakan jadi", "1 mangkuk (350 g)", 220, 17, 12, 11),
    ("Bubur ayam", "Masakan jadi", "1 mangkuk (250 g)", 300, 10, 45, 8),
    ("Bakso sapi (tanpa mie)", "Masakan jadi", "5 butir", 220, 12, 15, 12),
    ("Gado-gado", "Masakan jadi", "1 piring (250 g)", 330, 13, 32, 17),
    ("Mie instan goreng", "Masakan jadi", "1 bungkus (85 g)", 380, 8, 54, 14),
]
# [E] LIST kategori makanan
FOOD_CATS = ["Makanan pokok", "Lauk", "Sayur", "Buah", "Minuman", "Camilan", "Masakan jadi"]
# [D] PERULANGAN (dictionary comprehension) + [B] f-string: membuat kamus label -> data makanan
FOOD_BY_LABEL = {f"{f[0]} — {f[2]}": f for f in FOODS}

# [A] VARIABEL bertipe string diisi sekaligus (dua nama alat)
A_DB, A_BK = "Dumbbell / botol air berisi", "Sepeda"
# Gerakan: (nama, kategori, tag risiko, alat, langkah dipisah ';', tips)
_EX = [
    ("Jalan cepat", "Cardio", (), None, "Berdiri tegak, pandangan ke depan;Ayunkan lengan santai, langkah sedang-cepat;Napas teratur, masih bisa bicara kalimat pendek", "Mulai 20 menit, tambah 5 menit tiap minggu."),
    ("Jogging ringan", "Cardio", ("impact", "lutut"), None, "Mulai dengan jalan cepat 3 menit;Lari pelan dengan langkah pendek, mendarat di tengah telapak kaki;Selingi jalan bila napas terlalu berat", "Pakai sepatu yang empuk."),
    ("Bersepeda santai", "Cardio", (), A_BK, "Atur sadel setinggi pinggul;Kayuh stabil dengan putaran ringan;Jaga punggung tetap lurus", "Pilih jalur datar saat awal."),
    ("Jumping jack", "Cardio", ("impact", "lutut"), None, "Berdiri tegak, kaki rapat;Lompat sambil membuka kaki dan mengangkat tangan;Lompat kembali ke posisi awal, ulangi ritmis", "Mendarat lembut dengan lutut sedikit ditekuk."),
    ("Shadow boxing", "Cardio", (), None, "Kaki selebar bahu, lutut sedikit ditekuk;Pukulan lurus bergantian ke depan sambil memutar pinggul;Tambah gerak menghindar ke kiri-kanan", "Cardio tanpa lompatan, cocok untuk ruang sempit."),
    ("Naik-turun tangga", "Cardio", ("lutut",), None, "Naik satu anak tangga per langkah dengan telapak kaki penuh;Turun perlahan dan terkontrol;Pegang pegangan tangga bila perlu", "Ritme santai selama 10–20 menit sudah cukup."),
    ("Squat", "Kaki", ("lutut",), None, "Kaki selebar bahu, ujung kaki sedikit keluar;Tekuk lutut dan dorong pinggul ke belakang seperti duduk;Turun sampai paha sejajar lantai, dorong tumit untuk berdiri", "Lutut searah ujung kaki, punggung tetap lurus."),
    ("Goblet squat", "Kaki", ("lutut",), A_DB, "Peluk beban di depan dada;Turun seperti squat dengan siku di dalam lutut;Dorong tumit untuk berdiri", "Beban di dada membantu badan tetap tegak."),
    ("Lunges", "Kaki", ("lutut",), None, "Berdiri tegak, langkahkan satu kaki ke depan;Turunkan lutut belakang hampir menyentuh lantai;Dorong kaki depan untuk kembali, ganti sisi", "Lutut depan tidak melewati ujung kaki."),
    ("Glute bridge", "Kaki", (), None, "Telentang, lutut ditekuk, telapak kaki di lantai;Angkat pinggul sampai bahu-pinggul-lutut sejajar;Tahan 1–2 detik, turunkan perlahan", "Kencangkan bokong di puncak gerakan."),
    ("Calf raise", "Kaki", (), None, "Berdiri tegak, berpegangan dinding bila perlu;Angkat tumit setinggi mungkin;Turun perlahan", "Tahan sebentar di puncak."),
    ("Romanian deadlift", "Kaki", ("punggung",), A_DB, "Pegang beban di depan paha, lutut sedikit ditekuk;Dorong pinggul ke belakang, beban meluncur di sepanjang kaki;Berdiri sambil mengencangkan bokong", "Punggung tetap lurus, jangan membungkuk."),
    ("Wall push-up", "Dorong", (), None, "Hadap dinding, tangan setinggi dada selebar bahu;Tekuk siku hingga dada mendekati dinding;Dorong kembali", "Ramah pemula; mundurkan kaki agar lebih berat."),
    ("Push-up miring", "Dorong", ("pergelangan", "bahu"), None, "Letakkan tangan di meja atau kursi yang stabil;Badan lurus dari kepala sampai tumit;Turunkan dada ke tepi, lalu dorong kembali", "Semakin rendah tumpuan, semakin berat."),
    ("Push-up", "Dorong", ("pergelangan", "bahu"), None, "Tangan sedikit lebih lebar dari bahu, badan lurus;Turunkan dada hampir menyentuh lantai;Dorong kembali tanpa mengangkat pinggul", "Boleh dengan lutut di lantai dulu."),
    ("Dumbbell shoulder press", "Dorong", ("bahu",), A_DB, "Berdiri atau duduk, beban setinggi bahu;Dorong ke atas sampai lengan hampir lurus;Turunkan perlahan", "Jangan melengkungkan punggung bawah."),
    ("Superman", "Tarik", ("punggung",), None, "Telungkup, lengan lurus ke depan;Angkat tangan dan kaki sedikit dari lantai;Tahan 2 detik, turunkan perlahan", "Pandangan ke lantai agar leher netral."),
    ("Row dengan ransel", "Tarik", ("punggung",), None, "Pegang ransel berisi buku, badan condong dengan punggung lurus;Tarik ransel ke arah perut;Turunkan perlahan", "Jepit tulang belikat di puncak tarikan."),
    ("Dumbbell row", "Tarik", ("punggung",), A_DB, "Satu tangan dan lutut bertumpu di kursi, tangan lain memegang beban;Tarik beban ke arah pinggul;Turunkan perlahan, ganti sisi", "Siku dekat badan."),
    ("Biceps curl", "Tarik", (), A_DB, "Berdiri, beban di samping paha, telapak menghadap depan;Tekuk siku hingga beban mendekati bahu;Turunkan perlahan", "Siku tetap di samping badan."),
    ("Plank", "Core", ("bahu",), None, "Tumpu pada siku dan ujung kaki;Badan lurus dari kepala sampai tumit, perut kencang;Tahan sambil bernapas biasa", "Mulai 20 detik; jangan biarkan pinggul turun."),
    ("Dead bug", "Core", (), None, "Telentang, lengan lurus ke atas, lutut 90°;Turunkan satu tangan dan kaki berlawanan perlahan;Kembali, ganti sisi", "Punggung bawah tetap menempel di lantai."),
    ("Bird-dog", "Core", ("pergelangan", "lutut"), None, "Merangkak, tangan di bawah bahu;Luruskan satu tangan dan kaki berlawanan;Tahan 2 detik, ganti sisi", "Jaga pinggul tidak bergoyang."),
    ("Crunch", "Core", ("punggung",), None, "Telentang, lutut ditekuk, tangan di samping kepala;Angkat bahu dari lantai dengan mengencangkan perut;Turunkan perlahan", "Jangan menarik leher dengan tangan."),
    ("Peregangan hamstring", "Mobilitas", (), None, "Duduk, satu kaki lurus, satu ditekuk;Condongkan badan ke kaki lurus dengan punggung lurus;Tahan 30 detik, ganti sisi", "Rasakan tarikan, bukan nyeri."),
    ("Cat-cow", "Mobilitas", ("pergelangan", "lutut"), None, "Merangkak, tangan di bawah bahu;Lengkungkan punggung ke atas sambil menghembus napas;Turunkan perut, angkat dada sambil menarik napas", "Gerak perlahan mengikuti napas."),
    ("Peregangan pinggul", "Mobilitas", ("lutut",), None, "Berlutut dengan satu kaki di depan;Dorong pinggul maju perlahan;Tahan 30 detik, ganti sisi", "Alasi lutut dengan bantal."),
    ("Peregangan dada & bahu", "Mobilitas", ("bahu",), None, "Berdiri, kaitkan jari di belakang punggung;Luruskan lengan dan angkat sedikit sambil membuka dada;Tahan 30 detik", "Bahu jangan naik ke telinga."),
]
# [D] PERULANGAN (list comprehension) + [E] TUPLE di-unpack: [B] .split(';') memecah string langkah jadi list
EXERCISES = [dict(nama=n, kat=k, tags=t, alat=a, cara=c.split(";"), tips=tp) for n, k, t, a, c, tp in _EX]
# [E] LIST kategori gerakan
KATEGORI = ["Cardio", "Kaki", "Dorong", "Tarik", "Core", "Mobilitas"]
# [A] DICTIONARY: kondisi tubuh (string) -> tag risiko (string)
KONDISI = {
    "Lutut sensitif": "lutut",
    "Pergelangan tangan sakit": "pergelangan",
    "Punggung bawah sensitif": "punggung",
    "Bahu sensitif": "bahu",
    "Tidak bisa gerakan lompat / berisik": "impact",
}
# [A] DICTIONARY bersarang: tiap intensitas berisi dictionary dengan tipe int dan string
INTENSITAS = {
    "Ringan": dict(set=2, reps="10–12", rest=60, cardio=20, rpe="Skala 3–4 dari 10: napas sedikit lebih cepat, masih lancar mengobrol."),
    "Sedang": dict(set=3, reps="10–15", rest=45, cardio=30, rpe="Skala 5–6 dari 10: napas lebih berat, hanya bisa bicara kalimat pendek."),
    "Berat": dict(set=4, reps="12–15", rest=30, cardio=40, rpe="Skala 7–8 dari 10: napas berat. Pilih ini hanya jika sudah terbiasa berolahraga."),
}
# [E] DICTIONARY berisi LIST of TUPLE: (kategori, jumlah gerakan)
SESI = {
    "Full body": [("Kaki", 2), ("Dorong", 1), ("Tarik", 1), ("Core", 1)],
    "Tubuh atas": [("Dorong", 2), ("Tarik", 2), ("Core", 1)],
    "Tubuh bawah & core": [("Kaki", 3), ("Core", 2)],
    "Cardio": [("Cardio", 1)],
    "Pemulihan": [("Mobilitas", 4)],
}
# [A] VARIABEL string: singkatan nama sesi latihan
FB, AT, BW, CD, PM = "Full body", "Tubuh atas", "Tubuh bawah & core", "Cardio", "Pemulihan"
# [E] DICTIONARY bersarang berisi LIST: urutan sesi latihan per tujuan dan jumlah hari
TEMPLATE = {
    GOALS[0]: {2: [FB, CD], 3: [FB, CD, FB], 4: [AT, CD, BW, CD], 5: [AT, CD, BW, CD, FB], 6: [AT, CD, BW, CD, FB, PM]},
    GOALS[1]: {2: [FB, CD], 3: [FB, CD, FB], 4: [AT, BW, CD, FB], 5: [AT, BW, CD, FB, PM], 6: [AT, BW, CD, AT, BW, PM]},
    GOALS[2]: {2: [FB, FB], 3: [FB, FB, FB], 4: [AT, BW, AT, BW], 5: [AT, BW, PM, AT, BW], 6: [AT, BW, AT, BW, CD, PM]},
}
# [E] DICTIONARY berisi LIST indeks hari latihan
SPREAD = {2: [0, 3], 3: [0, 2, 4], 4: [0, 1, 3, 4], 5: [0, 1, 3, 4, 5], 6: [0, 1, 2, 3, 4, 5]}
# [A] DICTIONARY: kunci string dari GOALS, nilai string
GOAL_TIPS = {
    GOALS[0]: "Fokus: defisit kalori kecil dan konsisten (sekitar 300 kkal di bawah kebutuhan). Latihan beban menjaga otot, cardio membantu membakar energi. Target aman sekitar 0,25–0,5 kg per minggu.",
    GOALS[1]: "Fokus: konsisten. Kalori sama dengan kebutuhan harian; campuran latihan beban dan cardio menjaga kebugaran.",
    GOALS[2]: "Fokus: surplus kalori kecil (sekitar 250 kkal) dan latihan beban dengan beban yang naik bertahap. Cardio dibuat ringan agar energi tidak terbuang. Cukupi protein dan tidur 7–9 jam.",
}

# ---------------------- FUNGSI PERHITUNGAN -----------------

# [F] FUNGSI: dibuat dengan def, punya parameter (berat, tinggi_cm), dan mengembalikan hasil dengan return
def hitung_bmi(berat, tinggi_cm):
    """Menghitung Body Mass Index (BMI/IMT)."""
    # [B] OPERATOR aritmatika: / (bagi) dan ** (pangkat) pada bilangan desimal
    return berat / ((tinggi_cm / 100) ** 2)


def kategori_bmi(bmi):
    """Menentukan kategori BMI berdasarkan batas dewasa umum."""
    # [C] SELEKSI KONDISI: if - elif - else dengan operator perbandingan (<)
    if bmi < 18.5:
        return "Berat badan kurang", "Tingkatkan asupan secara bertahap."
    elif bmi < 25:
        return "Berat badan normal", "Pertahankan kebiasaan sehat."
    elif bmi < 30:
        return "Berat badan berlebih", "Pertimbangkan pola hidup lebih aktif."
    return "Obesitas", "Pertimbangkan konsultasi dengan tenaga kesehatan."


def hitung_bmr(jenis_kelamin, berat, tinggi, usia):
    """Estimasi BMR dengan rumus Mifflin-St Jeor."""
    # [B] OPERATOR: * (kali), + (tambah), - (kurang) untuk rumus Mifflin-St Jeor
    dasar = (10 * berat) + (6.25 * tinggi) - (5 * usia)
    # [C] SELEKSI KONDISI versi satu baris (if-else), memakai operator perbandingan ==
    return dasar + 5 if jenis_kelamin == "Laki-laki" else dasar - 161


# [F] FUNGSI dengan parameter dan return; [B] operator * (kali)
def hitung_tdee(bmr, faktor_aktivitas):
    """Estimasi kebutuhan kalori harian."""
    return bmr * faktor_aktivitas


# [F] FUNGSI; [C] SELEKSI KONDISI if-elif-else + operator == (bandingkan tujuan)
def tentukan_target_kalori(tdee, tujuan, jenis_kelamin):
    """Target kalori sesuai tujuan, dengan batas bawah agar tetap aman."""
    if tujuan == GOALS[0]:
        target = tdee - 300
    elif tujuan == GOALS[2]:
        target = tdee + 250
    else:
        target = tdee
    batas = 1500 if jenis_kelamin == "Laki-laki" else 1200
    return max(target, batas) if tujuan == GOALS[0] else target


# [F] FUNGSI; [B] operator *, /, -, dan fungsi max() pada bilangan desimal
def hitung_makro(kalori, tujuan, berat):
    """Estimasi protein, karbohidrat, dan lemak (gram)."""
    protein = berat * (1.4 if tujuan == GOALS[1] else 1.6)
    lemak = (kalori * 0.27) / 9
    karbo = (kalori - protein * 4 - lemak * 9) / 4
    return max(protein, 0), max(karbo, 0), max(lemak, 0)


# [F] FUNGSI validasi
def validasi_input(usia, berat, tinggi):
    """Memeriksa input agar perhitungan tidak memakai data tidak valid."""
    # [C] SELEKSI KONDISI dengan operator logika "or"
    # [G] EKSEPSI: raise ValueError sengaja memunculkan error jika input tidak valid
    if usia < 18 or usia > 100:
        raise ValueError("Usia harus berada pada rentang 18–100 tahun.")
    if berat <= 0 or berat > 300:
        raise ValueError("Berat badan harus lebih dari 0 dan maksimal 300 kg.")
    if tinggi <= 0 or tinggi > 250:
        raise ValueError("Tinggi badan harus lebih dari 0 dan maksimal 250 cm.")
    return True


# [F] FUNGSI pemformat angka
def format_angka(nilai):
    # [B] STRING: f-string untuk menyisipkan angka ke teks, .replace() untuk mengganti karakter
    return f"{nilai:,.0f}".replace(",", ".")


# [F] FUNGSI; [A] DICTIONARY berisi LIST of TUPLE (waktu makan, menu)
def buat_rekomendasi_makan(tujuan):
    """Contoh pilihan makanan sesuai tujuan."""
    pilihan = {
        GOALS[0]: [("Sarapan", "Oatmeal, telur, dan buah"), ("Makan siang", "Nasi, dada ayam, dan sayuran"),
                   ("Camilan", "Yogurt tawar atau buah"), ("Makan malam", "Ikan, kentang, dan sayuran")],
        GOALS[1]: [("Sarapan", "Roti gandum, telur, dan susu"), ("Makan siang", "Nasi, ayam/tempe, dan sayuran"),
                   ("Camilan", "Pisang dan kacang secukupnya"), ("Makan malam", "Ikan/tahu, nasi, dan sayuran")],
        GOALS[2]: [("Sarapan", "Nasi, telur, susu, dan pisang"), ("Makan siang", "Nasi, ayam, tempe, dan sayuran"),
                   ("Camilan", "Roti selai kacang dan susu"), ("Makan malam", "Nasi, ikan, tahu, dan sayuran")],
    }
    return pilihan[tujuan]


# [F] FUNGSI penjumlah gizi
def total_gizi(log):
    """Menjumlahkan kalori dan makro dari catatan makanan."""
    # [D] PERULANGAN dalam bentuk comprehension: for k in tuple, for e in log (dijumlahkan dengan sum)
    # [E] TUPLE ("kkal", "protein", ...) dipakai sebagai daftar kunci yang tetap
    return {k: sum(e[k] for e in log) for k in ("kkal", "protein", "karbo", "lemak")}


# [F] FUNGSI; [C] if-else: pakai profil bila ada, jika tidak pakai nilai standar
def target_harian():
    """Mengambil target dari profil; jika belum ada, pakai nilai standar."""
    pr = st.session_state.profil
    if pr:
        return pr["target"], pr["protein"], pr["karbo"], pr["lemak"], True
    p, k, l = hitung_makro(2000, GOALS[1], 65.0)
    return 2000, p, k, l, False


# [F] FUNGSI; [C] SELEKSI KONDISI beruntun (if) dengan operator <=, >, ==; [B] abs() dan f-string
def status_kalori(sekarang, target):
    selisih = target - sekarang
    if sekarang == 0:
        return "Belum ada makanan dicatat."
    if abs(selisih) <= target * 0.05:
        return "Pas dengan target hari ini."
    if selisih > 0:
        return f"Sisa {format_angka(selisih)} kkal untuk hari ini."
    return f"Melebihi target {format_angka(-selisih)} kkal."


# ---------------------- FUNGSI WORKOUT ---------------------

# [F] FUNGSI; [C] SELEKSI KONDISI if beruntun berdasarkan kategori gerakan; [B] f-string dan operator aritmatika
def resep(kat, p, tujuan):
    """Takaran latihan (teks) dan perkiraan menit untuk satu gerakan."""
    gain = tujuan == GOALS[2]
    if kat == "Cardio":
        menit = p["cardio"] + (5 if tujuan == GOALS[0] else 0)
        return f"{min(menit, 20) if gain else menit} menit", min(menit, 20) if gain else menit
    if kat == "Mobilitas":
        return "2 × 30 detik (tiap sisi)", 2
    if kat == "Core":
        return f"{p['set']} × 30–45 detik", p["set"] * 1.5
    rest = p["rest"] + (30 if gain else 0)
    return f"{p['set']} × {'8–12' if gain else p['reps']} · istirahat {rest} detik", p["set"] * (0.7 + rest / 60)


# [F] FUNGSI; [D] PERULANGAN for dan while; [E] LIST
def pilih_gerakan(pool, jumlah, rot, kat):
    """Memilih gerakan bergantian agar sesi yang berulang tidak monoton."""
    hasil = []                       # [E] membuat list kosong, diisi lewat hasil.append()
    # [D] PERULANGAN for dengan range(): mengulang sebanyak jumlah gerakan
    for _ in range(min(jumlah, len(pool))):
        e = pool[rot[kat] % len(pool)]
        # [D] PERULANGAN while: terus mengulang selama gerakan sudah ada di list (agar tidak dobel)
        while e in hasil:
            rot[kat] += 1
            e = pool[rot[kat] % len(pool)]
        hasil.append(e)
        rot[kat] += 1
    return hasil


# [F] FUNGSI; [D] PERULANGAN for bersarang; [C] SELEKSI KONDISI; [E] LIST, TUPLE, SET, DICTIONARY
def susun_jadwal(tujuan, intensitas, hari, alat, hindari, kondisi):
    """Membuat jadwal 7 hari dari tujuan, intensitas, hari/minggu, dan batasan."""
    blok = {KONDISI[k] for k in kondisi}
    pool = {kat: [e for e in EXERCISES
                  if e["kat"] == kat and e["nama"] not in hindari and not blok.intersection(e["tags"])
                  and (e["alat"] is None or e["alat"] in alat)] for kat in KATEGORI}
    p, rot = INTENSITAS[intensitas], {k: 0 for k in KATEGORI}
    slot = dict(zip(SPREAD[hari], TEMPLATE[tujuan][hari]))
    jadwal, kosong = [], set()
    # [D] PERULANGAN for + enumerate: memproses 7 hari (Senin-Minggu) satu per satu
    for i, nama_hari in enumerate(DAYS):
        # [C] SELEKSI KONDISI: hari tanpa jadwal = istirahat, lalu continue (lompat ke hari berikutnya)
        if i not in slot:
            jadwal.append(dict(hari=nama_hari, sesi="Istirahat", gerakan=[], menit=0))
            continue
        items, menit = [], 5  # 5 menit pemanasan
        for kat, jml in SESI[slot[i]]:
            if not pool[kat]:
                kosong.add(kat)
                continue
            for e in pilih_gerakan(pool[kat], jml, rot, kat):
                teks, m = resep(kat, p, tujuan)
                items.append((e, teks))
                menit += m
        jadwal.append(dict(hari=nama_hari, sesi=slot[i], gerakan=items, menit=round(menit)))
    return jadwal, kosong


# ---------------------- KOMPONEN TAMPILAN ------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;700;800&family=Nunito:wght@500;600;700;800&display=swap');
html, body, [class*="css"], .stMarkdown, button, input, textarea, label { font-family: 'Nunito', sans-serif; }
p, li, label, span, .stMarkdown { color: #14233A; }
h1, h2, h3, .judul h2, .hero-t, .k-nilai { font-family: 'Baloo 2', sans-serif; color: #0A6FC8; letter-spacing: -.01em; }
#MainMenu, footer, [data-testid="stSidebar"], [data-testid="collapsedControl"], [data-testid="stToolbar"] { display: none; }
[data-testid="stHeader"], [data-testid="stDecoration"] { display: none !important; pointer-events: none !important; }  /* header bawaan menutupi bagian atas tombol menu */
.block-container { position: relative; z-index: 1; padding-top: 76px !important; padding-bottom: 14vw !important; }
.logo { display: flex; align-items: center; gap: 10px; font-weight: 800; letter-spacing: .04em; font-size: 18px; margin: 0; color: #000; white-space: nowrap; }
.logo i { width: 12px; height: 28px; border-radius: 8px; background: #E87B96; display: block; }
/* ===== MENU ATAS: dipasang fixed di layar, hamburger SELALU di pojok kanan atas (posisinya tidak berubah) ===== */
.st-key-nav { position: fixed !important; top: 12px; left: 0; right: 0; z-index: 2147483000; width: auto !important; padding: 0 3vw;
  display: flex !important; flex-direction: row-reverse !important; align-items: center !important; justify-content: flex-start !important; gap: 10px !important; }
.st-key-nav > * { flex: 0 0 auto !important; width: auto !important; min-width: 0 !important; }
.st-key-nav > *:has(.logo) { margin-right: auto; }   /* logo di kiri, tombol menu di kanan */
.st-key-nav_tabs { display: flex !important; flex-direction: row !important; align-items: center !important; gap: 4px !important; width: auto !important;
  background: #fff; border-radius: 18px; padding: 6px 10px; box-shadow: 0 4px 18px rgba(10,111,200,.14); }
.st-key-nav_tabs > * { flex: 0 0 auto !important; width: auto !important; min-width: 0 !important; }
/* semua tombol menu: area klik = seluruh tombol (tidak ada teks yang menonjol keluar dari kotak klik) */
.st-key-nav button { position: relative; min-height: 46px; min-width: 46px; width: auto; padding: 6px 20px; border: 0; cursor: pointer;
  display: inline-flex; align-items: center; justify-content: center; white-space: nowrap; overflow: hidden; line-height: 1.25; }
.st-key-nav button * { pointer-events: none; }
.st-key-nav button::before { content: ""; position: absolute; inset: 0; }   /* seluruh kotak tombol, termasuk di atas huruf, bisa diklik */        /* klik di teks tetap dihitung klik tombol */
.st-key-nav .st-key-nav_tabs button { background: transparent; color: #000; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; border-radius: 14px; }
.st-key-nav button p { margin: 0; line-height: 1.25; white-space: nowrap; }
.st-key-nav .st-key-nav_tabs button:hover { background: rgba(232,123,150,.18); color: #000; }
.st-key-nav .st-key-nav_tabs button[kind="primary"], .st-key-nav .st-key-nav_tabs [data-testid="stBaseButton-primary"] { background: #E87B96 !important; color: #fff !important; font-weight: 800; }
.st-key-nav .st-key-nav_ham button { width: 48px; height: 48px; padding: 0; border-radius: 50%; background: #fff; color: #E87B96; font-size: 26px; font-weight: 800;
  box-shadow: 0 4px 18px rgba(10,111,200,.14); }
.st-key-nav .st-key-nav_ham button:hover { background: #FDE6EC; color: #E87B96; }
@media (max-width: 999px) { .st-key-nav { align-items: flex-start !important; } .st-key-nav_tabs { flex-wrap: wrap; max-width: calc(100vw - 100px); } .logo { display: none; } }
.st-key-kotak { background: rgba(255,255,255,.93); border-radius: 22px; padding: 22px 28px; box-shadow: 0 8px 28px rgba(10,111,200,.12); }  /* kotak latar isi halaman */
.judul h2 { font-size: clamp(40px, 5.2vw, 76px); font-weight: 800; line-height: 1.05; margin: 8px 0 6px; }
.judul p { color: #27425F; margin: 0 0 18px; font-weight: 600; }
.hero-t { font-size: clamp(56px, 9.6vw, 150px); font-weight: 800; line-height: .95; margin: 6vh 0 22px; }
.hero-p { font-size: 17px; line-height: 1.6; text-align: justify; max-width: 640px; font-weight: 600; color: #000; }
[data-testid="stForm"], [data-testid="stExpander"], [data-testid="stVerticalBlockBorderWrapper"] { background: rgba(255,255,255,.88); border-radius: 18px; }
.makan-box { background: #fff; border: 1px solid #D5E6F2; border-radius: 18px; padding: 16px 20px 6px; margin-bottom: 8px; }
.makan-box p { margin: 0 0 10px; }
.kartu { background: #fff; border: 1px solid #D5E6F2; border-radius: 18px; padding: 16px 18px; height: 100%; }
.k-label { color: #4A6580; font-size: 13px; font-weight: 700; }
.k-nilai { font-size: 30px; font-weight: 800; margin-top: 2px; }
.k-cat { color: #5F7690; font-size: 12px; margin-top: 2px; }
.bm { margin: 12px 0; }
.bm-top { display: flex; justify-content: space-between; font-size: 14px; margin-bottom: 5px; }
.bm-track { height: 10px; background: #E3EEF5; border-radius: 6px; overflow: hidden; }
.bm-fill { height: 100%; border-radius: 6px; }
.meal-h { display: flex; justify-content: space-between; font-weight: 800; border-bottom: 3px solid #E87B96; padding: 14px 0 4px; margin-bottom: 6px; }
.hari { display: flex; gap: 12px; align-items: baseline; flex-wrap: wrap; }
.hari b { font-family: 'Baloo 2', sans-serif; font-size: 22px; color: #0A6FC8; }
.hari span { font-weight: 700; color: #E87B96; }
.hari em { color: #5F7690; font-style: normal; font-size: 13px; margin-left: auto; }
div.stButton > button, [data-testid="stFormSubmitButton"] > button { border-radius: 14px; border: 0; background: #E87B96; color: #fff; font-weight: 800; padding: 10px 18px; }
div.stButton > button:hover, [data-testid="stFormSubmitButton"] > button:hover { background: #D8607F; color: #fff; }
@media (max-width: 999px) { .scene-img { opacity: .3; } }
</style>
""", unsafe_allow_html=True)


# [F] FUNGSI komponen tampilan; [B] f-string menyisipkan teks ke HTML
def judul(teks, sub):
    st.markdown(f'<div class="judul"><h2>{teks}</h2><p>{sub}</p></div>', unsafe_allow_html=True)


# [F] FUNGSI dengan parameter bernilai default (catatan, warna); [B] f-string
def kartu(label, nilai, catatan="", warna="#12261F"):
    return (f'<div class="kartu"><div class="k-label">{label}</div>'
            f'<div class="k-nilai" style="color:{warna}">{nilai}</div><div class="k-cat">{catatan}</div></div>')


# [F] FUNGSI; [C] if-else satu baris (pct); [B] operator /, *, min() dan f-string
def bar_makro(label, nilai, target, warna):
    pct = min(nilai / target * 100, 100) if target else 0
    return (f'<div class="bm"><div class="bm-top"><span>{label}</span><span><b>{nilai:.0f}</b> / {target:.0f} g</span></div>'
            f'<div class="bm-track"><div class="bm-fill" style="width:{pct:.0f}%;background:{warna}"></div></div></div>')


# [F] FUNGSI; [D] PERULANGAN (comprehension + zip + join); [E] LIST; [B] operator * dan /
def bar_energi(p, k, l):
    e, warna = [p * 4, k * 4, l * 9], [C_PROT, C_KARB, C_LEM]
    tot = sum(e) or 1
    seg = "".join(f'<div style="width:{x / tot * 100:.1f}%;background:{c}"></div>' for x, c in zip(e, warna))
    return (f'<div class="bm-track" style="height:14px;display:flex">{seg}</div>'
            f'<div class="k-cat" style="margin-top:6px">Sumber energi: protein {e[0] / tot * 100:.0f}%, '
            f'karbohidrat {e[1] / tot * 100:.0f}%, lemak {e[2] / tot * 100:.0f}%</div>')


# [F] FUNGSI penangkap klik menu: mengubah variabel halaman di session_state
def pindah(halaman):
    st.session_state["halaman"] = halaman


# ------------------------- NAVIGASI & LATAR ----------------

# Pengaturan latar per halaman: (file gambar, lebar vw, tinggi vw, warna latar, warna tanah,
#                               padding kiri vw, padding kanan vw, rata judul)
# [E] DICTIONARY berisi TUPLE: pengaturan latar per halaman
SCENE = {
    "Beranda": ("scene_beranda.jpg", 45.0, 49.0, "#DAF9FE", "#CFE47D", 4, 47, "left"),
    "Tentang": ("scene_tentang.jpg", 100, 40.0, "#DAF9FE", "#CFE47D", 4, 28, "left"),
    "Profile & Target": ("scene_profil.jpg", 100, 38.7, "#FEFEE4", "#C0DCE0", 42, 5, "left"),
    "Catatan Makanan": ("scene_catatan.jpg", 100, 40.3, "#FEFEE4", "#C0DCE0", 28, 21, "center"),
    "Workout Planner": ("scene_workout.jpg", 100, 40.3, "#FEFEE4", "#D6D6D8", 44, 4, "left"),
    "Panduan Gerakan": ("scene_panduan.jpg", 100, 40.3, "#FEFEE4", "#D6D6D8", 28, 17, "center"),
}


# [F] FUNGSI dengan decorator (@st.cache_data menyimpan hasil agar tidak dibaca ulang)
@st.cache_data
def gambar_b64(nama_file):
    """Membaca gambar di folder assets dan mengubahnya menjadi teks base64."""
    try:  # [G] EKSEPSI: jika file gambar tidak ada, aplikasi tetap jalan tanpa latar
        return base64.b64encode((Path(__file__).parent / "assets" / nama_file).read_bytes()).decode()
    except FileNotFoundError:
        return ""


# Nama pendek di menu atas (judul halaman tetap memakai nama lengkap)
# [A] DICTIONARY nama pendek menu
NAMA_MENU = {"Profile & Target": "Profile", "Catatan Makanan": "Catatan", "Workout Planner": "Workout", "Panduan Gerakan": "Panduan"}


# [F] FUNGSI; [B] operator logika not
def ganti_menu():
    """Saklar menu: membalik status menu terbuka/tertutup."""
    st.session_state.menu_buka = not st.session_state.menu_buka


# [F] FUNGSI; [C] SELEKSI KONDISI (if buka); [D] PERULANGAN for
def tampil_nav(halaman):
    """Menu atas: tombol ☰ selalu di pojok kanan atas; tab menu muncul di sebelah kirinya; logo di kiri layar."""
    buka = st.session_state.menu_buka
    # Susunan di DOM: ☰ dulu, lalu tab, lalu logo. CSS (row-reverse) menaruhnya dari kanan ke kiri,
    # sehingga ☰ tidak bergeser sama sekali saat tab ditampilkan / disembunyikan.
    with st.container(key="nav"):
        with st.container(key="nav_ham"):
            st.button("☰", key="nav_ham_btn", on_click=ganti_menu, help="Tampilkan / sembunyikan menu")
        if buka:
            with st.container(key="nav_tabs"):
                # [D] PERULANGAN: membuat tombol menu satu per satu; halaman aktif berwarna pink (type primary)
                for nama in PAGES:
                    st.button(NAMA_MENU.get(nama, nama).upper(), key=f"nav_{nama}", on_click=pindah, args=(nama,),
                              type="primary" if halaman == nama else "secondary")
        st.markdown('<div class="logo"><i></i>NUTRIFIT</div>', unsafe_allow_html=True)


# [F] FUNGSI; [E] TUPLE di-unpack dari SCENE; [B] f-string untuk menyusun CSS
def pasang_scene(halaman):
    """Memasang warna latar, tanah, dan ilustrasi sesuai halaman (meniru file layout)."""
    file, lebar, tinggi, bg, tanah, pl, pr, rata = SCENE[halaman]
    mask = f"linear-gradient(to bottom, transparent 0, #000 {8 if lebar < 100 else 18}%)"  # pudar di tepi atas gambar
    if lebar < 100:  # [C] ilustrasi Beranda ada di kanan, jadi sisi kirinya juga dipudarkan
        mask += ", linear-gradient(to right, transparent 0, #000 18%)"
    posisi = "right:0;" if lebar < 100 else "left:0;"
    st.markdown(f"""<style>
.stApp {{ background: {bg}; }}
.scene-ground {{ position: fixed; left: 0; right: 0; bottom: 0; height: 10.92vw; background: {tanah}; z-index: -1; }}
.scene-img {{ position: fixed; bottom: 0; {posisi} width: {lebar}vw; height: {tinggi}vw; z-index: -1; pointer-events: none;
  background: url(data:image/jpeg;base64,{gambar_b64(file)}) bottom / 100% 100% no-repeat;
  -webkit-mask-image: {mask}; mask-image: {mask}; -webkit-mask-composite: source-in; mask-composite: intersect; }}
@media (min-width: 1000px) {{
  .block-container {{ max-width: none !important; padding-left: {pl}vw !important; padding-right: {pr}vw !important; }}
  .judul h2 {{ text-align: {rata}; }}
}}
</style><div class="scene-ground"></div><div class="scene-img"></div>""", unsafe_allow_html=True)


st.session_state.setdefault("halaman", "Beranda")
st.session_state.setdefault("menu_buka", True)   # [A] variabel bertipe boolean: True = menu terbuka
# [A] VARIABEL session_state bertipe None (kosong), list, dan string
st.session_state.setdefault("profil", None)
st.session_state.setdefault("log", [])


# [A] VARIABEL halaman bertipe string, lalu dipakai sebagai kunci dictionary SCENE di pasang_scene()
halaman = st.session_state.halaman
tampil_nav(halaman)
pasang_scene(halaman)

# ------------------------- BERANDA -------------------------

# [C] SELEKSI KONDISI: tiga halaman ini diberi kotak latar putih agar isinya tidak menyatu dengan gambar
kotak = st.container(key="kotak") if halaman in ("Catatan Makanan", "Workout Planner", "Tentang") else nullcontext()
with kotak:
    # [C] SELEKSI KONDISI if-elif: satu blok tampil sesuai halaman yang dipilih; [F] pemanggilan fungsi
    if halaman == "Beranda":
        st.markdown('<div class="hero-t">Healthy<br>Lifestyle</div>'
                    '<p class="hero-p">Hitung kalori dan gizi makananmu, lalu susun latihan yang cocok untuk tujuan dan kondisi tubuhmu.</p>', unsafe_allow_html=True)
        st.button("Mulai sekarang", on_click=pindah, args=("Profile & Target",))
        # [C] SELEKSI KONDISI dengan operator logika and
        if st.session_state.profil and st.session_state.log:
            # [E] TUPLE di-unpack (hasil return fungsi berisi beberapa nilai)
            tgt, *_ = target_harian()
            tot = total_gizi(st.session_state.log)
            st.markdown(kartu("Kalori hari ini", f"{format_angka(tot['kkal'])} kkal", f"Target {format_angka(tgt)} kkal. {status_kalori(tot['kkal'], tgt)}"), unsafe_allow_html=True)

    # ------------------------- PROFIL --------------------------

    elif halaman == "Profile & Target":
        judul("Profile & Target", "Isi data tubuhmu. Hasilnya dipakai untuk target kalori, gizi, dan jadwal workout.")
        # [A] DICTIONARY: data profil; operator logika 'or' memberi dictionary kosong bila belum ada
        p = st.session_state.profil or {}
        with st.form("form_profil"):
            c1, c2 = st.columns(2)
            # [A] VARIABEL menampung input pengguna: str (nama), int (usia), float (berat, tinggi)
            nama = c1.text_input("Nama", value=p.get("nama", ""), placeholder="Masukkan nama")
            usia = c1.number_input("Usia (tahun)", min_value=18, max_value=100, value=int(p.get("usia", 20)), step=1)
            jk = c1.selectbox("Jenis kelamin", ["Laki-laki", "Perempuan"], index=["Laki-laki", "Perempuan"].index(p.get("jk", "Laki-laki")))
            berat = c1.number_input("Berat badan (kg)", min_value=30.0, max_value=300.0, value=float(p.get("berat", 65.0)), step=0.5)
            tinggi = c2.number_input("Tinggi badan (cm)", min_value=100.0, max_value=250.0, value=float(p.get("tinggi", 170.0)), step=0.5)
            akt = c2.selectbox("Tingkat aktivitas", list(ACTIVITY_LEVELS), index=list(ACTIVITY_LEVELS).index(p.get("aktivitas", "Ringan (1–3 hari/minggu)")))
            tujuan = c2.selectbox("Tujuan", GOALS, index=GOALS.index(p.get("tujuan", GOALS[1])))
            kirim = st.form_submit_button("Hitung & simpan profil", use_container_width=True)
        # [C] SELEKSI KONDISI: dijalankan hanya bila tombol Hitung ditekan
        if kirim:
            # [G] EKSEPSI: try-except menangkap error agar aplikasi tidak berhenti
            #     ValueError dari validasi_input ditampilkan sebagai pesan; error lain ditangani di except terakhir
            try:
                validasi_input(int(usia), float(berat), float(tinggi))
                # [F] pemanggilan fungsi; [B] hasilnya bilangan desimal (float)
                bmi = hitung_bmi(berat, tinggi)
                kat, saran = kategori_bmi(bmi)
                bmr = hitung_bmr(jk, berat, tinggi, int(usia))
                tdee = hitung_tdee(bmr, ACTIVITY_LEVELS[akt])
                target = tentukan_target_kalori(tdee, tujuan, jk)
                pr_, ka_, le_ = hitung_makro(target, tujuan, berat)
                st.session_state.profil = dict(nama=nama.strip() or "Pengguna", usia=int(usia), jk=jk, berat=berat, tinggi=tinggi,
                                               aktivitas=akt, tujuan=tujuan, bmi=bmi, kategori=kat, saran=saran, bmr=bmr,
                                               tdee=tdee, target=target, protein=pr_, karbo=ka_, lemak=le_)
            except ValueError as error:
                st.error(f"Input tidak valid: {error}")
            except Exception as error:
                st.error(f"Terjadi kesalahan saat menghitung: {error}")
        h = st.session_state.profil
        if h:
            # [C] SELEKSI KONDISI: hasil tampil hanya bila profil sudah terisi; [B] f-string
            st.markdown(f"### Hasil untuk {h['nama']}")
            a, b, c = st.columns(3)
            a.markdown(kartu("BMI / IMT", f"{h['bmi']:.1f}", f"{h['kategori']}. {h['saran']}"), unsafe_allow_html=True)
            b.markdown(kartu("BMR", f"{format_angka(h['bmr'])} kkal", "Energi saat istirahat total"), unsafe_allow_html=True)
            c.markdown(kartu("TDEE", f"{format_angka(h['tdee'])} kkal", "Kebutuhan harian dengan aktivitas"), unsafe_allow_html=True)
            st.markdown("### Target harian")
            st.success(f"**{format_angka(h['target'])} kkal/hari** — {h['tujuan']}")
            d, e, f = st.columns(3)
            d.markdown(kartu("Protein", f"{h['protein']:.0f} g", "", C_PROT), unsafe_allow_html=True)
            e.markdown(kartu("Karbohidrat", f"{h['karbo']:.0f} g", "", C_KARB), unsafe_allow_html=True)
            f.markdown(kartu("Lemak", f"{h['lemak']:.0f} g", "", C_LEM), unsafe_allow_html=True)
            st.markdown("### Contoh pilihan makan")
            # kotak putih (class makan-box) agar teks tidak menyatu dengan warna latar halaman
            baris = "".join(f"<p><b>{waktu}:</b> {menu}</p>" for waktu, menu in buat_rekomendasi_makan(h["tujuan"]))
            st.markdown(f'<div class="makan-box">{baris}</div>', unsafe_allow_html=True)
            st.caption("Semua angka adalah estimasi, bukan diagnosis atau resep medis.")
            st.button("Lanjut catat makanan", on_click=pindah, args=("Catatan Makanan",))

    # ------------------------- CATAT MAKANAN -------------------

    elif halaman == "Catatan Makanan":
        judul("Catatan Makanan", f"Hitung kalori dan gizi makananmu hari ini ({date.today().strftime('%d-%m-%Y')}).")
        log = st.session_state.log
        kiri, kanan = st.columns([3, 2], gap="large")
        with kiri:
            with st.container(border=True):
                # [E] LIST digabung (["Semua"] + FOOD_CATS); [D] list comprehension memfilter makanan sesuai kategori
                kat = st.selectbox("Kategori", ["Semua"] + FOOD_CATS)
                opsi = [lbl for lbl, f in FOOD_BY_LABEL.items() if kat == "Semua" or f[1] == kat]
                pilih = st.selectbox("Makanan (ketik untuk mencari)", opsi)
                c1, c2 = st.columns(2)
                porsi = c1.number_input("Jumlah porsi", min_value=0.5, max_value=20.0, value=1.0, step=0.5)
                waktu = c2.selectbox("Waktu makan", MEALS)
                f = FOOD_BY_LABEL[pilih]
                st.caption(f"Perkiraan: {f[3] * porsi:.0f} kkal · protein {f[4] * porsi:.1f} g · karbo {f[5] * porsi:.1f} g · lemak {f[6] * porsi:.1f} g")
                # [C] SELEKSI KONDISI: tombol ditekan -> data dibuat sebagai DICTIONARY lalu ditambah ke LIST log (append)
                if st.button("Tambah ke catatan", use_container_width=True):
                    log.append(dict(nama=f[0], porsi=porsi, waktu=waktu, kkal=f[3] * porsi,
                                    protein=f[4] * porsi, karbo=f[5] * porsi, lemak=f[6] * porsi))
            with st.expander("Makanan tidak ada di daftar? Isi manual"):
                with st.form("form_manual", clear_on_submit=True):
                    m_nama = st.text_input("Nama makanan")
                    m1, m2, m3, m4 = st.columns(4)
                    m_kkal = m1.number_input("Kalori (kkal)", min_value=0.0, step=10.0)
                    m_p = m2.number_input("Protein (g)", min_value=0.0, step=1.0)
                    m_k = m3.number_input("Karbo (g)", min_value=0.0, step=1.0)
                    m_l = m4.number_input("Lemak (g)", min_value=0.0, step=1.0)
                    m_w = st.selectbox("Waktu makan", MEALS, key="m_waktu")
                    if st.form_submit_button("Tambah makanan manual"):
                        # [C] SELEKSI KONDISI: if-else dengan operator logika and dan perbandingan >
                        if m_nama.strip() and m_kkal > 0:
                            log.append(dict(nama=m_nama.strip(), porsi=1.0, waktu=m_w, kkal=m_kkal, protein=m_p, karbo=m_k, lemak=m_l))
                        else:
                            st.error("Isi nama makanan dan kalori lebih dari 0.")
            # [C] SELEKSI KONDISI: pesan jika list log kosong
            if not log:
                st.info("Belum ada makanan. Pilih makanan di atas lalu tekan Tambah ke catatan.")
            # [D] PERULANGAN bersarang: luar = tiap waktu makan, dalam = tiap makanan di waktu itu
            # [D] PERULANGAN for bersarang: tiap waktu makan, lalu tiap makanan
            for waktu_m in MEALS:
                # [D] list comprehension + enumerate; [E] LIST berisi TUPLE (indeks, data)
                items = [(i, e) for i, e in enumerate(log) if e["waktu"] == waktu_m]
                if not items:
                    continue
                sub = sum(e["kkal"] for _, e in items)
                st.markdown(f'<div class="meal-h"><span>{waktu_m}</span><span>{sub:.0f} kkal</span></div>', unsafe_allow_html=True)
                for i, e in items:
                    a, b, c = st.columns([5, 2, 1])
                    a.markdown(f"**{e['nama']}** × {e['porsi']:g}")
                    b.markdown(f"{e['kkal']:.0f} kkal")
                    # [C] SELEKSI KONDISI; [E] log.pop(i) menghapus elemen list pada indeks i
                    if c.button("✕", key=f"hapus_{i}", help="Hapus"):
                        log.pop(i)
                        st.rerun()
            if log and st.button("Kosongkan catatan hari ini"):
                st.session_state.log = []
                st.rerun()
        with kanan:
            tgt, tp, tk, tl, ada = target_harian()
            tot = total_gizi(log)
            # [B] OPERATOR /, * dan fungsi min() menghitung persen kalori (maksimal 100)
            pct = min(tot["kkal"] / tgt * 100, 100)
            # [C] SELEKSI KONDISI satu baris (if-else) menentukan warna bar
            warna = "#1F7A4D" if tot["kkal"] <= tgt * 1.05 else "#D9482B"
            with st.container(border=True):
                st.markdown(f'<div class="k-label">Kalori hari ini</div><div class="k-nilai">{format_angka(tot["kkal"])} <span style="font-size:16px;color:#7C8F86">/ {format_angka(tgt)} kkal</span></div>'
                            f'<div class="bm-track" style="margin:10px 0 6px"><div class="bm-fill" style="width:{pct:.0f}%;background:{warna}"></div></div>'
                            f'<div class="k-cat">{status_kalori(tot["kkal"], tgt)}</div>', unsafe_allow_html=True)
                st.markdown(bar_makro("Protein", tot["protein"], tp, C_PROT) + bar_makro("Karbohidrat", tot["karbo"], tk, C_KARB)
                            + bar_makro("Lemak", tot["lemak"], tl, C_LEM), unsafe_allow_html=True)
                if tot["kkal"] > 0:
                    st.markdown(bar_energi(tot["protein"], tot["karbo"], tot["lemak"]), unsafe_allow_html=True)
            if not ada:
                st.info("Memakai target standar 2.000 kkal. Isi profil agar target sesuai tubuhmu.")
                st.button("Isi Profile & Target", on_click=pindah, args=("Profile & Target",), key="profil_dari_makan")
        st.caption("Nilai gizi adalah perkiraan rata-rata; takaran dan cara masak yang berbeda akan mengubah hasilnya.")

    # ------------------------- WORKOUT PLANNER -----------------

    elif halaman == "Workout Planner":
        judul("Workout Planner", "Atur tujuan, seberapa keras, jumlah hari, dan gerakan yang ingin dihindari. Jadwal langsung menyesuaikan.")
        pr = st.session_state.profil
        with st.container(border=True):
            c1, c2, c3 = st.columns(3)
            tujuan = c1.selectbox("Tujuan", GOALS, index=GOALS.index(pr["tujuan"]) if pr else 1)
            intensitas = c2.selectbox("Seberapa keras", list(INTENSITAS), index=1)
            hari = c3.slider("Hari latihan per minggu", 2, 6, 3)
            d1, d2 = st.columns(2)
            alat = d1.multiselect("Alat yang kamu punya", [A_DB, A_BK], placeholder="Tanpa alat juga bisa")
            kondisi = d2.multiselect("Kondisi tubuh yang perlu dijaga", list(KONDISI), placeholder="Pilih jika ada")
            hindari = st.multiselect("Gerakan yang tidak mau / tidak bisa dilakukan", [e["nama"] for e in EXERCISES], placeholder="Ketik untuk mencari gerakan")
        st.caption(INTENSITAS[intensitas]["rpe"])
        # [F] pemanggilan fungsi; [E] hasil return berupa LIST dan SET di-unpack
        jadwal, kosong = susun_jadwal(tujuan, intensitas, hari, alat, hindari, kondisi)
        # [D] PERULANGAN (generator) menjumlahkan menit; [B] operator aritmatika
        total_menit = sum(j["menit"] for j in jadwal)
        a, b, c = st.columns(3)
        a.markdown(kartu("Hari latihan", f"{hari} hari", f"{7 - hari} hari istirahat"), unsafe_allow_html=True)
        b.markdown(kartu("Total waktu", f"{total_menit} menit", "Termasuk pemanasan 5 menit"), unsafe_allow_html=True)
        c.markdown(kartu("Intensitas", intensitas, tujuan), unsafe_allow_html=True)
        st.info(GOAL_TIPS[tujuan])
        if kosong:
            st.warning("Tidak ada gerakan " + ", ".join(sorted(kosong)) + " yang tersisa dengan pilihanmu, jadi bagian itu dilewati. Kurangi daftar yang dihindari agar jadwal lebih lengkap.")
        st.markdown("### Jadwal 7 hari")
        # [D] PERULANGAN for: tiap elemen LIST jadwal (7 hari); [E] elemen berupa DICTIONARY
        for j in jadwal:
            with st.container(border=True):
                ket = f"≈ {j['menit']} menit" if j["menit"] else ""
                st.markdown(f'<div class="hari"><b>{j["hari"]}</b><span>{j["sesi"]}</span><em>{ket}</em></div>', unsafe_allow_html=True)
                # [C] SELEKSI KONDISI: hari tanpa gerakan = istirahat, lalu continue
                if not j["gerakan"]:
                    st.caption("Istirahat. Tidur cukup dan jalan santai bila ingin tetap bergerak.")
                    continue
                # [D] PERULANGAN for; [E] TUPLE (gerakan, takaran) di-unpack
                for e, teks in j["gerakan"]:
                    st.markdown(f"**{e['nama']}** — {teks}")
                with st.expander("Cara melakukan gerakan hari ini"):
                    for e, _ in j["gerakan"]:
                        st.markdown(f"**{e['nama']}**")
                        st.markdown("\n".join(f"{n}. {s}" for n, s in enumerate(e["cara"], 1)))
                        st.caption(f"Tips: {e['tips']}")
        st.warning("Pemanasan 5 menit sebelum latihan. Hentikan latihan jika nyeri, pusing, atau sesak yang tidak biasa. Jika punya penyakit atau cedera, konsultasikan dulu dengan tenaga kesehatan.")

    # ------------------------- PANDUAN GERAKAN -----------------

    elif halaman == "Panduan Gerakan":
        judul("Panduan Gerakan", "Cara melakukan setiap gerakan, beserta tips dan peringatan.")
        # [D] PERULANGAN for + list comprehension memfilter gerakan; [C] if untuk 'Semua'
        kat = st.selectbox("Kelompok gerakan", ["Semua"] + KATEGORI)
        for e in [x for x in EXERCISES if kat == "Semua" or x["kat"] == kat]:
            with st.expander(f"{e['nama']}  ·  {e['kat']}"):
                st.markdown("\n".join(f"{n}. {s}" for n, s in enumerate(e["cara"], 1)))
                st.caption(f"Tips: {e['tips']}")
                # [D] list comprehension pada DICTIONARY (items); [C] kondisi 'in' pada TUPLE tags
                peringatan = [k for k, v in KONDISI.items() if v in e["tags"]]
                if peringatan:
                    st.caption("Hati-hati jika: " + ", ".join(peringatan).lower())
                if e["alat"]:
                    st.caption(f"Butuh: {e['alat']}")

    # ------------------------- TENTANG -------------------------

    elif halaman == "Tentang":
        judul("Tentang", "Proyek Dasar Pemrograman dengan Python dan Streamlit.")
        st.write("NutriFit membantu memperkirakan kebutuhan gizi, mencatat makanan, dan menyusun jadwal latihan sesuai tujuan serta kemampuan penggunanya.")
        st.markdown("### Materi pemrograman yang diterapkan")
        for jdl, desc in [
            ("Tipe data & variabel", "Menyimpan profil, hasil perhitungan, dan catatan makanan."),
            ("Operator", "Menghitung BMI, BMR, TDEE, kalori, dan makronutrisi."),
            ("Seleksi kondisi", "Kategori BMI, target kalori, status kalori, dan pemilihan template latihan."),
            ("Perulangan", "Menampilkan catatan makanan dan jadwal 7 hari dengan for-loop."),
            ("List, tuple, dan dictionary", "Menyimpan data makanan, gerakan, intensitas, dan template jadwal."),
            ("Fungsi", "Memisahkan perhitungan, penyusunan jadwal, dan komponen tampilan."),
            ("Eksepsi", "Validasi input dengan try-except dan ValueError."),
        ]:
            st.markdown(f"- **{jdl}:** {desc}")
        st.markdown("### Pengertian istilah")
        for jdl, desc in [
            ("BMI (Body Mass Index) / IMT (Indeks Massa Tubuh)", "Angka perbandingan berat badan terhadap tinggi badan (kg/m²) untuk memperkirakan apakah berat badan tergolong kurang, normal, berlebih, atau obesitas. BMI tidak membedakan otot dan lemak."),
            ("BMR (Basal Metabolic Rate) / Laju Metabolisme Basal", "Perkiraan energi (kkal) yang dibutuhkan tubuh saat istirahat total hanya untuk fungsi dasar seperti bernapas, detak jantung, dan menjaga suhu tubuh."),
            ("TDEE (Total Daily Energy Expenditure) / Total Pengeluaran Energi Harian", "Perkiraan total kalori yang dibakar dalam sehari, yaitu BMR ditambah energi untuk aktivitas dan olahraga. Dipakai sebagai dasar target kalori."),
            ("Faktor aktivitas", "Pengali BMR sesuai seberapa aktif seseorang, dari 1,2 (jarang olahraga) sampai 1,9 (sangat aktif), untuk mendapatkan TDEE."),
        ]:
            st.markdown(f"- **{jdl}:** {desc}")
        st.markdown("### Rumus")
        # [B] RUMUS operator aritmatika yang dipakai pada fungsi hitung_bmi, hitung_bmr, hitung_tdee
        st.latex(r"BMI = \frac{Berat\ (kg)}{Tinggi\ (m)^2}")
        st.latex(r"BMR_{pria} = 10W + 6.25H - 5A + 5")
        st.latex(r"BMR_{wanita} = 10W + 6.25H - 5A - 161")
        st.latex(r"TDEE = BMR \times Faktor\ aktivitas")
        st.caption("W = berat (kg), H = tinggi (cm), A = usia (tahun).")
        st.caption("Aplikasi ini untuk pembelajaran dan edukasi umum. Hasilnya tidak menggantikan saran dokter atau ahli gizi.")
