# analisis-pemerataan-dokter

Analisis pemerataan tenaga dokter: rasio per 100.000 penduduk, kurva Lorenz dan Gini, serta LP redistribusi dokter untuk menutup defisit wilayah.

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
