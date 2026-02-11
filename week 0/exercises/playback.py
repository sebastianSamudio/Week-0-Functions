#In a file called playback.py, implement a program in Python that prompts the user for input and then outputs that same input, 
# replacing each space with ... (i.e., three periods).
def main():
    user_text = input ("Write the sentence that you wanna slow down: ").replace(" ", "...") 
    any_text(user_text)
def any_text(default_text):
    print(default_text)

main()
  