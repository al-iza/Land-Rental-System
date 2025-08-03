# import necessary functions from modules
from read import lands_in_dict      
from operations import rent, return_land

# Define the main function for the land management system
def main():   
# Start an infinite loop to keep the program running until user chooses to exit
    while True:
        try:
         # Print a welcome message
            print("\n\nWelcome to Land Management System!\n\n")

            # ask the user to choose an option
            choice = int(input("Enter 1 to see all lands\nEnter 2 to rent land \nEnter 3 to return land \nEnter 4 to exit\n\n"))

             # Retrieve all lands information into a dictionary
            all_lands_dict = lands_in_dict()

            # Check user's choice and execute corresponding actions
            if choice == 1:
                # Option to display all lands information
                print("\nList of lands:\n")
                print("S.n.\tKitta\tLocation \tDirection\tAnna\tRate\t\tStatus")

                # Iterate through each land and print its details
                for (key, value) in all_lands_dict.items():
                    print(key,"\t",value[0],"\t",value[1],"\t",value[2],"\t\t",value[3],"\t",value[4],"\t",value[5])
                print("\n-------------------------------------------------------------------------------------\n")

            elif choice == 2:
                  # Option to rent a land
                rent()

            elif choice == 3:
                # Option to return a rented land
                return_land()

            elif choice == 4:
                 # Option to exit the program
                print("You have now exited the system\n")

                # Break out of the loop to terminate the program
                break
            else:
                 # Handle invalid input by asking user to enter a valid number
                print("INVALID!! Enter a valid number\n")

        except ValueError:
            # Handle ValueError when user enters non-integer input
            print("Invalid input! Please enter a valid number.\n")
            
# Execute the main function when the script is run directly
if __name__ == "__main__":
    main()
