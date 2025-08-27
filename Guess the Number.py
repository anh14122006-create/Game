import random
#Phiên bản cơ bản
def co_ban():
    number = random.randint(1, 100)
    guess = 5
    print("""Welcome bạn đã đến với Game Đoán Số!
           Tôi đã chọn 1 số từ 1 đến 100. Bạn có 5 lần đoán!""")
    for i in range(guess):
        test = int(input(f"Đoán lần {i+1}:"))
        if test == number:
            print('Đỉnh vậy! Trúng rồiii')
            break
        elif test < number:
            print('Đoán lớn hơn đi')
        else:
            print('Đoán nhỏ hơn đi')
    else:
        print(f"Ehe thua rùi! Số đúng là {number}")
while True:
    co_ban()
    again=input('Bạn có muốn chơi lại không? (y/n):').strip().lower()
    if again != "y":
        continue
    elif again == "n":
        print('END GAME')
        break
    else:
        print('Vui lòng chọn y hoặc n')
        break