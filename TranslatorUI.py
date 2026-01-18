from TranslatorArchive import *
from Translator import *
'''
File: TranslatorUI.py
Author: Jenisha Patel and Sifft Sidhu
Date: April 15, 2025

Description:
This program loads phrases from a text file to translate and saves the results
in a new text file. This program also interacts with the user if they want to
input a phrase and translate it to alein language with a user given key.
'''

#================================ Custom Functions =============================
def get_key (phrase: str) -> str:
    """
    Main Author: Sifft Sidhu
    Function: this function extracts the last 6 characters from the phrase which
    is the key
    
    Parameters:
    phrase(str) - string that is the phrase including the key
    
    Returns:
    key(str) - string value that is the key
    """

    #gets the last 6 characters from the phrase
    key_str = phrase[-6:]
    
    return key_str

def change_key_type (key_str:str) -> int:
    """
    Main Author: Jenisha Patel
    Function: This function is changing the data type from str to int
    Parameters:
        key_str(str) - string value that is the key
    Returns:
        encrypt_key: int -> 6 letter number
    """
    key_str = key_str.strip()#removing any whitespace/spaces

    
    if len(key_str) > 0 and key_str[0] == '-':
        encrypt_key = int(key_str[1:].strip('0'))#remove all leading zeros
        encrypt_key = int('-'+ str(encrypt_key))#add negative sign
    else:
        encrypt_key = int(key_str.strip('0')) #remove leading zeros
        encrypt_key = int('+'+ str(encrypt_key))#add positive sign

    return encrypt_key


def check_key (encrypt_key: int )-> bool:
    """
    Main Author: Jenisha Patel
    Function: returns true if the translation key is within the specified range
    of >= -32767 and <=+32768 (inclusive). (verifying the key)
    
    Parameters:
        encrypt_key: int -> 6 letter number
        
    Returns:
        key_in_range: bool -> True or False depending on if key is within range
    """
    if encrypt_key >= -32767 and encrypt_key <= 32768:
        key_in_range = True
        #print("key is within range!")
    else:
        #print("key isn't in range!")
        key_in_range = False

    return key_in_range

def put_key_in_range (encrypt_key: int ) -> int:
    """
    Main Author: Jenisha Patel
    Function: returns a key that is useable by the Translator.py program, a
    number from -26 to 26 as its easier to loop around the text
    
    Parameters:
        encrypt_key: int -> 6 letter number
        
    Returns:
        key_int: int -> integer number within 26
    """
    
    if encrypt_key >= 26 or encrypt_key <= -26:
        #print ("within")#check if it only prints when within values (26 & -26

        key_int = encrypt_key % 26
        #changing the key to somthing within 26 and -26
        #print("Original key:", encrypt_key)#testing to see what key value is 
        #print("Reduced key:", key_int)#testing to see what value is (within 26)
    else:
        key_int = encrypt_key

    return key_int

def writing_to_file(file_results, file_name, translation_type):
    '''
    Authors: Sifft and Jenisha
    Function to get the translated phrases

    Parameters:
    file_results(str) - file name containing the translated phrases
    file_name(str) - file name containing the original phrases
    translation_type(str) - string telling which conversion to do

    Returns:
    None

    '''

    #getting the phrases in the list (list containing untranslated phrases+key)
    input_data = read_file(file_name)
    
    #setting the output data to an empty list (list containing translation+key)
    output_data = [None]*len(input_data)

    #for loop iterating through each line (the phrase+key) in the file    
    for data in range(len(input_data)):

        
        key_str = get_key(input_data[data]) #get key as str
        key_int = change_key_type(key_str)#get key as int
        #print(key_int)

        if check_key(key_int) == True: #if key is a valid key
                    file_key = put_key_in_range(key_int)#puts key in range
                    #print(file_key)test
        else:#if key is out of range
            print("Key entered isn't valid!")
            #If key is invalid, the phrase and key stays the same
            output_data[data]= input_data[data]
            continue #continues to the next data line in the file 
        
        phrase = input_data[data][0:-6]#get the phrase
        
        translation = "" #empty string to store phrase
        
        if translation_type == 'Alien': #if translating english to alien
            for char in phrase: #used loop to go through each char and encrypt
                translated_character = english_to_alien(char, file_key)
                #print(translated_character)
                #use previous function to encyrpt char
            
                translation += translated_character #added it to the string 

            output_data[data] =translation+key_str
            
        elif translation_type == 'English': #if translating alien to english
            #print("Translation language is English")
            for char in phrase: #used loop to go through each char and encrypt
                translated_character = alien_to_english(char, file_key)
                #print(translated_character)
                #use previous function to dencyrpt char

                translation += translated_character #added it to the String 

                #setting the index of output_data to the translation+key
            output_data[data] = translation+key_str
    #print(output_data)test

    write_file(file_results, output_data)#writing new file with results
    
#============================= Main Program/Testing ============================
try:
    #Creating a Live Mode - Jenisha
    choice = input("Choices:\n'L' Live Mode \n'F' Read/Write to Files"
                   + "\n'X' Exit \nEnter one of the above choices: ")

    #print(choice) testing whats printed here
    while choice != 'X':
        match choice:
            case 'L':
                phrase = input("Enter a phrase to be encrypted: ")
                key = int(input("Enter a key within -32767 & <=+32768 "))
                while check_key(key) == False:
                    print("Key entered isn't valid")
                    key = int(input("Enter a key within -32767 & <=+32768 "))
                    
                if check_key(key) == True: #loop until valid key is entered
                    live_key = put_key_in_range(key)

                #print(live_key) #testing to see reduced key
                language = int(input("Enter '1' for English-Alien or " +
                                     "'2' for Alein-English:"))
                translation = "" #empty string to store translation

                if language == 1: #English - Alien
                    for char in phrase: #if translating english to alien
                    #used loop to go through each char and encrypt
                        translated_character = english_to_alien(char, live_key)
                        #called function from translator to encyrpt char
                        translation += translated_character
                        #added it to the phrase

                if language == 2: #Alien - English
                    for char in phrase: #if translating english to alien
                    #used loop to go through each char and encrypt
                        translated_character = alien_to_english(char, live_key)
                        #called function from translator to encyrpt char
                        translation += translated_character
                        #added it to the phrase

                print(translation)            
            
            case 'F': #file handling - sifft
                file_name = input("Enter the name of the file to open: ")
                #getting name of file

                #getting the choice
                language = input("Enter '1' for English-Alien or " +
                                 "'2' for Alein-English:")

                if language =='1':#if user wants to translate english to alien

                    #get the name of new file containing results
                    file_results = input("Enter the output file name: ")

                    #write the translation to file
                    writing_to_file(file_results, file_name, 'Alien')

                elif language =='2':
                    #if the user wants to translate alien to english

                    #get the name of new file containing results
                    file_results = input("Enter the output file name: ")

                    #write the translation to file    
                    writing_to_file(file_results, file_name, 'English')
            case _:
                print("Enter a vaild option")

        #ask user to re enter the choice again
        choice = input("\nChoices:\n'L' Live Mode \n'F' Read/Write to Files"
                        + "\n'X' Exit \nEnter one of the above choices: ")

#error handeling, will end program
except FileNotFoundError:
    print("Error! " + file_name + " Not Found!")

except NameError as e:
    print("Error!")
    print(e)

except ValueError as e :
    print("Error!")
    print(e)

except Exception as e:
    print("Unknown Error!")
    print(e)

print("\nProgram Ended!")
