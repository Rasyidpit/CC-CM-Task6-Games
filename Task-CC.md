# 🎮 Tugas Praktikum Kelompok: CloudTap Arena (API Gateway + SQS + CloudWatch + Amplify)

## 🎯 Tujuan Tugas
Membangun aplikasi **Mini-Game CloudTap 10 Detik** dengan **Live Leaderboard** dan **Monitoring Dashboard** menggunakan **Amazon API Gateway (HTTP API)**, **Amazon SQS**, **AWS Lambda**, **Amazon DynamoDB**, **Amazon CloudWatch Dashboard**, dan **AWS Amplify**.

> **👥 Pembagian Peran Kelompok (3 Orang per Kelompok):**
> - **Anggota 1 (Database & Queue):** Mengerjakan Langkah 1 (DynamoDB & SQS Queue).
> - **Anggota 2 (Backend & API):** Mengerjakan Langkah 2 & Langkah 3 (2 Fungsi Lambda & API Gateway).
> - **Anggota 3 (Frontend, Monitoring & QA):** Mengerjakan Langkah 4, 5, & 6 (Amplify, CloudWatch Dashboard, & Testing).

> [!IMPORTANT]
> **WAJIB:** Pastikan semua anggota kelompok menggunakan region yang sama di pojok kanan atas AWS Console: **Asia Pacific (Singapore) `ap-southeast-1`**.

---

## 🚀 Langkah 1: Menyiapkan DynamoDB & Amazon SQS

1. **Buat Tabel DynamoDB:**
   - Buka AWS Console $\rightarrow$ cari **DynamoDB** $\rightarrow$ klik **Tables** di menu kiri $\rightarrow$ klik **Create table**.
   - **Table name:** `CloudTap-Leaderboard-NamaKelompok` *(ganti `NamaKelompok` dengan nama kelompok kalian, huruf sambung)*.
   - **Partition key:** ketik `id_skor` $\rightarrow$ tipe biarkan `String`.
   - Biarkan pengaturan lainnya default $\rightarrow$ klik **Create table**.
   - Tunggu beberapa detik sampai status tabel menjadi **Active**.

2. **Buat Antrean di Amazon SQS:**
   - Di kolom pencarian atas AWS Console, ketik **SQS** $\rightarrow$ klik **Simple Queue Service** $\rightarrow$ klik **Create queue**.
   - **Type:** Pilih **Standard**.
   - **Name:** `CloudTap-Queue-NamaKelompok`.
   - Scroll ke paling bawah, biarkan pengaturan lain default $\rightarrow$ klik **Create queue**.
   - Di halaman detail queue yang muncul, salin **URL** queue tersebut (contoh: `https://sqs.ap-southeast-1.amazonaws.com/289811819388/CloudTap-Queue-NamaKelompok`) dan simpan di Notepad.

---

## 🚀 Langkah 2: Membuat 2 Fungsi AWS Lambda

Kita akan membuat 2 fungsi Lambda di region **Singapore (`ap-southeast-1`)**.

### A. Lambda 1: `CloudTap-API-NamaKelompok` (Pintu Masuk API & Leaderboard)
1. Buka **Lambda** $\rightarrow$ klik **Create function** $\rightarrow$ pilih **Author from scratch**.
   - **Function name:** `CloudTap-API-NamaKelompok`
   - **Runtime:** Pilih **`Python 3.12`**.
   - Klik **Create function**.
2. **Pasang Izin IAM (SQS & DynamoDB):**
   - Klik tab **Configuration** $\rightarrow$ di menu kiri pilih **Permissions** $\rightarrow$ klik link **Role name** (teks warna biru, akan membuka tab baru IAM).
   - Di tab IAM tersebut, klik **Add permissions** $\rightarrow$ pilih **Attach policies**.
   - Cari dan centang **2 policy ini**:
     1. `AmazonSQSFullAccess`
     2. `AmazonDynamoDBReadOnlyAccess`
   - Klik **Add permissions** (setelah selesai, tutup tab IAM dan kembali ke tab Lambda).
3. **Masukkan Kode Program:**
   - Klik tab **Code** pada Lambda `CloudTap-API-NamaKelompok`.
   - Buka file `lambda/lambda_api.py` di repository ini, salin seluruh isinya, lalu tempelkan menggantikan seluruh isi `lambda_function.py` di editor Lambda.
   - **PENTING:** Ubah baris 8 & 9:
     - `SQS_QUEUE_URL` = tempel URL SQS Queue kalian dari Langkah 1.
     - `TABLE_NAME` = `CloudTap-Leaderboard-NamaKelompok`.
   - Klik tombol **Deploy** (tunggu sampai muncul notifikasi hijau *Successfully updated*).

