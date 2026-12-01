number_of_rows = 4
seats_per_row = 5
# Write your code below
# Setiap baris dibuat sebagai list yang berbeda (hindari [[...] * 5] * 4)
seats = []
for i in range(number_of_rows):
    row = []
    for j in range(seats_per_row):
        row.append(".")
    seats.append(row)

taken = 0

while True:
    # Tampilkan denah
    for i in range(number_of_rows):
        line = "Row " + str(i + 1) + ":"
        for j in range(seats_per_row):
            line = line + " " + seats[i][j]
        print(line)

    row_number = int(input("Row (0 to stop): "))
    if row_number == 0:
        break

    seat_number = int(input("Seat: "))

    if row_number < 1 or row_number > number_of_rows or seat_number < 1 or seat_number > seats_per_row:
        print("Invalid seat.")
    elif seats[row_number - 1][seat_number - 1] == "X":
        print("Seat already taken.")
    else:
        seats[row_number - 1][seat_number - 1] = "X"
        taken = taken + 1
        print("Seat booked.")

print("Seats taken:", taken)