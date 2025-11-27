import turtle

# Initializing turtle screen
SCREEN_WIDTH = 1500
SCREEN_HEIGHT = 500
WINDOW_TITLE = "Graphics"
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen = turtle.Screen()
screen.title(WINDOW_TITLE)
t = turtle.Turtle()

def graphical_Mon49(overSold, overWeight, layOver, timeDelay):
    ''' This function displays the information of each plane model from four functions.

    Parameters:
    overSold (2D list) :    Function that returns the number of oversold business
                            and economy seats of each plane model.
    overWeight (2D list) :  Function that returns the number of passengers with overweight
                            luggage of each plane model and the information of each of those passengers.
    layOver (2D list) :     Function that returns the number of passengers who have layover
                            status for each plane model and the information of each of those passengers.
    timeDelay (2D list) :   Function that returns the number of passengers that have a layover status
                            and have late flights of each plane model.
    '''
    # Displays the plane models
    for line in timeDelay:
        first = line[0]
        t.fillcolor("pink")
        t.begin_fill()
        t.right(180)
        t.penup()
        t.forward(35)
        t.pendown()
        t.right(90)
        t.forward(30)
        t.right(90)
        t.forward(170)
        t.right(90)
        t.forward(50)
        t.right(90)
        t.forward(170)
        t.right(90)
        t.forward(20)
        t.end_fill()
        t.right(180)
        t.forward(175)
        t.left(90)
        t.forward(170)
        t.left(90)
        t.forward(175)
        t.penup()
        t.left(90)
        t.forward(170)
        t.right(180)
        t.forward(25)
        t.write(first)
        t.forward(210)
    # Displays the number of oversold business seats
    t.goto(-725, 150)
    for line in overSold[0]:
        business_seats = line[1]
        t.write("Oversold Business Seats: " + str(business_seats))
        t.forward(200)
    # Displays the number of oversold economy seats
    t.goto(-725, 125)
    for line in overSold[1]:
        economy_seats = line[1]
        t.write("Oversold Economy Seats: " + str(economy_seats))
        t.forward(200)
    # Displays the number of passengers with overweight luggages
    t.goto(-725, 100)
    for line in overWeight[0]:
        overweight_bags = str(line[1])
        t.write("Overweight Bags: " + overweight_bags)
        t.forward(200)
    # Displays the number of passengers with layover status
    t.goto(-725, 75)
    for line in layOver[0]:
        layovers = line[1]
        t.write("Layover Passengers: " + layovers)
        t.forward(200)
    # Displays the number of passengers with layover status and late flights
    t.goto(-725, 50)
    for line in timeDelay:
        lay_lates = str(line[1])
        t.write("Late Layover Passengers: " + lay_lates)
        t.forward(200)


# PASSENGER DATA
def passenger_data():
    passenger_list = []
    file = open("passenger_data_v1.txt", "r")
    for line in file:
        individual = []
        individual = line.strip().strip(",").split(",")
        passenger_list.append(individual)
    file.close()
    return passenger_list


# FLEET DATA
def fleet_data():
    plane_data = []
    
    file = open("fleet_data.txt")
    
    for line in file:
        x = line.strip().split(",")
        plane_data.append(x)
        
    file.close()
    return plane_data


# ADWITA KASHYAP
def daily_data(passengerData):
    '''Accepts a 2D list of passenger data as a parameter. Creates a summary
    of the number of economy and business class passengers at each gate.
    Returns this summary as a 2D list.'''
    
    gateCol = 2
    seatCol = 3
    seatData = []
    
    for passenger in passengerData:
        
        #tempList = [Gate, # of Economy, # of Business]
        tempList = []
        
        #Gate number
        tempList.append(passenger[gateCol])
        
        #Seat Class
        if passenger[seatCol] =="E":
            tempList.extend([0,1])
        else:
            tempList.extend([1,0])
            
        # Finding gate in seatData
        i = findGate(seatData, tempList[0])
        
        # Gate in seatData
        if i!=-1:
            seatData[i][1] += tempList[1]
            seatData[i][2] += tempList[2]
        
        # Gate not in list
        else:
            seatData.append(tempList)
    return seatData

def findGate (seatData, gate):
    '''Helper function for daily data function. Accepts 2D list for seatData
    and string for the gate. Returns integer corresponding to index in seatData
    or returns -1 if the given gate is not in seatData yet.'''
    for i in range (len(seatData)):
        
        if seatData[i][0] == gate:
            return i
        
    return -1

# print(daily_data(passenger_data()))

'''
# RAADHIKKA GUPTA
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
    
    oversold_business = []
    oversold_economy = []
    
    # Loop through each plane in the fleet data
    for plane in fleet_data:
        plane_model = plane[0]  # Get plane model
        plane_business_seats = int(plane[1])  # Get total number of business seats 
        plane_economy_seats = int(plane[2])   # Get total number of economy seats
        plane_gate = plane[4]   # Get gate of this plane
        
        sold_business_seats = 0
        sold_economy_seats = 0
        
        # Loop through daily data to find matching gate and get sold passenger data
        for data in daily_data:
            if data[0] == plane_gate:
                sold_business_seats = int(data[1])  # Get number of sold business ticket
                sold_economy_seats = int(data[2])   # Get number of sold economy tickets
                break
        
        # Calculate oversold seats
        diff_business = abs(plane_business_seats - sold_business_seats)
        diff_economy = abs(plane_economy_seats - sold_economy_seats)
        
        # Add the plane model and oversold seat to lists.
        oversold_business.append([plane_model, str(diff_business)])
        oversold_economy.append([plane_model, str(diff_economy)])

    return oversold_business, oversold_economy

# print(oversold(fleet_data(), daily_data(passenger_data())))
'''