### B. Lambda 2: `CloudTap-Worker-NamaKelompok` (Penyimpan Skor dari SQS)
1. Kembali ke halaman utama **Lambda** $\rightarrow$ klik **Create function** $\rightarrow$ **Author from scratch**.
   - **Function name:** `CloudTap-Worker-NamaKelompok`
   - **Runtime:** Pilih **`Python 3.12`**.
   - Klik **Create function**.
2. **Pasang Izin IAM (SQS & DynamoDB):**
   - Masuk ke tab **Configuration** $\rightarrow$ **Permissions** $\rightarrow$ klik **Role name** (buka tab baru IAM).
   - Klik **Add permissions** $\rightarrow$ **Attach policies**.
   - Cari dan centang **2 policy ini**:
     1. `AmazonSQSFullAccess`
     2. `AmazonDynamoDBFullAccess`
   - Klik **Add permissions** (tutup tab IAM, kembali ke tab Lambda).
3. **Masukkan Kode Program:**
   - Klik tab **Code** $\rightarrow$ salin seluruh isi `lambda/lambda_worker.py` ke `lambda_function.py` di Lambda.
   - **PENTING:** Ubah baris 8:
     - `TABLE_NAME` = `CloudTap-Leaderboard-NamaKelompok`.
   - Klik **Deploy**.
4. **Hubungkan Trigger dari SQS (WAJIB!):**
   - Masih di halaman `CloudTap-Worker-NamaKelompok`, di bagian atas (*Function overview*), klik tombol **+ Add trigger**.
   - **Select a source:** Cari dan pilih **`SQS`**.
   - **SQS queue:** Pilih `CloudTap-Queue-NamaKelompok`.
   - Biarkan Batch size = `10` dan pengaturan lain default $\rightarrow$ klik **Add**.

---

## 🚀 Langkah 3: Membuat API Gateway (HTTP API)

Kita buat 1 API Gateway untuk melayani 2 endpoint: `POST /score` dan `GET /leaderboard`.

1. Buka AWS Console $\rightarrow$ cari **API Gateway** $\rightarrow$ klik **Create API**.
2. Pada kotak **HTTP API** (paling kiri atas), klik tombol **Build**.
3. **Step 1 - Create and configure integrations:**
   - Klik **Add integration** $\rightarrow$ pilih **Lambda** $\rightarrow$ pilih `CloudTap-API-NamaKelompok`.
   - **API name:** `CloudTap-API-NamaKelompok` $\rightarrow$ klik **Next**.
4. **Step 2 - Configure routes:**
   - Pada baris route pertama, ubah **Method** menjadi **`POST`** dan **Resource path** menjadi **`/score`**. *(Integration target otomatis terisi `CloudTap-API-NamaKelompok`)*.
   - Klik tombol **Add route** di bawahnya:
     - Ubah **Method** menjadi **`GET`** dan **Resource path** menjadi **`/leaderboard`**.
     - **Integration target:** Pilih **`CloudTap-API-NamaKelompok`**.
   - Klik **Next**.
5. **Step 3 - Configure stages:**
   - Biarkan Stage name **`$default`** dan **Auto-deploy** menyala $\rightarrow$ klik **Next**.
6. **Step 4 - Review and create:**
   - Klik **Create**.
7. **Aktifkan CORS (WAJIB agar bisa diakses dari web Amplify!):**
   - Di menu sebelah kiri API Gateway, di bawah bagian **Develop**, klik **CORS**.
   - Klik tombol **Configure** di kanan atas.
   - **Access-Control-Allow-Origin:** Ketik `*` lalu klik tombol **Add**.
   - **Access-Control-Allow-Headers:** Ketik `content-type` lalu klik tombol **Add**.
   - **Access-Control-Allow-Methods:** Centang/pilih **`GET`**, **`POST`**, dan **`OPTIONS`**.
   - Scroll ke bawah $\rightarrow$ klik **Save**.
8. **Salin Invoke URL:**
   - Di menu kiri paling atas, klik nama API kalian (`CloudTap-API-NamaKelompok`) untuk kembali ke halaman utama API.
   - Salin **Invoke URL** (contoh: `https://xyz123.execute-api.ap-southeast-1.amazonaws.com`). *(Jangan pakai garis miring `/` di paling belakang)*.

---

## 🚀 Langkah 4: Deploy Game ke AWS Amplify

1. Buka file `frontend/index.html` di VS Code atau Notepad.
2. Cari baris di bagian `<script>`:
   ```javascript
   const API_BASE_URL = 'ISI_INVOKE_URL_API_GATEWAY_DISINI';
   ```
