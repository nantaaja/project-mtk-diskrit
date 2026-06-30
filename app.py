import streamlit as st

# Fungsi Teori Bilangan: Caesar Cipher Modulo 62
def enkripsi_modulo(teks_asli):
    teks_sandi = ""
    for char in teks_asli:
        if char.islower():
            p = ord(char) - ord('a')       # Indeks 0-25
        elif char.isupper():
            p = ord(char) - ord('A') + 26  # Indeks 26-51
        elif char.isdigit():
            p = ord(char) - ord('0') + 52  # Indeks 52-61
        else:
            return None # Menolak simbol
        
        # Rumus utama
        c = (p + 9) % 62
        
        # Kembalikan indeks c menjadi karakter
        if 0 <= c <= 25:
            teks_sandi += chr(c + ord('a'))
        elif 26 <= c <= 51:
            teks_sandi += chr(c - 26 + ord('A'))
        elif 52 <= c <= 61:
            teks_sandi += chr(c - 52 + ord('0'))
            
    return teks_sandi

def dekripsi_modulo(teks_sandi):
    kunci = 9
    teks_asli = ""
    
    for char in teks_sandi:
        # Menentukan indeks karakter sandi (C) pada semesta 62 karakter
        if char.islower():
            c = ord(char) - ord('a')       # Indeks 0-25
        elif char.isupper():
            c = ord(char) - ord('A') + 26  # Indeks 26-51
        elif char.isdigit():
            c = ord(char) - ord('0') + 52  # Indeks 52-61
        else:
            teks_asli += char
            continue

        # Eksekusi Rumus Dekripsi Modulo
        p = (c - kunci) % 62

        # Memetakan kembali indeks (P) menjadi karakter huruf/angka
        if 0 <= p <= 25:
            teks_asli += chr(p + ord('a'))
        elif 26 <= p <= 51:
            teks_asli += chr(p - 26 + ord('A'))
        elif 52 <= p <= 61:
            teks_asli += chr(p - 52 + ord('0'))
            
    return teks_asli

# UI Aplikasi Web
st.title("Sistem Validasi Password 8 Karakter")
st.write("Pendekatan Kombinatorika dan Teori Bilangan")
st.markdown("---")

# Input
password = st.text_input("Masukkan Password Baru (Harus huruf dan angka):", type="password")

# Logika Pohon Keputusan (Decision Tree)
if st.button("Validasi & Enkripsi"):
    if not password:
        st.warning("Password tidak boleh kosong!")
    elif len(password) != 8:
        st.error("REKOMENDASI: Password Ditolak! Panjang harus mutlak 8 karakter.")
    elif password.isalpha():
        st.error("REKOMENDASI: Password Ditolak! Hanya berisi huruf, butuh kombinasi angka.")
    elif password.isdigit():
        st.error("REKOMENDASI: Password Ditolak! Hanya berisi angka, butuh kombinasi huruf.")
    elif not password.isalnum():
        st.error("REKOMENDASI: Password Ditolak! Sistem ini hanya menerima huruf dan angka (tanpa simbol).")
    else:
        # Jika lolos semua validasi
        st.success("STATUS KEAMANAN: Valid & Aman untuk diproses.")
        
        # Proses Teori Bilangan
        hasil_cipher = enkripsi_modulo(password)
        hasil_balik = dekripsi_modulo(hasil_cipher)
        
        st.info("Log Proses Teori Bilangan (Caesar Cipher Mod 62, K=9):")
        st.code(f"Plaintext Awal  : {password}\nCiphertext      : {hasil_cipher}\nHasil Dekripsi  : {hasil_balik}")