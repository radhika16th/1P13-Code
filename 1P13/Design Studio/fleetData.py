def fleet_data():
    """
    This function reads fleet data from a file, processes it, and returns a list of plane data entries.

    Returns:
    plane_data: A list of lists, where each sublist contains the processed data for a plane, with 
                spaces removed from the last element of each line.
    """
    
    plane_data = []
    
    file = open("fleet_data.txt")
    
    # Iterate through each line in the file
    for line in file:
        x = line.split(",")
        x[-1] = x[-1].strip() # Strip whitespace from the last element of the list
    
        plane_data.append(x)
        
    file.close()
    return plane_data
    
print(fleet_data())