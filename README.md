<div align="center">

# 🐱 KUCING DAPUR: ESTETIK COOKING CHAOS

<img src="assets/image/bg_menu.png" alt="Kucing Dapur Banner" width="100%" style="border-radius: 10px; box-shadow: 0px 0px 20px rgba(139,69,19,0.5);">

<br><br>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Engine-Pygame-FFD43B?style=for-the-badge&logo=python&logoColor=blue)
![Genre](https://img.shields.io/badge/Genre-Time_Management-orange?style=for-the-badge)

<br>
    
**"Masak Cepat, Sajikan Tepat!"**
<br>
Game simulasi memasak *fast-paced* dengan visual estetik. Racik bahan (Ikan, Susu, Kucing?) sesuai pesanan sebelum waktu habis!

[View Features](#-key-features) • [Technical Review](#-technical-retrospective) • [Installation](#-installation)

</div>

---

## 🍳 About The Game

**Kucing Dapur** adalah game ketangkasan memori dan kecepatan tangan. Pemain berperan sebagai koki yang harus menyusun bahan makanan sesuai resep yang muncul secara acak. Semakin tinggi skor, semakin panjang dan rumit resep yang harus diselesaikan.

Game ini menonjolkan sisi **Estetika Visual** dengan penggunaan palet warna *earthy tone*, font kustom yang lucu, dan animasi UI yang halus.

---

## ✨ Key Features

### 📜 Dynamic Recipe System
Resep tidak statis! Sistem akan mengacak kombinasi bahan (`Ikan`, `Susu`, `Kucing`) setiap kali pesanan selesai.
* **Adaptive Difficulty:** Jika skor > 80, resep menjadi 2 bahan. Jika skor > 200, resep menjadi 3 bahan.

### 🎨 Juicy UI Feedback
* **Button Pop:** Tombol bahan akan membesar (*scale up*) saat ditekan, memberikan kepuasan visual (*game feel*) kepada pemain.
* **Pulsing Text:** Judul dan elemen penting berdenyut halus menggunakan fungsi sinus matematika agar terasa "hidup".

### ⏳ Survival Mechanics
* **Time Attack:** Kamu hanya punya 90 detik.
* **Lives System:** Salah masukan bahan = Nyawa berkurang. Habis nyawa = Game Over.

---

## 🧐 Technical Retrospective

*Analisis teknis mendalam mengenai struktur kode game ini.*

### ✅ Kelebihan (Strengths)
1.  **Robust Asset Loader:** Fungsi `load_image` dilengkapi dengan *Error Handling* (`try-except`). Jika gambar hilang, game akan memberi pesan error yang jelas di terminal, bukan langsung *crash* tanpa jejak.
2.  **Modular UI Placement:** Menggunakan `pygame.Rect` untuk mendefinisikan area panel (Header, Resep, Masak) secara terpisah, sehingga tata letak UI rapi dan mudah diatur ulang.
3.  **User Feedback Loop:** Implementasi visual feedback (tombol membesar & partikel bintang) saat sukses mencocokkan resep meningkatkan *User Experience (UX)* secara drastis.

### ⚠️ Kekurangan (Areas for Improvement)
1.  **Input-Logic Coupling:** Logika pengecekan resep (`if prepared == recipe`) masih bercampur di dalam *Event Loop*. *Next update: Sebaiknya dipisah ke fungsi tersendiri seperti `check_recipe()` agar kode lebih bersih.*
2.  **Hardcoded Coordinates:** Posisi tombol masih menggunakan koordinat layar absolut (`SCREEN_WIDTH // 4`). *Next update: Gunakan sistem layout relatif atau anchoring agar responsif terhadap perubahan resolusi layar.*
3.  **Single Sprite Sheet Absence:** Gambar dimuat satu per satu. Untuk performa lebih berat, sebaiknya menggunakan *Texture Atlas* / *Sprite Sheet*.

---

## 🛠️ Tools Used

* **Language:** Python 3.10+
* **Library:** Pygame Community Edition
* **Design:** Aset gambar visual flat design & Font kustom (`font_lucu.ttf`)
* **Version Control:** Git

---

## 🕹 Controls

| Input | Aksi |
| :---: | :--- |
| **Klik Kiri (Mouse)** | Memilih Bahan / Navigasi Menu |
| **Hover Mouse** | Efek sorot pada tombol |

---

## 💻 Installation

1.  **Clone Repository**
    ```bash
    git clone [https://github.com/kyyyyykyyy/kucing-dapur.git](https://github.com/kyyyyykyyy/kucing-dapur.git)
    ```

2.  **Masuk ke Folder**
    ```bash
    cd kucing-dapur
    ```

3.  **Install Pygame**
    ```bash
    pip install pygame
    ```

4.  **Mulai Memasak!**
    ```bash
    python main.py
    ```

---

<div align="center">
  
  ### 👨‍💻 Developed by **Muhamad Adzky Maulana**
  
  <a href="https://github.com/kyyyyykyyy">
    <img src="https://img.shields.io/badge/GitHub-kyyyyykyyy-181717?style=for-the-badge&logo=github" alt="GitHub">
  </a>
  
  <p>Aceh, Indonesia</p>
  
</div>
