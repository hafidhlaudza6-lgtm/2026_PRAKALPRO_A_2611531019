n = int(input())
kas = {}

for _ in range(n):
    nama, nominal = input().split()
    nominal = int(nominal)
    if nama in kas:
        kas[nama] += nominal
    else:
        kas[nama] = nominal

for nama, total in kas.items():
    print(f"{nama}: {total}")

print(f"Total kas: {sum(kas.values())}")

top_nama = None
top_total = 0
for nama, total in kas.items():
    if total > top_total:
        top_nama = nama
        top_total = total

print(f"Top contributor: {top_nama} ({top_total})")