def passenger_data():
    """
    This function reads passenger data from a file, processes it, and returns a list of non-empty data items.

    Returns:
    passenger_data: A list of non-empty passenger data items from the file, with each item stripped of spaces.
    """

    passenger_data = []
    
    file = open("passenger_data_v1.txt")
    
    # Iterate through each line in the file
    for line in file:
        x = line.split(",")
        
        # Iterate through each item in the split line
        for item in x:
            a = item.strip()
            if a != '': # Add the item to the passenger data list if it's not an empty string
                passenger_data.append(a)
        
    file.close()
    return passenger_data
    
print(passenger_data())