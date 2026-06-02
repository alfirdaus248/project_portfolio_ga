# Project Portfolio GA - Odoo 19 Addon

Addon ini digunakan untuk melakukan optimasi portofolio proyek pada Odoo 19 menggunakan Algoritma Genetika. Addon menambahkan field optimasi pada modul Project, lalu menyediakan menu untuk menjalankan optimasi dan menampilkan rekomendasi proyek terbaik berdasarkan nilai strategis, biaya, risiko, durasi, dan kebutuhan resource.

## Fitur

* Menambahkan field optimasi pada Project Odoo:

  * Strategic Value
  * Cost
  * Risk
  * Duration
  * Resource
* Menjalankan optimasi portofolio proyek menggunakan Algoritma Genetika.
* Menampilkan fitness terbaik per generasi.
* Menampilkan rekomendasi proyek terbaik.
* Menampilkan ringkasan hasil optimasi.
* Menampilkan grafik perkembangan fitness per generasi.
* Menampilkan perbandingan sebelum dan sesudah optimasi.

## Struktur Addon

```text
project_portfolio_ga/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── project_project.py
│   └── portfolio_optimizer.py
├── security/
│   └── ir.model.access.csv
└── views/
    ├── project_project_views.xml
    └── portfolio_optimizer_views.xml
```

## Kebutuhan

* Odoo 19
* PostgreSQL
* Docker atau instalasi Odoo lokal
* Modul Project Odoo sudah terinstall

## Instalasi dengan Docker

Pastikan folder addon terhubung ke container Odoo melalui volume Docker.

Contoh `docker-compose.yml`:

```yaml
services:
  db:
    image: postgres:18
    user: root
    environment:
      - POSTGRES_USER=odoo
      - POSTGRES_PASSWORD=odoo19@2025
      - POSTGRES_DB=postgres
    restart: always
    volumes:
      - ./postgresql:/var/lib/postgresql/18/docker

  odoo19:
    image: odoo:19
    user: root
    depends_on:
      - db
    ports:
      - "10019:8069"
      - "20019:8072"
    tty: true
    command: --
    environment:
      - HOST=db
      - USER=odoo
      - PASSWORD=odoo19@2025
      - PIP_BREAK_SYSTEM_PACKAGES=1
    volumes:
      - ./entrypoint.sh:/entrypoint.sh
      - ./addons:/mnt/extra-addons
      - ./etc:/etc/odoo
    restart: always
```

Letakkan addon di dalam folder `addons`:

```text
addons/
└── project_portfolio_ga/
```

Setelah itu restart container:

```bash
docker compose restart
```

Atau:

```bash
docker compose down
docker compose up -d
```

## Aktivasi Addon di Odoo

1. Buka Odoo di browser.
2. Masuk sebagai admin.
3. Aktifkan Developer Mode.
4. Buka menu **Apps**.
5. Klik **Update Apps List**.
6. Hapus filter **Apps** jika addon tidak muncul.
7. Cari **Project Portfolio GA**.
8. Klik **Activate** atau **Install**.

## Cara Menggunakan

### 1. Buat Project

Buka aplikasi **Project**, lalu buat beberapa project. Contoh:

```text
Project A
Project B
Project C
Project D
Project E
Project F
Project G
Project H
Project I
Project J
```

### 2. Isi Field Optimasi

Buka masing-masing project, lalu isi field pada bagian **GA Portfolio Optimization**.

Contoh data:

| Project   | Strategic Value | Cost | Risk | Duration | Resource |
| --------- | --------------: | ---: | ---: | -------: | -------: |
| Project A |              90 |   40 |   15 |       12 |        4 |
| Project B |              75 |   30 |   10 |        8 |        3 |
| Project C |              60 |   20 |   20 |        6 |        2 |
| Project D |              85 |   50 |   25 |       14 |        5 |
| Project E |              70 |   25 |   12 |        7 |        2 |
| Project F |              95 |   60 |   30 |       16 |        6 |
| Project G |              65 |   22 |   18 |        5 |        2 |
| Project H |              80 |   35 |   14 |       10 |        3 |
| Project I |              55 |   18 |    8 |        4 |        1 |
| Project J |              88 |   45 |   22 |       13 |        4 |

### 3. Jalankan Optimasi

Buka menu:

```text
GA Portfolio → Run Optimization
```

Klik **New**, lalu isi parameter:

```text
Max Cost        : 150
Max Resource    : 12
Generations     : 20
Population Size : 20
Mutation Rate   : 0.1
```

Setelah itu klik tombol:

```text
Run GA Optimization
```

### 4. Lihat Hasil

Sistem akan menampilkan:

* Fitness terbaik per generasi
* Rekomendasi portofolio proyek terbaik
* Total strategic value
* Total cost
* Total risk
* Total duration
* Total resource
* Fitness akhir
* Perbandingan sebelum dan sesudah optimasi

Contoh output:

```text
=== Simulasi Optimasi Portofolio Proyek ===
Jumlah proyek          : 10
Batas maksimal biaya   : 150
Batas maksimal resource: 12
=============================================
Generasi  1 - Fitness terbaik: 68.31
Generasi  2 - Fitness terbaik: 78.58
Generasi  3 - Fitness terbaik: 78.58
...
Generasi 20 - Fitness terbaik: 93.96

=== Rekomendasi Portofolio Proyek Terbaik ===
- Project A
- Project B
- Project E
- Project G
- Project I

=== Ringkasan Hasil Optimasi ===
Total Strategic Value : 355.0
Total Cost            : 135.0
Total Risk            : 63.0
Total Duration        : 36.0
Total Resource        : 12.0
Fitness Akhir         : 93.96
```

### 5. Lihat Grafik Fitness

Klik tombol:

```text
View Fitness Graph
```

Grafik akan menampilkan perkembangan nilai fitness dari generasi awal sampai generasi akhir.

## Cara Kerja Algoritma

Setiap kombinasi proyek direpresentasikan sebagai kromosom biner.

```text
1 = proyek dipilih
0 = proyek tidak dipilih
```

Contoh:

```text
[1, 1, 0, 0, 1]
```

Artinya project pertama, kedua, dan kelima dipilih.

Proses Algoritma Genetika:

1. Membentuk populasi awal secara acak.
2. Menghitung fitness setiap kombinasi proyek.
3. Memilih kombinasi terbaik.
4. Melakukan crossover untuk menghasilkan solusi baru.
5. Melakukan mutasi untuk menjaga variasi solusi.
6. Mengulang proses sampai jumlah generasi selesai.
7. Menampilkan kombinasi proyek dengan fitness terbaik.

## Rumus Fitness

Fitness dihitung berdasarkan:

* Strategic Value
* Cost
* Risk
* Duration
* Resource

Solusi yang melewati batas `Max Cost` atau `Max Resource` dianggap tidak valid.

Rumus sederhana yang digunakan:

```text
raw_score = strategic_value - risk - (0.3 × cost) - (0.2 × duration)
fitness = (raw_score / fitness_reference) × 100
```

Nilai fitness dibatasi pada rentang 0 sampai 100.

## Catatan

Addon ini dibuat sebagai implementasi sederhana untuk simulasi optimasi portofolio proyek menggunakan Algoritma Genetika pada Odoo 19. Data yang digunakan dapat berupa data simulasi atau data project yang dimasukkan langsung melalui modul Project Odoo.

## Lisensi

LGPL-3

```
```
