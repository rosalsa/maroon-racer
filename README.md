# 🏎️ Maroon Race

Game balap mobil sederhana berbasis Python & Ursina Engine.

---

## Struktur Folder

```
maroon_race/
├── main.py
├── requirements.txt
├── highscore.txt
├── gui_assets/
│   ├── font/
│   │   └── Knewave-Regular.ttf
│   ├── home_bg.gif
│   ├── settings_bg.gif
│   ├── logo.png
│   └── car_menu.png
└── gameplay_assets/
    ├── car.png
    ├── enemy.png
    ├── coin.png
    └── road.jpeg
```

---

## Cara Menjalankan

### 1. Install dependensi
```bash
pip install ursina
```

### 2. Jalankan game
```bash
python main.py
```

---

## Kontrol

| Tombol | Aksi |
|--------|------|
| ← → | Gerak kiri / kanan |
| ↑ ↓ | Gas / Rem |
| ESC | Kembali ke menu / Keluar |

---

## Cara Bermain

- **Hindari** mobil polisi yang datang dari atas
- **Kumpulkan koin** untuk skor bonus (+10 per koin)
- Skor bertambah seiring waktu bertahan
- Kecepatan bertambah setiap 10 detik
- Highscore disimpan otomatis di `highscore.txt`

---

## Pengaturan (Settings)

- **Kecepatan Awal** — atur kecepatan awal jalan (3–10)
- **Frekuensi Musuh** — atur seberapa sering mobil musuh muncul (0.5–3 detik)

---

## Dibuat dengan
- Python 3.x
- [Ursina Engine](https://www.ursinaengine.org/)
