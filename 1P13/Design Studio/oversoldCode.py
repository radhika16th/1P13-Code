# I didn't use passenger data because we only need to know the total number of business and 
# economy seats and how many were sold, which we can get from the daily data.
# The daily data already tells us how many business and economy seats were sold at each gate,
# so we can directly compare it to the available seats on the plane.


def oversold(fleet_data, daily_data):
    """
    This function calculates the number of oversold business and economy seats for each flight
    based on fleet and daily data.
    
    Parameters:
    fleet_data (2D lists): Every entry has information about: plane model, number of available seats 
                           in business and economy classes, total number of seats, gate, destination, arrival
                           status, and max baggage weight per passenger.
    daily_data (2D lists): Every entry has information about: gate, the number of business and 
                           economy class passengers.
    
    Returns:
    tuple: Two lists, one for oversold business seats and one for oversold economy seats. Each list
           contains entries with the plane model and the number of oversold seats for that class.
    """
    
    oversold_business_list = []
    oversold_economy_list = []
    
    # Loop through each plane in the fleet data
    for plane_data in fleet_data:
        plane_model = plane_data[0]  # Get plane model
        avail_business_seats = int(plane_data[1])  # Get total number of business seats 
        avail_economy_seats = int(plane_data[2])   # Get total number of economy seats
        plane_gate = plane_data[4]   # Get gate of this plane
        
        sold_business_seats = 0
        sold_economy_seats = 0
        
        # Loop through daily data to find matching gate and get sold passenger data
        for data in daily_data:
            if data[0] == plane_gate:
                sold_business_seats = int(data[1])  # Get number of sold business ticket
                sold_economy_seats = int(data[2])   # Get number of sold economy tickets
                break
            
        # Check if the number of sold seats exceeds available business seats
        if sold_business_seats > avail_business_seats:
            oversold_business_list.append([plane_model, sold_business_seats - avail_business_seats])
        else:
            oversold_business_list.append([plane_model, 0])

        # Check if the number of sold seats exceeds available economy seats
        if sold_economy_seats > avail_economy_seats:
            oversold_economy_list.append([plane_model, sold_economy_seats - avail_economy_seats])
        else:
            oversold_economy_list.append([plane_model, 0])

    return oversold_business_list, oversold_economy_list
