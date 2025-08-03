import datetime  # Import the datetime module for timestamp handling

# Function to update availability status in a file
def availability(unavailable):
    try:
        with open("lands.txt", "w") as file: # Open "lands.txt" in write mode 
            for line in unavailable.values(): # Iterate through each value (assumed to be a list) in unavailable dictionary
                file.write(",".join(line) + "\n") # Write each list as a comma-separated line in the file
    except Exception as e:
        print("An error occurred while updating land availability:", e) # Print an error message if any exception occurs

# Function to generate a rent invoice
def rent_invoice(name, sn, month, amount, all_lands_dict):
    try:
        timestamp = datetime.datetime.now().strftime("%H%M%S") # Get current timestamp in HHMMSS format
        rent_inv = f"Rent_{name}({timestamp})" # Create rent invoice filename based on name and timestamp
        with open(f"{rent_inv}.txt", "w") as file:  # Open the rent invoice file in write mode using a context manager
            file.write("RENT INVOICE\n\n") # Write header for rent invoice
            file.write("Hi there!\n")  # Greeting message
            file.write(f"You have rented the following land for {month} months\n\n") # Information about rental duration
            file.write("Kitta \t|\t Address \t|\t Face \t|\t Anna \t|\t Rate\n") # Table headers
            file.write("\t\t".join(all_lands_dict[sn]) + "\n") # Write land details from all_lands_dict based on sn (serial number)
            file.write(f"Your total is: {amount}\n") # Total rent amount
        return rent_inv  # Return the rent invoice filename
    except Exception as e:
        print("An error occurred while generating rent invoice:", e)  # Print an error message if any exception occurs

# Function to generate a return invoice
def return_invoice(name, sn, month, amount, fine, all_lands_dict):
    try:
        timestamp = datetime.datetime.now().strftime("%H%M%S") # Get current timestamp in HHMMSS format
        return_inv = f"Return_{name}({timestamp})"   # Create return invoice filename based on name and timestamp
        with open(f"{return_inv}.txt", "w") as file:  # Open the return invoice file in write mode using a context manager
            file.write("Hi there!\n")  # Greeting message
            file.write(f"You have returned the following land after {month} months\n\n") # Information about rental duration
            file.write("Kitta | Address | Face | Anna | Rate\n")  # Table header
            file.write("\t".join(all_lands_dict[sn]) + "\n") # Write land details from all_lands_dict based on sn (serial number)
            if fine == 0:
                file.write(f"Your total is: {amount}\n")  # Total amount if no fine is applied
            else:
                file.write(f"Your total is: {fine} (10% fine added on months you went beyond the contract)\n") # Total amount with fine message
        return return_inv # Return the return invoice filename
    except Exception as e:
        print("An error occurred while generating return invoice:", e) # Print an error message if any exception occurs
