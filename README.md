# analisis-pemerataan-dokter

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Kesehatan-10B981?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Analisis pemerataan tenaga dokter: rasio per 100.000 penduduk, kurva Lorenz dan Gini, serta LP redistribusi dokter untuk menutup defisit wilayah.

![Preview analisis-pemerataan-dokter](assets/preview.png)

## Struktur Proyek

```
analisis-pemerataan-dokter/
├── .gitignore
├── requirements.txt
├── data/
│   ├── doctors_population.csv
├── src/
│   ├── lorenz_gini.py
│   ├── ratio_index.py
│   ├── redistribution_lp.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/ratio_index.py
python src/lorenz_gini.py
python src/redistribution_lp.py
```


## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
