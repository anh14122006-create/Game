import random
money = 100
win = 0
lose = 0
print('Welcome đến với game Tài Xỉu!')
print('Bạn có 100$ để bắt đầu.')
while money > 0:
    print(f'Hiện có {money}$')
    bet = int(input('Bet : '))
    if bet > money:
        print('Bạn không có đủ tiền, cược nhỏ hơn đi')
        continue
    choice = input('Bạn đoán (tai/xiu):').lower()
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    total = dice1 + dice2
    if total > 5:
        result = "Tài"
    else:
        result = "Xỉu"
    print(f'Xúc xắc ra: {dice1} + {dice2} = {total} -> {result.upper()}')
    if choice == result:
        print('Win')
        money += bet
        win += 1
    else:
        print('Lose')
        money -= bet
        lose += 1
    cont = input('Muốn chơi nữa không? (yes/no): ').lower()
    if cont == 'no':
        break
print('Thống kê kết quả')
print(f'Ván thắng: {win}')
print(f'Ván thua: {lose}')
print(f'Số tiền còn lại: {money}$')