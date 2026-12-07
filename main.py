from utils import calc_sum, show_greeting

def main():
    print("===== Cloud Host CitHub Python Demo =====")
    show_greeting("student")
    a = 10
    b = 25
    res = calc_sum(a, b)
    print(f"{a} + {b} = {res}")

if __name__ == "__main__":
    main()
