# backend/services/question_mapping.py
QUESTION_TO_ANALYSIS_MAP = {
    # A. Analisis Deskriptif (1-10)
    "Bagaimana cara melihat total penjualan secara keseluruhan?": "sales_trend",
    "Bagaimana menghitung rata-rata penjualan per bulan?": "sales_trend", 
    "Bagaimana mencari produk terlaris?": "product_performance",
    "Bagaimana mengetahui pelanggan dengan pembelian terbanyak?": "customer_segmentation",
    "Bagaimana menghitung persentase pertumbuhan penjualan dari bulan ke bulan?": "growth_analysis",
    "Bagaimana mencari nilai maksimum dan minimum dari kolom tertentu?": "general_analysis",
    "Bagaimana menghitung distribusi penjualan berdasarkan kategori produk?": "product_performance",
    "Bagaimana menghitung rasio pelanggan baru dan pelanggan lama?": "customer_segmentation",
    "Bagaimana membuat summary statistik dari dataset?": "general_analysis",
    "Bagaimana menghitung total transaksi per kota atau cabang?": "sales_trend",
    
    # B. Analisis Eksploratif (11-20)
    "Bagaimana mencari korelasi antara dua variabel?": "correlation_analysis",
    "Bagaimana mendeteksi outlier dalam data penjualan?": "outlier_detection", 
    "Bagaimana melihat tren penjualan berdasarkan waktu?": "sales_trend",
    "Bagaimana mengetahui variabel yang paling berpengaruh terhadap target?": "correlation_analysis",
    "Bagaimana menghitung perbedaan rata-rata antar dua kelompok?": "general_analysis",
    "Bagaimana mengetahui pola pembelian pelanggan tertentu?": "customer_segmentation",
    "Bagaimana mengelompokkan pelanggan berdasarkan perilaku belanja?": "customer_segmentation",
    "Bagaimana melihat distribusi data dalam bentuk visual?": "general_analysis",
    "Bagaimana mendeteksi nilai hilang dalam dataset?": "data_health",
    "Bagaimana melakukan imputasi untuk nilai yang hilang?": "data_health",
    
    # C. Analisis Prediktif (21-30)
    "Bagaimana membuat prediksi penjualan untuk bulan depan?": "sales_trend",
    "Bagaimana membuat model regresi sederhana?": "correlation_analysis",
    "Bagaimana memprediksi pelanggan yang akan churn?": "customer_segmentation",
    "Bagaimana memilih model machine learning terbaik?": "general_analysis",
    "Bagaimana membagi dataset menjadi data train dan test?": "general_analysis",
    "Bagaimana melakukan validasi silang?": "general_analysis",
    "Bagaimana menghitung metrik evaluasi?": "general_analysis",
    "Bagaimana menampilkan importance dari tiap fitur?": "correlation_analysis",
    "Bagaimana menyimpan dan memuat ulang model?": "general_analysis",
    "Bagaimana membuat prediksi otomatis dari input user?": "general_analysis",
    
    # D. Data Preparation (31-40)
    "Bagaimana membaca file CSV atau Excel dengan pandas?": "general_analysis",
    "Bagaimana menghapus duplikasi data?": "data_health",
    "Bagaimana mengganti nama kolom dalam dataframe?": "general_analysis",
    "Bagaimana mengubah tipe data kolom?": "general_analysis",
    "Bagaimana memfilter data berdasarkan kondisi tertentu?": "general_analysis",
    "Bagaimana menggabungkan dua dataset?": "general_analysis",
    "Bagaimana menambahkan kolom baru hasil perhitungan?": "general_analysis",
    "Bagaimana melakukan encoding pada variabel kategorikal?": "general_analysis",
    "Bagaimana melakukan normalisasi atau standarisasi data numerik?": "general_analysis",
    "Bagaimana menyimpan dataset hasil olahan menjadi file baru?": "general_analysis",
    
    # E. Visualisasi Data (41-50)
    "Bagaimana membuat grafik batang penjualan per produk?": "product_performance",
    "Bagaimana membuat grafik garis untuk tren waktu?": "sales_trend",
    "Bagaimana membuat pie chart untuk proporsi kategori produk?": "product_performance",
    "Bagaimana membuat heatmap untuk korelasi antar variabel?": "correlation_analysis",
    "Bagaimana membuat scatter plot antara dua variabel numerik?": "correlation_analysis",
    "Bagaimana menambahkan label dan judul pada grafik?": "general_analysis",
    "Bagaimana menampilkan beberapa grafik dalam satu layout?": "general_analysis",
    "Bagaimana menyimpan grafik sebagai file gambar?": "general_analysis",
    "Bagaimana membuat dashboard interaktif sederhana?": "general_analysis",
    "Bagaimana membuat visualisasi otomatis dari dataset?": "general_analysis"
}