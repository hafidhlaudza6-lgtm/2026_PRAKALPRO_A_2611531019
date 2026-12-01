semua = input().split()
kumpul = input().split()
sudah = set(kumpul)
belum = set(semua) - sudah
print(f"Submitted: {len(sudah)} students")
print(f"Not submitted: {len(belum)} students")

for nomor in semua:
    if nomor not in sudah:
        print(nomor)