# Pengetahuan Dasar Jaringan Saraf Tiruan

## Jaringan Saraf Tiruan

Jaringan saraf tiruan (JST) adalah model machine learning yang terinspirasi dari cara kerja otak. JST terdiri dari banyak neuron yang tersusun dalam lapisan (input, hidden, output) dan dihubungkan oleh bobot. JST belajar dengan menyesuaikan bobot agar keluarannya mendekati jawaban yang benar.

## Neuron

Neuron adalah unit hitung terkecil dalam jaringan saraf. Neuron menerima beberapa masukan, mengalikannya dengan bobot, menjumlahkannya dengan bias, lalu meneruskan hasilnya melalui fungsi aktivasi.

## Bobot dan Bias

Bobot menentukan seberapa besar pengaruh sebuah masukan terhadap neuron. Bias adalah nilai tambahan yang menggeser hasil penjumlahan sehingga neuron lebih fleksibel. Bobot dan bias adalah parameter yang diperbarui saat pelatihan.

## Hidden Layer

Hidden layer (lapisan tersembunyi) adalah lapisan di antara input dan output. Lapisan ini mengolah fitur dari input menjadi representasi yang lebih berguna. Jumlah neuron di hidden layer adalah hyperparameter yang dipilih oleh perancang jaringan.

## Fungsi Aktivasi ReLU

ReLU (Rectified Linear Unit) adalah fungsi aktivasi yang mengembalikan nol untuk nilai negatif dan mengembalikan nilai itu sendiri untuk nilai positif, yaitu f(x) = max(0, x). ReLU sederhana, cepat dihitung, dan banyak dipakai di hidden layer.

## Softmax

Softmax adalah fungsi aktivasi di lapisan output untuk klasifikasi banyak kelas. Softmax mengubah sekumpulan nilai menjadi probabilitas yang jumlahnya 1, sehingga kelas dengan nilai tertinggi mendapat probabilitas terbesar.

## Forward Propagation

Forward propagation adalah proses menghitung keluaran jaringan dari input, bergerak maju dari input layer melalui hidden layer sampai output layer.

## Backpropagation

Backpropagation adalah algoritma untuk menghitung seberapa besar tiap bobot berkontribusi pada kesalahan jaringan. Kesalahan dihitung di output, lalu dirambatkan mundur ke lapisan sebelumnya dengan aturan rantai (chain rule). Gradien yang diperoleh dipakai untuk memperbarui bobot.

## Gradient Descent

Gradient descent adalah metode optimasi yang memperbarui bobot ke arah berlawanan dari gradien loss supaya loss mengecil. Besar langkahnya diatur oleh learning rate.

## Learning Rate

Learning rate adalah hyperparameter yang menentukan besar langkah pembaruan bobot pada gradient descent. Nilai terlalu besar membuat pelatihan tidak stabil, nilai terlalu kecil membuat pelatihan lambat.

## Epoch

Epoch adalah satu putaran lengkap ketika seluruh data latih dilewatkan ke jaringan satu kali selama pelatihan.

## Loss Cross-Entropy

Cross-entropy adalah fungsi loss yang umum dipakai untuk klasifikasi. Nilainya kecil ketika jaringan memberi probabilitas tinggi pada kelas yang benar.

## Overfitting

Overfitting terjadi ketika model terlalu menghafal data latih sehingga akurasi pada data latih tinggi tetapi akurasi pada data baru rendah. Penyebabnya antara lain data terlalu sedikit atau model terlalu kompleks. Solusinya: menambah dan memvariasikan data, memakai regularisasi, atau mengurangi kompleksitas model.

## Cross-Validation

Cross-validation (k-fold) adalah teknik evaluasi dengan membagi data menjadi k bagian. Model dilatih pada k-1 bagian dan diuji pada satu bagian sisanya, diulang k kali, lalu akurasinya dirata-ratakan.

## TF-IDF

TF-IDF adalah cara memberi bobot pada kata: kata yang sering muncul di sebuah dokumen tetapi jarang muncul di dokumen lain mendapat bobot tinggi. TF (term frequency) menghitung kemunculan kata, sedangkan IDF (inverse document frequency) menurunkan bobot kata yang umum.

## Klasifikasi Intent

Klasifikasi intent adalah tugas menebak maksud (intent) dari sebuah kalimat, misalnya salam, minta jam, atau mencatat sesuatu. Hasil tebakan dipakai chatbot untuk memilih aksi yang sesuai.
