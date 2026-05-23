import sys

while(1):
    print(f"1 - Сказать привет", "\n",
            "2 - Сказать пока", "\n",
            "3 - Выход из программы.")
    
    match int(input()):
        case 1:
            print("hi")
        case 2:
            print("bye")
        case 3:
            sys.exit()       