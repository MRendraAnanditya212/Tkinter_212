import tkinter as tk
from tkinter import ttk

# Fungsi untuk tombol "Hasil Prediksi"
def hasil_prediksi():
    output_label.config(text="Hasil Prediksi: Teknologi Informasi")

# Membuat jendela utama
root = tk.Tk()
root.title("Aplikasi Prediksi Prodi Pilihan")
root.geometry("400x600")
root.resizable(False, False)
root.configure(bg="#f0f4f7")

# Judul
judul_label = tk.Label(
    root,
    text="Aplikasi Prediksi Prodi Pilihan",
    font=("Arial", 16, "bold"),
    bg="#f0f4f7",
    fg="#2c3e50"
)
judul_label.pack(pady=15)

# Frame untuk input nilai
frame_input = tk.Frame(root, bg="#f0f4f7")
frame_input.pack(pady=10)

# Daftar nama input (Nilai 1 - Nilai 10)
nilai_list = [f"Nilai {i}" for i in range(1, 11)]
entries = {}

# Membuat input untuk tiap nilai
for i, nilai in enumerate(nilai_list):
    label = tk.Label(frame_input, text=f"{nilai}:", font=("Arial", 11), bg="#f0f4f7")
    label.grid(row=i, column=0, padx=10, pady=5, sticky="w")
    
    entry = ttk.Entry(frame_input, width=10)
    entry.grid(row=i, column=1, pady=5)
    entries[nilai] = entry

# Tombol hasil prediksi
tombol_prediksi = ttk.Button(
    root,
    text="Hasil Prediksi",
    command=hasil_prediksi
)
tombol_prediksi.pack(pady=20)

# Label hasil keluaran
output_label = tk.Label(
    root,
    text="Hasil Prediksi: -",
    font=("Arial", 12, "bold"),
    bg="#f0f4f7",
    fg="#1a5276"
)
output_label.pack(pady=10)

# Menjalankan aplikasi
root.mainloop()



