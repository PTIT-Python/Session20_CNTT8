import random

user_favorite_sport = "Abc"

user_favorite_sport

def display_menu(menu_title: str):
    print(menu_title.title())
    print("1. Tính năng 1")
    print("2, Tính năng 2")
    print("3. Tính năng 3")
    print("4. Tính năng 4")
    print("5. Tính năng 5")
    print("6. Tính năng 6")
    
    # user_choice = input("Nhập vào lựa chọn")
    
    # match user_choice:
        
# display_menu("Đây là title")

# if condition:
#     if condition:
#         if condition:
#             if condition:
#                 if condition
#                     pass
#                 pass
#             pass
#         pass
#     pass

# for :
#     if:
#         for

account_dict = {
    "normal_account": 0.01,
    "vip_account": 0.05,
    "master_account": 0.2,
    "legendary_account": 0.5,
}

def random_jackpot(ratio_list):
    lucky_number = random.randint(0, 99)
    
    return ratio_list[lucky_number]

def calculate_ratio_jackpot(level):
    if level == "new_account":
        return
    
    ratio = int(account_dict[level] * 100)

    ratio_list = [0 for _ in range(100 - ratio)] + [1 for _ in range(ratio)]
    random.shuffle(ratio_list)
    return ratio_list

# ratio_list = calculate_ratio_jackpot("legendary_account")

# print("Trúng giải" if random_jackpot(ratio_list) == 1 else "Trượt rồi")

# print(3 / 0)
# try:
#     print(3 + "3")
# except TypeError:
#     print("Chạy sai")
# else:
#     print("Chạy đúng")
# finally:
#     print("Kết thúc")

numbers = [1, 7, 3, 9, 10, 20, 15]

sum = 0

for number in numbers:
    if number % 2 == 0:
        sum += number
    
    else:
        sum += 1
    sum
    
print(sum)
