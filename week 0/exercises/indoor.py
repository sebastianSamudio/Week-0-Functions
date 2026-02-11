#implement a program in Python that prompts the user for input and then outputs that same input in lowercase. 
# Punctuation and whitespace should be outputted unchanged. You’re welcome, but not required, to prompt the user explicitly, 
# as by passing a str of your own as an argument to input.


def main ():
    user_text = input("Write whatever what you want: ").lower()
    any_text(user_text)
def any_text(default_text):
    print(default_text)

main()


