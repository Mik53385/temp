while True:
    try:
        a = int(input("введите число:"))
        b = a * 9/5 + 32
        print(b)
        c = input("ещё раз?")
        if c == "нет":
            break
    except ValueError:
        print("введите число")

