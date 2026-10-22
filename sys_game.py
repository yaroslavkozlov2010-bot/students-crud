import platform

while True:
    if platform.system() == "Windows":
        import winsound; winsound.Beep(200, 2000)
    else:
        print("Тебе повезло, что у тебя не Windows.")