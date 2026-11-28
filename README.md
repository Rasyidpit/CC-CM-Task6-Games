# 🎮 Sesi Materi: CloudTap Arena — Mini-Game & Live Leaderboard (28 November 2026)

Selamat datang di sesi materi Cloud Computing tanggal **28 November 2026**. Khusus untuk teman-teman RPL, hari ini kita akan membangun **Mini-Game Web Interaktif + Live Leaderboard** bernama **CloudTap Arena** menggunakan arsitektur **Event-Driven Serverless** dan **Observability** standar **LKS Cloud Computing**!

## 🎯 Konsep & Arsitektur
Pemain bermain mini-game klik cepat 10 detik di web **AWS Amplify**:
1. Saat game selesai, browser mengirim skor ke **Amazon API Gateway (HTTP API)** (`POST /score`).
2. **Lambda API** langsung memasukkan skor ke antrean **Amazon SQS** *(agar jika ratusan siswa bermain bersamaan, database tidak kewalahan)*.
3. **Lambda Worker** otomatis ter-trigger oleh **SQS** untuk menyimpan skor ke **Amazon DynamoDB**.
4. Browser mengambil daftar juara (**Top 10 Live Leaderboard**) melalui `GET /leaderboard`.
5. Trafik pemain dan antrean dipantau secara *real-time* menggunakan **Amazon CloudWatch Dashboard**!

## 📂 Struktur Repository
- `lambda/lambda_api.py` — Backend API Gateway (`POST /score` ke SQS dan `GET /leaderboard` dari DynamoDB).
- `lambda/lambda_worker.py` — Worker otomatis (*SQS Trigger*) untuk menyimpan skor ke DynamoDB.
- `frontend/index.html` — Mini-game **CloudTap 10 Detik** + **Live Leaderboard** siap deploy ke **AWS Amplify**.
- `Task-CC.md` — Panduan praktikum kelompok langkah demi langkah (detail & teruji).

## 🛠️ Services yang Digunakan
- **Amazon API Gateway (HTTP API)** *(Baru)*: Mengelola 2 endpoint sekaligus (`POST /score` dan `GET /leaderboard`) + CORS.
- **Amazon SQS** *(Baru)*: Antrean pesan (*Message Queue*) untuk menampung lonjakan kiriman skor pemain.
- **Amazon CloudWatch Dashboard** *(Baru)*: Dashboard monitoring grafik jumlah request API & antrean SQS secara live.
- **AWS Lambda, DynamoDB, & Amplify**: Backend serverless, database NoSQL, dan hosting web game.

## 📋 Materi Tugas
👉 **Buka Tugas Praktikum:** [Task-CC.md](./Task-CC.md)