3. Ganti teks di dalam tanda kutip dengan **Invoke URL** dari Langkah 3 (pastikan **tidak ada** tanda `/` di akhir URL, contoh benar: `'https://xyz123.execute-api.ap-southeast-1.amazonaws.com'`).
4. **Save** file `index.html`.
5. Kompres/Zip file `index.html` **secara langsung** (klik kanan `index.html` $\rightarrow$ Compress / Send to ZIP) menjadi `cloudtap-game.zip`. *(Pastikan di dalam ZIP langsung ada `index.html`, bukan folder lagi)*.
6. Buka AWS Console $\rightarrow$ cari **AWS Amplify** $\rightarrow$ klik **Create new app** (atau **New app** $\rightarrow$ **Host web app**).
7. Pilih **Deploy without Git provider** $\rightarrow$ klik **Next**.
   - **App name:** `cloudtap-ui-namakelompok`
   - **Environment name:** `prod`
   - Pilih **Drag and drop** $\rightarrow$ tarik file `cloudtap-game.zip`.
   - Klik **Save and deploy** $\rightarrow$ tunggu ±15 detik sampai muncul link `https://prod.xxxx.amplifyapp.com`.

---

## 🚀 Langkah 5: Membuat Live Monitoring di Amazon CloudWatch Dashboard

Agar kelompok kalian bisa memantau trafik pemain game secara *real-time* (seperti di LKS):

1. Buka AWS Console $\rightarrow$ cari **CloudWatch** $\rightarrow$ di menu kiri klik **Dashboards** $\rightarrow$ klik **Create dashboard**.
2. **Dashboard name:** `CloudTap-Monitor-NamaKelompok` $\rightarrow$ klik **Create dashboard**.
3. **Widget 1 (Grafik Request Game / Lambda Invocations):**
   - Pilih tipe widget **Line** $\rightarrow$ klik **Next**.
   - Pilih **Metrics** $\rightarrow$ klik **Configure**.
   - Klik **Lambda** $\rightarrow$ klik **By Function Name**.
   - Centang baris **`CloudTap-API-NamaKelompok`** dan **`CloudTap-Worker-NamaKelompok`** dengan Metric Name **`Invocations`**.
   - Klik **Create widget**.
4. **Widget 2 (Grafik Antrean SQS):**
   - Klik tombol **+ (Add widget)** di kanan atas dashboard $\rightarrow$ pilih **Number** (atau **Line**) $\rightarrow$ **Next** $\rightarrow$ **Metrics** $\rightarrow$ **Configure**.
   - Klik **SQS** $\rightarrow$ klik **Queue Metrics**.
   - Centang **`CloudTap-Queue-NamaKelompok`** dengan Metric Name **`NumberOfMessagesSent`**.
   - Klik **Create widget**.
5. Klik **Save** di kanan atas dashboard!

---

## 🚀 Langkah 6: Pengujian & Lomba Skor di Kelas!

1. Buka link **AWS Amplify** (`https://prod.xxxx.amplifyapp.com`) di HP atau laptop kalian (boleh bagikan link ke teman sekelas supaya makin ramai!).
2. Masukkan **Nickname / Nama** dan **Nama Kelompok**.
3. Klik **MULAI GAME (10 DETIK)**, lalu klik tombol target secepat mungkin selama 10 detik!
4. Setelah waktu habis:
   - Skor otomatis dikirim ke API Gateway $\rightarrow$ masuk SQS $\rightarrow$ diproses Worker $\rightarrow$ masuk DynamoDB!
   - Tunggu ±2 detik lalu klik tombol **🔄 Refresh Leaderboard** $\rightarrow$ nama dan skor kalian langsung muncul di **Top 10 Leaderboard**!
5. **Cek CloudWatch Dashboard:**
   - Buka dashboard `CloudTap-Monitor-NamaKelompok` $\rightarrow$ klik tombol refresh di kanan atas (ubah rentang waktu ke `15m` atau `1h`) $\rightarrow$ lihat grafik lonjakan pemain dan jumlah pesan SQS yang masuk!

---

## 🧹 Pembersihan (Wajib Dilakukan Sebelum Pulang!)

Agar akun AWS tetap rapi dan bersih:
1. **Amplify App:** Buka Amplify $\rightarrow$ pilih app $\rightarrow$ **App settings** $\rightarrow$ **General settings** $\rightarrow$ **Delete app**.
2. **API Gateway:** Buka API Gateway $\rightarrow$ pilih API $\rightarrow$ **Actions** $\rightarrow$ **Delete**.
3. **CloudWatch Dashboard:** Buka CloudWatch $\rightarrow$ Dashboards $\rightarrow$ centang dashboard $\rightarrow$ **Delete**.
4. **2 Fungsi Lambda:** Buka Lambda $\rightarrow$ hapus `CloudTap-API-*` dan `CloudTap-Worker-*`.
5. **SQS & DynamoDB:** Hapus SQS Queue dan Tabel DynamoDB yang dibuat.
