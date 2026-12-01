Data = input("Masukkan absensi: ").split()
Data_ = input("Penyerahan tugas: ").split()

Tugas_yang_diserahkan = set(Data_)
Tugas_yang_belum_diserahkan = set(Data) - Tugas_yang_diserahkan

print(f"Submitted: {len(Tugas_yang_diserahkan)} students")
print(f"Not submitted: {len(Tugas_yang_belum_diserahkan)} students")

for nomor in Data:
    if nomor not in Tugas_yang_diserahkan:
        print(nomor)