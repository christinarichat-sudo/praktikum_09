LAPORAN PRAKTIKUM 09

KONSTRUKSI BINARY TREE KUSTOM & ALGORITMA TRAVERSAL (DFS & BFS)

A. IDENTITAS MAHASISWA

- Nama: [Christian Richard Tanggela]
- NIM: [250403010025]
- Kelas: [B]
- Mata Kuliah: INF105 – Struktur Data
- Modul: Praktikum 09

---

B. HASIL PRAKTIKUM

Praktikum ini membahas konstruksi Binary Tree menggunakan Python serta implementasi algoritma penelusuran Depth-First Search (DFS) dan Breadth-First Search (BFS).

Program dibuat menggunakan empat file:

1. "README.md"
2. "custom_queue.py"
3. "praktikum_09.py"
4. "test_praktikum_09.py"

C. HASIL EKSEKUSI PROGRAM

1. Properti Struktural

Hasil perhitungan:

- Tinggi Pohon: 2
- Jumlah Simpul: 6
- Jumlah Daun: 3

2. DFS Traversal

- Pre-Order: A, B, D, E, C, F
- In-Order: D, B, E, A, C, F
- Post-Order: D, E, B, F, C, A

3. BFS Traversal

- Level-Order: A, B, C, D, E, F

4. Rekonstruksi Pohon

Hasil Post-Order Rekonstruksi:

- D, E, B, F, C, A

5. Perhitungan Ukuran Direktori

Total ukuran direktori:

- Skripsi.pdf = 2.400 KB
- Laporan.docx = 600 KB
- Video_Demo.mp4 = 15.000 KB

Total = 18.000 KB.

D. DOKUMENTASI SCREENSHOT

1. Screenshot Hasil Eksekusi Program

[MASUKKAN SCREENSHOT HASIL python praktikum_09.py DI SINI]

2. Screenshot Hasil Pengujian Otomatis (unittest)

[MASUKKAN SCREENSHOT HASIL python -m unittest -v test_praktikum_09.py DI SINI]

E. JAWABAN PERTANYAAN ANALISIS

1. Berdasarkan pohon yang dibangun, termasuk kategori apakah pohon tersebut (Full, Complete, Perfect, atau Skewed Binary Tree)? Jelaskan alasan teknisnya!

Pohon tersebut tidak termasuk Full Binary Tree, Complete Binary Tree, Perfect Binary Tree, maupun Skewed Binary Tree.

Alasan teknisnya:

- Bukan Full Binary Tree karena simpul C hanya mempunyai satu anak, yaitu F.
- Bukan Complete Binary Tree karena posisi anak kiri C kosong, sedangkan anak kanannya terisi.
- Bukan Perfect Binary Tree karena tidak semua simpul internal mempunyai dua anak dan tidak semua daun berada pada tingkat yang sama.
- Bukan Skewed Binary Tree karena pohon tidak hanya memiliki satu arah percabangan. Terdapat percabangan kiri dan kanan pada simpul A dan B.

Dengan demikian, pohon tersebut merupakan Binary Tree umum yang tidak memenuhi keempat kategori tersebut.

2. Mengapa algoritma penghitungan ukuran total folder atau penghapusan direktori di sistem operasi wajib menggunakan pola Post-Order Traversal (LRN) dan bukan Pre-Order?

Post-Order Traversal menggunakan urutan Left, Right, Node, yaitu mengunjungi anak kiri, anak kanan, kemudian simpul induk.

Pola ini diperlukan karena penghitungan ukuran total folder harus menghitung ukuran seluruh file dan subfolder terlebih dahulu sebelum mendapatkan total ukuran folder induknya.

Begitu juga dalam penghapusan direktori, isi folder harus dihapus terlebih dahulu sebelum folder induknya dihapus.

Jika menggunakan Pre-Order, simpul induk dikunjungi terlebih dahulu sebelum anak-anaknya. Hal tersebut tidak sesuai untuk proses yang membutuhkan penyelesaian seluruh bagian di bawahnya terlebih dahulu.

Oleh karena itu, Post-Order lebih tepat digunakan untuk penghitungan ukuran total folder dan penghapusan direktori.

3. Dapatkah sebuah Binary Tree direkonstruksi secara unik jika hanya memiliki urutan Pre-Order dan Post-Order tanpa In-Order? Berikan contoh dua pohon berbeda yang memiliki urutan Pre-Order dan Post-Order yang sama!

Tidak selalu. Binary Tree tidak dapat direkonstruksi secara unik hanya dengan menggunakan urutan Pre-Order dan Post-Order, khususnya jika pohon memiliki simpul yang hanya mempunyai satu anak.

Contoh pohon pertama:

    A
   /
  B

Contoh pohon kedua:

  A
   \
    B

Kedua pohon tersebut berbeda bentuk, tetapi mempunyai hasil traversal yang sama:

- Pre-Order: A, B
- Post-Order: B, A

Dengan demikian, Pre-Order dan Post-Order saja tidak selalu cukup untuk menentukan bentuk Binary Tree secara unik. Urutan In-Order diperlukan untuk membantu menentukan posisi subtree kiri dan kanan.

---

F. KESIMPULAN

Berdasarkan praktikum yang telah dilakukan, dapat disimpulkan bahwa Binary Tree merupakan struktur data hierarkis yang memiliki hubungan antara simpul induk dan simpul anak.

Implementasi DFS meliputi Pre-Order, In-Order, dan Post-Order, sedangkan BFS menggunakan struktur LinkedQueue kustom untuk melakukan penelusuran berdasarkan tingkat.

Selain itu, praktikum ini memberikan pemahaman mengenai perhitungan properti struktural pohon, rekonstruksi Binary Tree, dan penerapan Post-Order dalam penghitungan ukuran direktori.

Seluruh program dan pengujian otomatis dikerjakan menggunakan Python dan didokumentasikan dalam repositori GitHub.