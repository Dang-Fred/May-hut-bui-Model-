import time
a = [
    [0, 1, 0, 0],
    [0, 0, 0, 1],
    [1, 0, 0, 0],
    [0, 0, 1, 0]
]

i = 1
j = 1

huong_di = "Phai"

print("Bat dau chay")

for buoc in range(15):
    action = ""

    if a[i][j] == 1:
        action = "Hut bui"
        a[i][j] = 0

    elif a[i][j] == 0:

        if huong_di == "Phai":
            if j < 3:
                action = "Di chuyen phai"
                j = j + 1
            elif i < 3:
                action = "Di chuyen xuong"
                i = i + 1
                huong_di = "Trai"


        elif huong_di == "Trai":
            if j > 0:
                action = "Di chuyen trai"
                j = j - 1
            elif i < 3:
                action = "Di chuyen xuong"
                i = i + 1
                huong_di = "Phai"


    print(f"Buoc {buoc + 1}: {action} (Bo nho: {huong_di})")

    time.sleep(1)

print("Ket thuc")