import sys

while(1):
    print(f"1 - Сказать привет", "\n",
            "2 - Сказать пока", "\n",
            "3 - Выход и5з программы.")
    
    match int(input()):
        case 1:
            print("hi")
        case 2:
            print("b1ye")
        case 3:
            sys.exit()       