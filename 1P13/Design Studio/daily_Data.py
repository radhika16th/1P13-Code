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

"""
Daily Data
"""
def daily_data(passengerData):
    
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
            
            
    print(seatData)         
    return seatData 

def findGate (seatData, gate):
    for i in range (len(seatData)):
        
        if seatData[i][0] == gate:
            return i
        
    return -1


daily_data(passenger_data())