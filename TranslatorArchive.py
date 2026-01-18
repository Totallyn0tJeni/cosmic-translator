'''
File: TranslatorArchive.py
Author: Sifft Sidhu
Date: April 14, 2025

Description:
This program reads a data file that contains English phrases to be translated to
the alien language. It saves the encrypted phrases into a new text file.

'''

#============================= Custom Functions ================================

def read_file(file_name):
    '''
    Function to load a text file and read the phrases an return a list

    Parameters:
    file_name(str) - string containing the file name

    Returns:
    file_info(list) - list containing the information in the data file
    '''
    
    #opens file in read mode
    fileR = open(file_name, "r")

    #get size of the file
    size = 0#initially size is 0
    
    while True:#while loop kept running

        line = fileR.readline().strip()#get the line remove '\n'

        if line == "EOF": #if line is 'EOF'

            break #breaks out of loop

        else:#if line is phrase+key

            size = size + 1#size of file increases

    #print(size)test
            
    #creates an empty list to store data from file
    output_data = [None]*size

    fileR = open(file_name, "r")
            
    #creating a for loop to read data in file and store it into the list
    for i in range(len(output_data)):

        #remove EOL char and load the data in the line into the list
        output_data[i] = fileR.readline().strip()

    #print(output_data)test
        
    #close the data file
    fileR.close()

    return output_data

def write_file(file_results, output_data):
    '''
    Function to save the alien translated phrases and keys to new file

    Parameters:
    file_results(str) - string name of the file containing results
    output_data(list) - list containing the translated phrases

    Returns:
    None
    '''
    
    #opens a file in write mode
    fileW = open(file_results, "w")

    #for loop to read data from the list
    for i in range(len(output_data)):

        #write the alein phrases into the file
        fileW.write(output_data[i] + '\n')
    fileW.write("EOF\n")

    #close the file
    fileW.close()

 
#==================================== Main Program =============================

#prevent the code from running when imported
if __name__ == "__main__":

    #Test TranslatorArchive.py program

    #call load_file func to test
    output = read_file("Phrases.txt")

    #for loop displays contents read from file
    for i in range(len(output)):

        print(output[i])
        
    print("\nRuns TranslatorArchive.py")
