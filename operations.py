# Import necessary functions from modules
from read import all_lands_dict
from write import availability, rent_invoice, return_invoice

# Function to handle renting a land
def rent():
    try:
        total = 0
        while True:
            print("You are now renting the land\n\n")

            # Ask user for the name of the person renting the land
            name = input("\n\nEnter the name of the person who is borrowing the land: ")
            while True:
                lands_available = {}

                # Filter available lands and display them
                for key, value in all_lands_dict.items():
                    if value[-1] == " Available":
                        lands_available[key] = all_lands_dict[key]

                print("S.n.\tKitta\tLocation \tDirection\tAnna\tRate\tStatus")
                for key, value in lands_available.items():
                    print(key,"\t",value[0],"\t",value[1],"\t",value[2],"\t\t",value[3],"\t",value[4],"\t",value[5])
                print("\n-------------------------------------------------------------------------------------\n")

                # Ask user to select a land by serial number
                sn = int(input("\n\nEnter the sn of the land you want to rent: "))

                if sn in lands_available:
                      # If land is available, ask for number of months to rent
                    month = int(input("\n\nEnter the number of months for which the land is rented: "))

                    # Calculate rent amount and update total
                    amount = month * int(all_lands_dict[sn][4])
                    total += amount

                    # Mark the land as "Not Available" in all_lands_dict and update availability
                    all_lands_dict[sn][-1] = "Not Available"
                    availability(all_lands_dict)

                    # Write rented land details to a file
                    with open("rentedlands.txt", "a") as file1:
                        rentedland = all_lands_dict[sn] + [name, sn, month]
                        file1.write(str(rentedland) + "\n")

                    # Generate and display rent invoice
                    rent_inv = rent_invoice(name, sn, month, amount, all_lands_dict)
                    with open(f"{rent_inv}.txt", "r") as file2:
                        print(file2.read())

                    # Ask user if they want to rent other lands or checkout
                    if input("Do you want to rent other lands?\nEnter R to rent other lands \nEnter C to checkout: ").upper() == "C":
                        print("\nHi",name,"!\nYour grand total is:", total)
                        return
                    
                else:
                     # Handle invalid serial number input
                    print("INVALID!! Enter a valid serial number\n")

    except Exception as e:
        # Handle any unexpected errors during renting process
        print("An error occurred during land renting:", e)

# Function to handle returning a rented land
def return_land():
    try:
        while True:
            print("You are now returning the land\n")

             # Ask user for serial number and their name
            return_sn = int(input("Enter the serial number of the land you want to return: "))
            return_name = input("Enter your name: ")

            list_of_rentedland = []
            # Read rented lands details from file into list_of_rentedland
            file = open("rentedlands.txt", "r")

            for line in file:
                    line=line.replace("\n","")
                    line=line.replace("'","")
                    line=line.replace("[","")
                    line=line.replace("]","")
                    line=line.replace(" ","")
                    line=line.split(",")
                    list_of_rentedland.append(line)
            file.close()            

            # Iterate through rented lands to find matching entry
            for rented_land in list_of_rentedland:
                if int(rented_land[-2]) == return_sn and rented_land[-3].upper() == return_name.upper():
                    # If found, ask for number of months land was borrowed
                    return_month = int(input("Enter the number of months you have borrowed the land for: "))

                    # Calculate amount and fine (if applicable) based on return month
                    if return_month > int(rented_land[-1]):
                        amount = int(rented_land[-1]) * int(rented_land[4])
                        fine = int(rented_land[4]) * 1.1 * (return_month - int(rented_land[-1]))
                    else:
                        amount = int(rented_land[-1]) * int(rented_land[4])
                        fine = 0

                    # Generate and display return invoice
                    return_inv = return_invoice(return_name, return_sn, return_month, amount, fine, all_lands_dict)
                    file1 = open(return_inv+".txt","r")
                    for line in file1:
                        print (line)
                    file1.close()

                    # Mark the land as "Available" in all_lands_dict and update availability
                    all_lands_dict[return_sn][-1] = " Available"
                    availability(all_lands_dict)

                    # Update rentedlands.txt file by removing returned land entry
                    file =  open("rentedlands.txt", 'w')
                    for each in list_of_rentedland:
                        if int(each[-2]) != return_sn:
                            file.write(str(each) + "\n")
                    break

            else:
                # If no matching rented land found
                print("\nINVALID!!\nYour name and serial number of land don't match or land not found!\nPlease enter correct details!!")

            # Ask user if they want to return other lands
            if input("Do you want to return other lands?\nEnter R to return other lands: ").upper() != "R":
                break

    except Exception as e:
         # Handle any unexpected errors during returning process
        print("An error occurred during land returning:", e)
