

def land_data():
    try:
        file = open("lands.txt","r")  # Attempt to open the file "lands.txt" in read mode
        lands_in_list = [line.replace("\n", "").split(",") for line in file]  # Read each line, remove newline characters, and split by comma to create a list of lists
        return lands_in_list  # Return the list of lists containing land data
        
    except FileNotFoundError:
        print("Error: The file 'lands.txt' was not found.") # Print an error message if the file is not found
        return []  # Return an empty list if the file is not found
        

def lands_in_dict():
    try:
        lands_in_list = land_data() # Call land_data() function to get the list of lists containing land data
        data = {i: lands_in_list[i-1] for i in range(1, len(lands_in_list)+1)}  # Create a dictionary where keys are sequential integers starting from 1 and values are each sublist from lands_in_list
        return data  # Return the dictionary containing land data
    
    except Exception as e:
        print("An error occurred while reading land data:", e)  # Print an error message if any exception occurs while processing land data
        return {}  # Return an empty dictionary if there's an error

all_lands_dict = lands_in_dict() # Call lands_in_dict() function and store the returned dictionary in all_lands_dict