## NEW OVERSOLD:
# I didn't use passenger data because we only need to know the total number of business and 
# economy seats and how many were sold, which we can get from the daily data.
# The daily data already tells us how many business and economy seats were sold at each gate,
# so we can directly compare it to the available seats on the plane.

"""def oversold(fleet_data, daily_data):
    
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
    
    
    oversold_business_list = []
    oversold_economy_list = []
    
    # Loop through each plane in the fleet data
    for plane_data in fleet_data:
        plane_model = plane_data[0]  # Get plane model
        plane_business_seats = int(plane_data[1])  # Get total number of business seats 
        plane_economy_seats = int(plane_data[2])   # Get total number of economy seats
        plane_gate = plane_data[4]   # Get gate of this plane
        
        sold_business_seats = 0
        sold_economy_seats = 0
        
        # Loop through daily data to find matching gate and get sold passenger data
        for data in daily_data:
            if data[0] == plane_gate:
                sold_business_seats = int(data[1])  # Get number of sold business ticket
                sold_economy_seats = int(data[2])   # Get number of sold economy tickets
                break
        
        # Calculate oversold seats
        business_seat_gap = abs(plane_business_seats - sold_business_seats)
        economy_seat_gap = abs(plane_economy_seats - sold_economy_seats)
        
        # Check if the number of sold seats exceeds available business seats
        if business_seat_gap > 0: 
            oversold_business_list.append([plane_model, 0]) # No oversold seats.
        else:
            oversold_business_list.append([plane_model, business_seat_gap]) # Append oversold seats.
            
        # Check if the number of sold seats exceeds available economy seats
        if economy_seat_gap > 0:
            oversold_economy_list.append([plane_model, 0]) # No oversold seats.
        else:
            oversold_economy_list.append([plane_model, economy_seat_gap]) # Append oversold seats.

    return oversold_business_list, oversold_economy_list"""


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


# FARISA SEKANDER
def overweight(passenger_data, fleet_data):
    """Output 1: A list of planes and the number of passengers exceeding luggage 
    weight limits"""
    overweight_passenger_counts = []
    overweight_passenger_details = []

    for plane in fleet_data:
        plane_model = plane[0]  # Plane model
        max_weight = int(plane[7])  # Maximum baggage weight allowed

        # Filter passengers associated with the current plane's gate
        gate = plane[4]
        passengers_at_gate = [p for p in passenger_data if p[2] == gate]

        # Count overweight passengers for the plane
        overweight_count = 0

        for passenger in passengers_at_gate:
            baggage_weight = float(passenger[6])
            if baggage_weight > max_weight:
                overweight_count += 1

                # Calculate the overweight amount to one decimal place
                overweight_amount = round(baggage_weight - max_weight, 1)

                # Add passenger details to the overweight list
                overweight_passenger_details.append([
                    passenger[0],  # Passenger first name
                    passenger[1],  # First letter of last name
                    passenger[2],  # Gate
                    overweight_amount  
                ])

        overweight_passenger_counts.append([plane_model, overweight_count])

    return overweight_passenger_counts, overweight_passenger_details

# result = overweight(passenger_data(), fleet_data())
# print("Overweight Passengers by Plane:", result[0])
# print("Details of Overweight Passengers:", result[1])


# KENDRA NAYANKA
def layover(p_data, f_data):
    '''
    This function returns lists based on the passenger_data() and fleet_data() functions.

    Parameters: 
    p_data (2D list) : Function that returns information of each passenger.
    f_data (2D list) : Function that returns information of each plane model.

    Returns: 
    layover_list (2D list) :    List containing the plane model and the number of passengers
                                who havelayover status in each plane model.
    passenger_list (2D list) :  The second list contians each first name, first letter of surname, 
                                and gate of passengers who have layover status.
    '''
    layover_list = []
    passenger_list = []
    num_layover = 0
    
    for row in f_data:
        plane_list = []
        plane_list.append(row[0])
        destination = row[5]
        for row2 in p_data:
            # checks if the destination from the fleet data corresponds with the passenger data
            if row2[4] == destination:
                # checks if each passenger has a layover status
                if len(row2) > 7:
                    num_layover += 1
        plane_list.append(str(num_layover))
        layover_list.append(plane_list)

    for row in p_data:
        if len(row) > 7:
            info_list = []
            info_list.append(row[0])
            info_list.append(row[1])
            info_list.append(row[2])
            passenger_list.append(info_list)
    return layover_list, passenger_list

# print(layover(passenger_data(), fleet_data()))


# KASHVI ANAND
def time_delay(passenger, fleet):
    delay_list = []
    for line in fleet:
        num = 0
        plane_list = []
        plane_list.append(line[0])
        for line2 in passenger:
            if line[4] == line2[2] and len(line2) > 7:
                num += 1
        plane_list.append(num)
        delay_list.append(plane_list)
    return delay_list

# print(time_delay(passenger_data(), fleet_data()))
# time_delay(passenger_data(), fleet_data())

screen.tracer(0)

passenger = passenger_data()
fleet = fleet_data()
dailyData = daily_data(passenger)
overSold = oversold(fleet, dailyData)
overWeight = overweight(passenger, fleet)
layOver = layover(passenger, fleet)
timeDelay = time_delay(passenger, fleet)

t.penup()
t.goto(-700, 200)
graphical_Mon49(overSold, overWeight, layOver, timeDelay)
t.hideturtle()
turtle.update()
# t.write(layover.layover(passenger, fleet)[0][0][0])

screen.exitonclick()
turtle.done()