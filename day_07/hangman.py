import random

# Here we define the lives and the stages. 

lives = 5
correct_guesses = []
def print_hangman(lives):
    if lives == 5:
        print("""                                                                                                           
        _____                                                                                                             
    |     |                                                                                                            
    |     O                                                                                                            
    |    /|\\                                                                                                          
    |    / \\                                                                                                          
    _|_                                                                                                                 
        """)

    elif lives == 4: 
        print("""                                                                                                           
        _____                                                                                                             
    |     |                                                                                                            
    |     O                                                                                                            
    |    /|\\                                                                                                          
    |    /                                                                                                           
    _|_                                                                                                                 
        """)

    elif lives == 3:
        print("""                                                                                                           
        _____                                                                                                             
    |     |                                                                                                            
    |     O                                                                                                            
    |    /|\\                                                                                                          
    |                                                                                                              
    _|_                                                                                                                 
         """)

    elif lives == 2:
        print("""                                                                                                           
        _____                                                                                                             
    |     |                                                                                                            
    |     O                                                                                                            
    |     |                                                                                                          
    |                                                                                                              
    _|_                                                                                                                 
        """)

    elif lives == 1:
        print("""                                                                                                           
        _____                                                                                                             
    |     |                                                                                                            
    |     O                                                                                                            
    |                                                                                                              
    |                                                                                                              
    _|_                                                                                                                 
        """)

    else:
        print("""                                                                                                                      
    ██████╗  █████╗ ███╗   ███╗███████╗     ██████╗ ██╗   ██╗███████╗██████╗                                           
    ██╔════╝ ██╔══██╗████╗ ████║██╔════╝    ██╔═══██╗██║   ██║██╔════╝██╔══██╗                                          
    ██║  ███╗███████║██╔████╔██║█████╗      ██║   ██║██║   ██║█████╗  ██████╔╝                                          
    ██║   ██║██╔══██║██║╚██╔╝██║██╔══╝      ██║   ██║╚██╗ ██╔╝██╔══╝  ██╔══██╗                                          
    ╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗    ╚██████╔╝ ╚████╔╝ ███████╗██║  ██║                                          
    ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝     ╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═╝                                          
                                                                                                                        
        """)
        print("Your word was: " + chosen_word + "!")
# Now we define the word generation
   
def wordgen():
    words = ['granite','basalt','limeston','sandstone','shale','marble','quartzite','obsidian','pumice','gabbro','diorite','rhyolite','andesite','state','phyllite','schist','gneiss','chalk','travertine','conglomerate']
    word = random.choice(words)
    return word

# Comment out to debug!
chosen_word = wordgen()
# print(chosen_word)
letters = list(chosen_word)

# Here we start defining the letter input logic
def input_compare_letter(letter, letters, lives):

    if len(letter) != 1:
        print("It can only be ONE letter, guess you are fun at parties jeez")
    else:
        print("Your result is...")

        if letter in letters:
            print("Correct!")
            correct_guesses.append(letter)
        else:
            print("Incorrect!")
            lives -= 1
    return correct_guesses, lives

def print_placeholder(letters, letter):
    placeholder = ""

    for char in letters:
        if char == letter:
            placeholder += char
        elif char in correct_guesses:
            placeholder += char
        else:
            placeholder += "_"

    print(placeholder)
    return placeholder

# Now we start the game loop

while lives != 0:
    letter = input("Try your luck and pick a letter!").lower()
    correct_guesses, lives = input_compare_letter(letter, letters, lives)
    print_hangman(lives)
    placeholder = print_placeholder(letters, letter)
    if "_" not in placeholder:
        print("""                                                                                                                     
  ██╗   ██╗ ██████╗ ██╗   ██╗    ██╗    ██╗██╗███╗   ██╗██╗                                                           
   ╚██╗ ██╔╝██╔═══██╗██║   ██║    ██║    ██║██║████╗  ██║██║                                                          
    ╚████╔╝ ██║   ██║██║   ██║    ██║ █╗ ██║██║██╔██╗ ██║██║                                                          
     ╚██╔╝  ██║   ██║██║   ██║    ██║███╗██║██║██║╚██╗██║╚═╝                                                          
      ██║   ╚██████╔╝╚██████╔╝    ╚███╔███╔╝██║██║ ╚████║██╗                                                          
      ╚═╝    ╚═════╝  ╚═════╝      ╚══╝╚══╝ ╚═╝╚═╝  ╚═══╝╚═╝                                                          
                                                                                                        
        """)
        break


    




