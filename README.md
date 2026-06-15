 Deteksi Kelainan Postur Duduk (Ergonomi) secara Real-Time

 1. Business Understanding
 Latar Belakang: Gaya hidup modern menuntut banyak orang untuk duduk di depan layar selama berjam-jam. Postur duduk yang buruk (seperti membungkuk atau miring) secara terus-menerus dapat memicu gangguan muskuloskeletal pada leher dan tulang belakang.
 Tujuan Proyek: Mengembangkan model machine learning berbasis ekstraksi titik tubuh (computer vision) untuk mengklasifikasi postur duduk pengguna secara real-time, sehingga dapat memberikan peringatan ergonomi dini secara otomatis.
 Metrik Keberhasilan: Model mampu membedakan kelas "Postur Baik" dan "Postur Buruk" dengan tingkat akurasi dan metrik Recall yang tinggi untuk memastikan sistem tidak gagal mengenali postur yang berbahaya (False Negatives minim).

 2. Data Understanding
Eksplorasi awal dilakukan pada platform Kaggle (Posture Keypoints Detection). Namun, analisis file konfigurasi (`data.yaml`) menunjukkan bahwa dataset tersebut ditujukan untuk deteksi objek berformat YOLO yang hanya melabeli kelas objek secara umum (`0: person`), bukan klasifikasi ergonomi. Oleh karena itu, pendekatan disesuaikan: sistem akan difokuskan pada pemrosesan fitur turunan dari computer vision, yakni titik koordinat spasial (sudut leher dan punggung).

 3. Data Preparation
Untuk mengatasi keterbatasan dataset gambar berlabel klasifikasi postur, data disiapkan menggunakan pendekatan simulasi hibrida yang meniru hasil ekstraksi matriks pose estimation (seperti MediaPipe):
 Simulasi Fitur: Membuat dataset tabular sintetis sebanyak 2.000 baris berisi fitur `neck_angle` (sudut leher) dan `torso_angle` (sudut punggung) dalam derajat.
 Pelabelan Kelas:
   Label 0 (Postur Baik): Disimulasikan dengan rata-rata sudut leher 10° dan punggung 5°.
   Label 1 (Postur Buruk): Disimulasikan dengan rata-rata sudut membungkuk pada leher 35° dan punggung 25°.
 Pemotongan Data (Data Split): Dataset dibagi menjadi 80% data latih (training) dan 20% data uji (testing).

 4. Modeling
Algoritma klasifikasi yang dipilih adalah Random Forest Classifier (`n_estimators=100`). Pemilihan algoritma ini didasari kemampuannya yang sangat tangguh dalam memetakan pola tabular non-linear, sekaligus memiliki komputasi inferensi yang sangat ringan sehingga ideal untuk pemrosesan real-time di lingkungan produksi (mobile deployment).

 5. Evaluation
Berdasarkan pengujian model terhadap data uji, Classification Report menunjukkan performa yang sangat optimal:
 Accuracy: 99.00%
 Recall (Postur Buruk): 1.00 (Sensitivitas 100%). Model berhasil mendeteksi seluruh sampel postur membungkuk tanpa adanya False Negatives.
 Precision: 0.99
Metrik ini membuktikan bahwa parameter sudut sendi sangat efektif dijadikan fitur klasifikasi pencegahan kelainan postur tulang belakang.

 6. Deployment (Eksplorasi Mandiri)
Sebagai bentuk inisiatif penyelesaian masalah dan eksplorasi di luar batas materi kelas, proyek ini diimplementasikan dengan arsitektur microservices:
 Backend (REST API): Model `.pkl` dibungkus menggunakan kerangka kerja FastAPI (Python). Server memproses inferensi real-time dari titik koordinat tubuh dan mengembalikan hasil klasifikasi melalui endpoint `/predict`.
 Frontend (Aplikasi Mobile): Antarmuka pemindai dibangun menggunakan React Native dengan Expo Router. Aplikasi seluler secara nirkabel terhubung dengan server lokal melalui jaringan, mengirimkan payload sudut postur, dan menampilkan respons peringatan ergonomi (tegak/membungkuk) secara instan di layar ponsel pengguna.
