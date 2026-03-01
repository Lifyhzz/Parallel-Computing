<div align="center">

## ⚡ Sequential vs Parallel Computing

### 🧩 Case Study: Matrix Multiplication

<img src="https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python"/>
<img src="https://img.shields.io/badge/Multiprocessing-Enabled-red?style=for-the-badge"/>
<img src="https://img.shields.io/badge/CPU--Bound-Experiment-purple?style=for-the-badge"/>

</div>



## 📑 Table of Contents

* 🧭 [Overview](#overview)
* ⚖️ [Perbandingan Konsep](#perbandingan-konsep)
* ✨ [Features](#features)
* 📂 [Struktur Project](#struktur-project)
* 🚀 [Quick Start](#quick-start)
* 🔬 [Penjelasan Detail Implementasi](#penjelasan-detail-implementasi)
* 📈 [Perbandingan Performance](#perbandingan-performance)
* 💡 [Konsep & Best Practices](#konsep--best-practices)
* 🛠 [Tech Stack](#tech-stack)
* 📚 [Referensi](#referensi)
* 👩‍💻 [Author](#author)

# 🧭 Overview

## ⚡ Sequential vs Parallel Computing Architecture

Dalam sistem komputasi modern, efisiensi tidak hanya ditentukan oleh algoritma, tetapi juga oleh **model eksekusi** yang digunakan.

### 🧮 Studi Kasus: Matrix Multiplication (Perkalian Matriks)

Eksperimen ini membandingkan:

| Model         | Karakteristik                       |
| ------------- | ----------------------------------- |
| 🔹 Sequential | Single process, linear execution    |
| ⚡ Parallel    | Multi-process, concurrent execution |


## 🏗 Execution Model Visualization

```
Sequential:
A → B → C → D

Parallel:
Row-0  ──► Process-0
Row-1  ──► Process-1
```



### 🎯 Tujuan Akademik

* Menganalisis arsitektur eksekusi
* Mengukur dampak overhead multiprocessing
* Mengobservasi perbedaan CPU utilization
* Memahami scaling behavior pada CPU-bound tasks



# ⚖️ Perbandingan Konsep

| Aspek        | 🔹 Sequential             | ⚡ Parallel                          |
| ------------ | ------------------------- | ----------------------------------- |
| Eksekusi     | Step-by-step (linear)     | Concurrent (multi-process)          |
| Resource     | 1 Process / 1 Core        | Multiple Processes / Multiple Cores |
| Kompleksitas | Sederhana & deterministik | Lebih kompleks namun scalable       |
| Overhead     | Hampir tidak ada          | Ada (process creation & IPC)        |
| Cocok untuk  | Dataset kecil             | Dataset besar / CPU intensive tasks |



# ✨ Features

## 🔹 Sequential Computing — `sequential.py`

### 🧮 Algoritma Inti

```python
for i in range(len(A)):
    row_result = []
    for j in range(len(B[0])):
        value = 0
        for k in range(len(A[0])):
            value += A[i][k] * B[k][j]
        row_result.append(value)
```

### 📌 Karakteristik
* Menggunakan triple nested loop (i, j, k)
* Eksekusi sekuensial dalam satu proses (single process)
* Deterministic execution (urutan dan hasil selalu sama)
* Kompleksitas waktu: O(n × m × p)
  - n = jumlah baris matriks A
  - m = jumlah kolom matriks A / baris matriks B
  - p = jumlah kolom matriks B
* Kompleksitas ruang: O(n × p) untuk menyimpan matriks hasil

## 🔴 Parallel — `parallel.py`

### 🧠 Worker Process

```python
def multiply_row(row_index, row_values, matrix_b, q):
```

### ⚙️ Proses Eksekusi

1. Membuat Queue
2. Spawn process per baris
3. Start semua process
4. Join (sinkronisasi)
5. Collect & reorder hasil



## 🧩 Parallel Architecture

```
        Main Process
              │
     ┌────────┴────────┐
     │                 │
  Worker-0         Worker-1
     │                 │
     └────────┬────────┘
              │
            Queue
              │
        Final Matrix
```



### 📐 Kompleksitas Teoretis

Ideal case:

```
O((n × m × p) / k)

k = jumlah process
```

Real case:

```
T_total = T_compute + T_overhead
```



# 📂 Struktur Project

```
📦 TUGAS 1
 ┣ 📜 LICENSE
 ┣ 📜 parallel.py       # Parallel matrix multiplication
 ┣ 📜 README.md         # Dokumentasi proyek
 ┗ 📜 sequential.py     # Sequential matrix multiplication
```



# 🚀 Quick Start

## 📌 Prerequisites

* Python 3.11
* Terminal/Command Prompt



## 🔹 Menjalankan Versi Sequential

```bash
python sequential.py
```

### 📤 Output (Real Execution)

```
=== SEQUENTIAL MATRIX MULTIPLICATION ===
A = [[2, 3, 1], [4, 0, 5]]
B = [[1, 2], [3, 4], [5, 6]]

Result = [[16, 22], [29, 38]]
Execution Time = 0.000014 seconds
```

✅ Untuk dataset kecil, sequential lebih cepat karena tidak ada overhead pembuatan process.



## ⚡ Menjalankan Versi Parallel

```bash
python parallel.py
```

### 📤 Output (Real Execution)

```
=== PARALLEL MATRIX MULTIPLICATION ===
A = [[2, 3, 1], [4, 0, 5]]
B = [[1, 2], [3, 4], [5, 6]]

Process row-0: [16, 22]
Process row-1: [29, 38]

Result = [[16, 22], [29, 38]]
Execution Time = 0.17165446281433105 seconds
```

⚠️ Parallel lebih lambat pada dataset kecil karena:

* Overhead pembuatan process
* Komunikasi antar process (IPC via Queue)
* Sinkronisasi dengan `join()`

Namun untuk dataset besar, parallel akan jauh lebih efisien.



# 🔬 Penjelasan Detail Implementasi

## 🔹 Sequential Flow

### Fungsi: `serial_multiply(A, B)`

```python
for i in range(len(A)):
    row_result = []
    for j in range(len(B[0])):
        value = 0
        for k in range(len(A[0])):
            value += A[i][k] * B[k][j]
        row_result.append(value)
```

### Mekanisme:

1. Loop `i` → iterasi baris matriks A
2. Loop `j` → iterasi kolom matriks B
3. Loop `k` → operasi perkalian & penjumlahan
4. Dieksekusi dalam satu proses

Benchmark:

```python
start = time.time()
execution_time = time.time() - start
```



## 🔴 Parallel Flow

### Worker Function: `multiply_row`

```python
def multiply_row(row_index, row_values, matrix_b, q):
```

Setiap process:

* Menghitung satu baris hasil
* Menampilkan:

```
Process row-X: [...]
```

* Mengirim hasil ke Queue:

```python
q.put((row_index, result_row))
```



### Fungsi Utama: `parallel_multiply(A, B)`

Langkah eksekusi:

* 1️⃣ Membuat Queue
* 2️⃣ Membuat process untuk tiap baris
* 3️⃣ `.start()` semua process
* 4️⃣ `.join()` menunggu semua selesai
* 5️⃣ Ambil hasil dari Queue
* 6️⃣ Susun ulang berdasarkan `row_index`

```python
for i, row in enumerate(A):
    p = Process(target=multiply_row, args=(i, row, B, q))
    p.start()
```

Sinkronisasi:

```python
for p in processes:
    p.join()
```



## 🧩 Arsitektur Parallel Execution

```
        Main Process
              │
     ┌────────┴────────┐
     │                 │
  Row-0 Process     Row-1 Process
     │                 │
     └────────┬────────┘
              │
            Queue
              │
        Final Result Matrix
```



# 📈 Perbandingan Performance (Arsitektur)

| Aspek        | 🔹 Sequential | ⚡ Parallel                      |
| ------------ | ------------- | ------------------------------- |
| Eksekusi     | Linear        | Multi-process                   |
| CPU Usage    | 1 Core        | Multi-core                      |
| Memory       | Rendah        | Lebih tinggi (process overhead) |
| Overhead     | Tidak ada     | Ada                             |
| Skalabilitas | Terbatas      | Tinggi                          |



## 🧠 Experimental Insight

Jika:

```
Computation Cost < Process Creation Cost
```

→ Sequential lebih optimal.

Parallel efektif hanya ketika workload cukup besar.



# 💡 Konsep & Best Practices

### Gunakan Sequential jika:

* Dataset kecil
* Task dependent
* Resource terbatas

### Gunakan Parallel jika:

* CPU-bound workload
* Dataset besar
* Core CPU > 1
* Independent computation



## 🚀 Potential Improvements

* Implement `multiprocessing.Pool`
* Benchmark otomatis berbagai ukuran matriks
* Integrasi `NumPy`
* Visualisasi grafik performa
* Eksperimen dengan shared memory



# 🛠 Tech Stack

| Tool            | Fungsi                    |
| --------------- | ------------------------- |
| Python 3.11     | Language                  |
| multiprocessing | Process-based parallelism |
| Queue           | IPC                       |
| time            | Benchmark                 |



# 📚 Referensi

* Real Python — Parallel Processing
* SuperFastPython — Multiprocessing Guide
* CMU — Foundations of Parallel Computing


# 🖋️ Author

<div align="center">

### Lifyana Nailah Azzahra  
**NIM:** 152024107  
Institut Teknologi Nasional (ITENAS)

### 🔗 Connect

<a href="https://github.com/Lifyhzz" target="_blank">
  <img src="https://img.shields.io/badge/GitHub-Profile-black?style=for-the-badge&logo=github"/>
</a>

<a href="mailto:lifyana@gmail.com">
  <img src="https://img.shields.io/badge/Email-Contact-orange?style=for-the-badge&logo=gmail"/>
</a>

</div>

<div align="center">
<br>

**IFB-206 — Komputasi Paralel & Sistem Terdistribusi**  
Informatika ITENAS — 2026 

</div>