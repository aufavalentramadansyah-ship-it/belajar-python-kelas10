print("=== KALKULATOR KAS MPK ===")


saldo_awal = int(input("Masukkan saldo awal kas: "))
pemasukan = int(input("Masukan total pemasukan minggu ini: "))
pengeluaran = int(input("Masukan total pengeluaran minggu ini: "))


sisa_saldo = saldo_awal + pemasukan - pengeluaran


print("\n--- LAPORAN SINGKAT ---")
print(f"Sisa saldo akhir MPK: Rp{sisa_saldo:,}")


if sisa_saldo < 0:
    print("STATUS: DEFISIT!  Pengeluaran melebihi kas yang tersedia!")
elif sisa_saldo <= 200000:
    print("STATUS: WASPADA! Saldo menipis (dibawah batas aman Rp200000).")
else:
    print("STATUS: AMAN. Kas mencukupi untuk kegiatan MPK minggu ini.")