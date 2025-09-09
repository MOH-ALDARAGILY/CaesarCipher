# Import The Logo From art Module
from art import logo

alphabet = [
    "a",
    "b",
    "c",
    "d",
    "e",
    "f",
    "g",
    "h",
    "i",
    "j",
    "k",
    "l",
    "m",
    "n",
    "o",
    "p",
    "q",
    "r",
    "s",
    "t",
    "u",
    "v",
    "w",
    "x",
    "y",
    "z",
]


# Encoding Function
def encrypt(plain_text, shift_amount):
    cipher_text = ""
    for char in plain_text:

        # Include Only Alphabets
        if char in alphabet:
            i = alphabet.index(char) + shift_amount

            # reverse The Indexing Direction For Letters at The End of The Alphabets
            i = 26 - i if i > 26 else i

            cipher_text += alphabet[i]
        # Exclude Spaces, Numbers, and Symbols
        else:
            cipher_text += char

    # Return The Encoded Message
    return cipher_text


# Decoding Function
def decrypt(cipher_text, shift_amount):
    plain_text = ""
    for char in cipher_text:

        # Include Only Alphabets
        if char in alphabet:
            i = alphabet.index(char) - shift_amount
            plain_text += alphabet[i]

        # Exclude Spaces, Numbers, and Symbols
        else:
            plain_text += char

    # Return The Decoded Message
    return plain_text


print(logo)

go_on = "yes"

# Loop Till User Decides
while go_on == "yes":

    # Ask The User About The Process Type
    process = input('Type "encode" to encrypt, type "decode" to decrypt:\n').lower()

    # Ensure Valid Inputs
    if process != "encode" and process != "decode":
        print("Invalid Input.")
        continue

    # Ask The User About The Message He Wants to Encode or Decode
    msg = input("Type your message:\n").lower()

    # Ask The User About The Amount of The Shifting
    shift = int(input("Type the shift number:\n")) % 26

    # Process The Message Regarding The Process Type (Encoding or Decoding)
    processed_msg = encrypt(msg, shift) if process == "encode" else decrypt(msg, shift)

    # Show The Result
    print(f"{process}ed message: {processed_msg}")

    # Ask The User if He Wants to Continue
    go_on = input('Type "Yes" if you want to go again; otherwise, type "No"\n').lower()

    # Ensure Valid Inputs
    if go_on != "yes" and go_on != "no":
        print("Invalid Input. Exit!")
        break

    # In Case User Decides to Stop
    if go_on == "no":
        print("Exit!")
