import random
Phiên bản mở rộng
def mo_rong():
    print('Chào mừng bạn đến với bản mở rộng')
    while True:
        level = input("""
                Chọn độ khó:
                Easy (10 lần đoán): gõ "1"
                Medium (6 lần đoán): gõ "2"
                Hard (3 lần đoán): gõ "3" """)
        if level == "1":
            guess=10
            break
        elif level == "2":
            guess=6
            break
        elif level == "3":
            guess=3
            break
        else:
            print('Không hợp lệ')
    number=random.randint(1, 100)
    print(f"Bạn có {guess} lần đoán.")
    print('Tôi đã chọn 1 số từ 1 đến 100. Hãy đoán nào!')
    for i in range(guess):
        test = int(input(f"Đoán lần {i+1}:"))
        if test == number:
            print('Đỉnh vậy! Trúng rồiii')
            break
        elif test < number:
            print('Đoán lớn hơn đi')
        else:
            print('Đoán nhỏ hơn đi')
    print(f"Ehe thua rùi! Số đúng là {number}")
while True:
    mo_rong()
    again = input('Bạn có muốn chơi lại không? (y/n):').strip().lower()
    if again != "y":
        continue
    elif again == "n":
        print('END GAME')
        break
    else:
        print('Vui lòng chọn y hoặc n')
        break