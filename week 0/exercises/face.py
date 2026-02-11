#def main():
 #   user_text = input("What's the face that you wanna convert to Emoji: ").replace(':)','🙂').replace(':(', '🙁')
  #  convert(user_text)

#def convert(default_text):
 #   print(default_text)

#main()





def main():
    user_text = convert(input("What's the face that you wanna convert to Emoji: "))
    #final_text = convert(user_text) 
    print(user_text)
def convert(default_text):
    return (default_text).replace(':)','🙂').replace(':(', '🙁')

main()

