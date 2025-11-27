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
        # assigns the plane model to a variable
        first = line[0]

        # displays the titles of each box with the name of the plane model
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
        
        # displays the box for the other information about the plane model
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
    
    # displays the number of oversold business seats
    t.goto(-725, 150)
    for line in overSold[0]:
        business_seats = line[1]
        t.write("Oversold Business Seats: " + str(business_seats))
        t.forward(200)
    
    # displays the number of oversold economy seats
    t.goto(-725, 125)
    for line in overSold[1]:
        economy_seats = line[1]
        t.write("Oversold Economy Seats: " + str(economy_seats))
        t.forward(200)
    
    # displays the number of passengers with overweight luggages
    t.goto(-725, 100)
    for line in overWeight[0]:
        overweight_bags = str(line[1])
        t.write("Overweight Bags: " + overweight_bags)
        t.forward(200)
    
    # displays the number of passengers with layover status
    t.goto(-725, 75)
    for line in layOver[0]:
        layovers = line[1]
        t.write("Layover Passengers: " + layovers)
        t.forward(200)
    
    # displays the number of passengers with layover status and late flights
    t.goto(-725, 50)
    for line in timeDelay:
        lay_lates = str(line[1])
        t.write("Late Layover Passengers: " + lay_lates)
        t.forward(200)


# PASSENGER DATA
def passenger_data():
    '''This function reads passenger data from a file, processes it, and returns a list of non-empty data items.

    Returns:
    passenger_data: A list of non-empty passenger data items from the file, with each item stripped of spaces.
    '''
    
    passenger_list = []
    
    # opens the file inside the function
    file = open("passenger_data_v1.txt", "r")
    
    for line in file:
        individual = []
        
        # strips and splits from commas
        individual = line.strip().strip(",").split(",")
        passenger_list.append(individual)
        
    # closes the file before returning to prevent corrupting the file
    file.close()
    return passenger_list


# FLEET DATA
def fleet_data():
    '''This function reads fleet data from a file, processes it, and returns a list of plane data entries.

    Returns:
    plane_data: A list of lists, where each sublist contains the processed data for a plane, with 
                spaces removed from the last element of each line.
    '''
    
    plane_data = []
    
    # opens the file inside the function
    file = open("fleet_data.txt")
    
    for line in file:
        x = line.split(",")
        
        # strips the '\n' from the end of the sublists
        x[-1] = x[-1].strip()
    
        plane_data.append(x)
    
    # closes the file before returning to prevent corrupting the file
    file.close()
    return plane_data


# ADWITA KASHYAP
def daily_data(passengerData):
    '''Accepts a 2D list of passenger data as a parameter. Creates a summary
    of the number of economy and business class passengers at each gate.
    Returns this summary as a 2D list.
    '''
    
    gateCol = 2
    seatCol = 3
    seatData = []
    
    for passenger in passengerData:
        
        #tempList = [Gate, # of Business, # of Economy]
        tempList = []
        
        #Gate number
        tempList.append(passenger[gateCol])
        
        #Seat Class
        if passenger[seatCol] =="E":
            tempList.extend([0, 1])
        else:
            tempList.extend([1, 0])
        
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


# ADWITA KASHYAP
def findGate (seatData, gate):
    '''Helper function for daily data function. Accepts 2D list for seatData
    and string for the gate. Returns integer corresponding to index in seatData
    or returns -1 if the given gate is not in seatData yet.
    '''
    
    for i in range (len(seatData)):
        
        if seatData[i][0] == gate:
            return i
        
    return -1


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
    
    # loops through fleet data for the first sublist (layover_list)
    for row in f_data:
        plane_list = []
        
        # adds the names of the plane models to a list
        plane_list.append(row[0])
        
        # assigns the destination of each plane model to a variable
        destination = row[5]
        num_layover = 0
        for row2 in p_data:
            
            # checks if the destination from the fleet data corresponds with the passenger data
            if row2[4] == destination:
                
                # checks if each passenger has a layover status
                if len(row2) > 7:
                    
                    # accumulates the number of passengers who have layover status in each plane model
                    num_layover += 1
        plane_list.append(str(num_layover))
        layover_list.append(plane_list)
    
    # loops through passenger data for the second sublist (passenger_list)
    for row in p_data:
        
        # checks if passengers have layover status
        if len(row) > 7:
            
            # adds first name, first letter of surname, and gate to the sublist
            info_list = []
            info_list.append(row[0])
            info_list.append(row[1])
            info_list.append(row[2])
            passenger_list.append(info_list)
    return layover_list, passenger_list


# KASHVI ANAND
def time_delay(passenger, fleet):
    '''Calculates the total number of passengers from delayed flights with a layover.
    And returns a 2D list with plane models and the total number of late passengers with layovers.
    '''
    
    delay_list = []
    for line in fleet:
        num = 0
        plane_list = []
        plane_list.append(line[0])
        for line2 in passenger:
            if line[4] == line2[2] and len(line2) > 7 and line2[5] == 'Late':
                num += 1
        plane_list.append(num)
        delay_list.append(plane_list)
    return delay_list

# updates the screen
screen.tracer(0)

# running functions to produce 2D lists required for the graphics
passenger = passenger_data()
fleet = fleet_data()
dailyData = daily_data(passenger)
overSold = oversold(fleet, dailyData)
overWeight = overweight(passenger, fleet)
layOver = layover(passenger, fleet)
timeDelay = time_delay(passenger, fleet)

t.penup()

# initializing the turtle point
t.goto(-700, 200)

# running the display graphics
graphical_Mon49(overSold, overWeight, layOver, timeDelay)
t.hideturtle()
turtle.update()

screen.exitonclick()
turtle.done()