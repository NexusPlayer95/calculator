def calc(expr):
    return eval(expr, {"__builtins__": {}}, {})

if __name__ == "__main__":
    while True:
        try:
            print(calc(input("> ")))
        except Exception as e:
            print("err:", e)
