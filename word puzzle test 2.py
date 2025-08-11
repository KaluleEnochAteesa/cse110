secret_word = "apple"
secret_lenght = int(len(secret_word))
user = ""
 
user = input("Input: ")
 
#external variables-------#
hint = ""                 #
letter_found = False      #
#-------------------------#
 
 
#Place Loop here --------------------------------------------
 
#resets hint
hint = ""
 
for a in range(secret_lenght):
 
    #resets variables
    letter_found = False
 
    #"First Try"
    #If the letter of the same spot matches it's marked with a capital letter and moves to the next letter
    if user[a].lower() == secret_word[a].lower():
 
        hint = hint + user[a].capitalize()
 
    #"Letter verifier"
    #If the letter in the same spot doesn't match it checks the rest of the secret word to find a matching letter
    else:
       
        #This loop ONLY checks if the user letter appears at least ONCE in the secret word
        #if the loop finds the letter it will set the variable "letter found" to "True" and it will break itself
        for b in range(secret_lenght):
 
            if user[a].lower() == secret_word[b].lower():
               
                letter_found = True
                break
 
        #Once the loop finnishes (or it's broken) this checks if the "letter found" is set to true
        #If it's true it will display a lowercase letter, if not it will display a "_"
        if letter_found == True:
            hint = hint + user[a].lower()
 
        else:
            hint = hint + "_"
 
 
print(hint)
 