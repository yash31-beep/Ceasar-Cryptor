def caesar_cipher(sentence, shift):
    alphabets = list("abcdefghijklmnopqrstuvwxyz")

    cont = "0"

    while cont == "0":
        choice = input("Want to encode or decode? ")

        temp = ""

        if choice == "encode":
            for ch in sentence:
                if ch not in alphabets:
                    temp += ch
                else:
                    idx = alphabets.index(ch)
                    temp += alphabets[(idx + shift) % 26]

        elif choice == "decode":
            for ch in sentence:
                if ch not in alphabets:
                    temp += ch
                else:
                    idx = alphabets.index(ch)
                    temp += alphabets[(idx - shift) % 26]

        print(temp)

        cont = input("Do you want to continue?\n0 --> Yes\n1 --> No\n")


caesar_cipher("hello world", 5)
