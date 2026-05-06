def square_and_filter(start_num, end_num):
    even_square = []
    odd_square = []
    for num in range(start_num, end_num):
        square = num ** 2
        if square % 2 == 0:
            even_square.append(square)
        else:
            odd_square.append(square)
print(f"The even squares are {even_square}")
print(f"The odd squares are {odd_square}")