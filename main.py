class NumberConverter:
    def __init__(self, number):
        self.number = number

    def to_binary(self):
        return bin(self.number)

    def to_octal(self):
        return oct(self.number)

    def to_hexadecimal(self):
        return hex(self.number)


def main():
    number = int(input("Son kiriting: "))
    converter = NumberConverter(number)
    print(f"Kiritilgan son: {number}")
    print(f"Binary formatda: {converter.to_binary()[2:]}")
    print(f"Octal formatda: {converter.to_octal()[2:]}")
    print(f"Hexadecimal formatda: {converter.to_hexadecimal()[2:]}")

    sonlar = [10, 20, 30, 40, 50]
    for son in sonlar:
        converter = NumberConverter(son)
        print(f"\nKiritilgan son: {son}")
        print(f"Binary formatda: {converter.to_binary()[2:]}")
        print(f"Octal formatda: {converter.to_octal()[2:]}")
        print(f"Hexadecimal formatda: {converter.to_hexadecimal()[2:]}")

    while True:
        tanlov = input("\n1. Son kiriting\n2. Dasturdan chiqish\nTanlovni kiriting: ")
        if tanlov == "1":
            number = int(input("Son kiriting: "))
            converter = NumberConverter(number)
            print(f"Kiritilgan son: {number}")
            print(f"Binary formatda: {converter.to_binary()[2:]}")
            print(f"Octal formatda: {converter.to_octal()[2:]}")
            print(f"Hexadecimal formatda: {converter.to_hexadecimal()[2:]}")
        elif tanlov == "2":
            break
        else:
            print("Noto'g'ri tanlov. Iltimos, qayta urinib ko'ring.")


if __name__ == "__main__":
    main()