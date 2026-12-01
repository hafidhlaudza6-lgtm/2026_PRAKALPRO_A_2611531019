Absensi = input().split()
yang_ada = input().split()
hadir = set(yang_ada)
belum_hadir = set(Absensi) - hadir
print(f"Submitted: {len(hadir)} students")
print(f"Not submitted: {len(belum_hadir)} students")

for nomor in Absensi:
    if nomor not in hadir:
        print(nomor)