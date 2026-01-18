'''
File Name: Translator.py
Main Authour: Jenisha Patel
Date: April 11th, 2025

Description: This program is taking a phrase as an input value, translating it
to an alien or english language depending upon which language is called from
the TranslatorUI program 
'''
#============================= Custom Functions ================================
def is_a_letter (character: str) -> bool:
    '''
    Function: This function is checking if the charater entered is a letter

    Parameters:
        character: str -> alphabetical character entered into the program

    Returns:
        is_char: bool -> True or False depening on if the character entered
        is alphabetical
    '''

    if ('a' <= character <= 'z') or ('A' <= character <= 'Z'):
        #charters are compared based on thier ascii value
        is_char = True
    else:
        is_char = False

    #print(is_char) #testing whats given from is_char
    
    return is_char


def english_to_alien(letter: str, key: int) -> str:
    '''
    Function: This function is taking an english charater and encrypting it with
    the given key

    Parameters:
        letter: str -> character checked with is_a_character
        key: int -> key to encrypt it 

    Returns:
        alien_str: str -> english text is taken and enycpted with the given key
        and alien text is given back 
    '''
    ''' used for testing not needed in main program
    if key > 26 or key < -26:
        #print ("within")#check if it only prints when within values (26 & -26

        key = key % 26  # changing the key to somthing within 26 (0 - 25)
        #print("Original key:", key)#testing to see what value is (orignial key)
        #print("Reduced key:", key)  #testing to see what value is (within 26)
        '''
    alien_str = "" #create alien_str to store phrase/character

    if is_a_letter(letter): #checks if char is a letter
        if letter.isupper(): #checks if char is uppercase
            letter_position = ord('A')
        else:
            letter_position = ord('a')
        #what this does is keeps the letter the same after encryption

        shifted = (ord(letter) - letter_position + key) % 26
#takes letter's ascii value and subtracts from the ascii of upper/lower letter
#then adds key to the remainder to shift it forward, %26 keeps within range
        
        encrypted_char = chr(shifted + letter_position) 
#adding latter position places the letter in the alphabet in the ascii range

        #print(encrypted_char)#testing encryption
        alien_str += encrypted_char
    else:
        #print("character isn't a letter")  # character is not a letter
        alien_str += letter

    #alien_str = encrypted_char #used when checking single characters
    return alien_str
        

def alien_to_english (letter: str, key: int) -> str:
    '''
    Function: This function is taking an encrpyted charater and decrypting it
    with the given key

    Parameters:
        letter: str -> character checked with is_a_character
        key: int -> key to encrypt it 

    Returns:
        english_str: str -> alien text is taken and enycpted with the given key
        and englsih text is given back
    '''
    
    ''' used for testing not needed in main program
    if key > 26 or key < -26:
        #print ("within")#check if it only prints when within values (26 & -26

        key = key % 26  # changing the key to somthing within 26 (0 - 25)
        #print("Original key:", key)#testing to see what value is (orignial key)
        #print("Reduced key:", key)  #testing to see what value is (within 26)
        '''
    
    english_str = "" #create english_str to store phrase/character

    if is_a_letter(letter): #checks if char is a letter
        if letter.isupper(): #checks if char is uppercase
            letter_position = ord('A')
        else:
            letter_position = ord('a')
        #what this does is keeps the letter the same after encryption

        shifted = (ord(letter) - letter_position - key) % 26
#takes letter's ascii value and subtracts from the ascii of upper/lower letter
#then subtracts key to the remainder to move it back, %26 keeps within range
        
        encrypted_char = chr(shifted + letter_position)
#adding latter position places the letter in the alphabet in the ascii range
    
        #print(encrypted_char)#testing encryption
        english_str += encrypted_char
    else:
        #print("character isn't a letter")  # character is not a letter
        english_str += letter 

    #english_str = encrypted_char #used when checking single characters
    return english_str

#============================= Main Program/Testing ============================

'''
#testing with is_a_character with different characters, letters & numbers
print(is_a_letter("A"))
print(is_a_letter("s"))
print(is_a_letter("2"))
print(is_a_letter("0"))
print(is_a_letter("-")) '''


'''
#checking what prints out when given differnt keys, & if they can be reduced
print(english_to_alien("a", 26)) - None
print(english_to_alien("a", 51)) - 25
print(english_to_alien("a", 467)) - 25
print(english_to_alien("a", 59)) - 6
print(english_to_alien("a", 7)) - None
print(english_to_alien("a", -24)) - None
print(english_to_alien("a", -1223)) - 25
print(english_to_alien("a", -3)) - None
print(english_to_alien("a", 1)) - None '''


'''
#testing for encryption (singlar letters only!)
print(english_to_alien("a", 25))
print(english_to_alien("a", 1))
print(english_to_alien("a", 59))
print(english_to_alien("a", -3))
print(alien_to_english("z", 25))
print(alien_to_english("d", 5))
print(alien_to_english("a", -25))
print(alien_to_english("i", -123))
print(alien_to_english("e", 235)) '''


'''
#testing with phrases & other characters
print(english_to_alien("Hello World", 25))
print(alien_to_english("Gdkkn Vnqkc", 25)) 

print(english_to_alien("Greetings from Earth, we come in peace.", 7))
print(alien_to_english("Nyllapunz myvt Lhyao, dl jvtl pu wlhjl.", 7))

print(english_to_alien('We request a cultural exchange program.', -1054))
print(alien_to_english('Iq dqcgqef m ogxfgdmx qjotmzsq bdasdmy.', -1054))

print(english_to_alien('Our planet orbits a yellow star.', 31052))
print(alien_to_english("Wcz xtivmb wzjqba i gmttwe abiz.", 31052))

print(english_to_alien("Hello fellow humans", -1))
print(alien_to_english("Gdkkn edkknv gtlzmr", -1))

print(english_to_alien("english charaters %^^1123", 5))
print(alien_to_english("jslqnxm hmfwfyjwx %^^1123", 5)) '''
