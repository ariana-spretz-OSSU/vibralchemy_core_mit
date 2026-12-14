################## YOU TRY IT #########################
# Create one Workout object saved as variable w_one, 
# from Jan 1 2021 at 3:30 PM until 4 PM. 
# You want to estimate the calories from this workout. 
# Print the number of calories for w_one.
# Create one Workout object saved as variable w_one, 
# from Jan 1 2021 at 3:30 PM until 4 PM. 
# You want to estimate the calories from this workout. 
# Print the number of calories for w_one.
from dateutil import parser

class Workout:
    cal_per_hr = 200
    def __init__(self, start, end, calories=None):
        self.start = parser.parse(start)
        self.end = parser.parse(end)
        self.calories = calories # may be None
        self.icon = '😓😓'
        self.kind = 'Workout'
    def get_calories(self):
        if (self.calories == None):
            return Workout.cal_per_hr*(self.end-self.start).total_seconds()/3600
        else:
            return self.calories       
    def get_start(self):
        return self.start
    def get_end(self):
        return self.end
    def set_calories(self, calories):
        self.calories = calories
    def set_start(self, start):
        self.start = start
    def set_end(self, end):
        self.end = end

        
w_one = Workout('Jan 1 2021 3:30 PM', 'Jan 1 2021 4 PM')
print(w_one.get_calories()) # Output: 100.0

# Create another Workout object saved as w_two, 
# from Jan 1 2021 at 3:35 PM until 4 PM. 
# You know you burned 300 calories for this workout.  
# Print the number of calories for w_two. 
class Workout(object):
    def __init__(self, start, end, calories):
        self.start = start
        self.end = end
        self.calories = calories
        self.icon = '😓😓'
        self.kind = 'Workout'
    def get_calories(self):
        return self.calories
    def get_start(self):
        return self.start
    def get_end(self):
        return self.end
    def set_calories(self, calories):
        self.calories = calories
    def set_start(self, start):
        self.start = start
    def set_end(self, end):
        self.end = end
        
#w_one = Workout('Jan 1 2021 3:30 PM', 'Jan 1 2021 4 PM', 150)
w_two = Workout('Jan 1 2021 3:35 PM', 'Jan 1 2021 4 PM', 300)
print(w_two.get_calories()) # Output: 300

#############################################

############## YOU TRY IT #######################
# Answer the question in the comments
# remember that cal_per_hr is 200
from dateutil import parser

class Workout:
    cal_per_hr = 200
    def __init__(self, start, end, calories=None):
        self.start = parser.parse(start)
        self.end = parser.parse(end)
        self.calories = calories # may be None
        self.icon = '😓😓'
        self.kind = 'Workout'
    def get_calories(self):
        if (self.calories == None):
            return Workout.cal_per_hr*(self.end-self.start).total_seconds()/3600
        else:
            return self.calories       
    def get_start(self):
        return self.start
    def get_end(self):
        return self.end
    def set_calories(self, calories):
        self.calories = calories
    def set_start(self, start):
        self.start = start
    def set_end(self, end):
        self.end = end


class RunWorkout(Workout):
    def __init__(self, start, end, elev=0, calories=None):
        super().__init__(start,end,calories)
        self.icon = '�'
        self.kind = 'Running'
        self.elev = elev
    def get_elev(self):
        return self.elev
    def set_elev(self, e):
        self.elev = e 

# Answer the question in the comments
# remember that cal_per_hr is 200
w1 = Workout('9/30/2021 2:20 PM','9/30/2021 2:50 PM')  
print(w1.get_calories()) # Output: 100.0
# print(w1.get_elev())   # Output: AttributeError: 'Workout' object has no attribute 'get_elev'.

w2 = Workout('9/30/2021 2:20 PM','9/30/2021 2:50 PM', 450)  
print(w2.get_calories()) # Output: 450
# print(w2.get_elev())   # Output: AttributeError: 'Workout' object has no attribute 'get_elev'
rw1 = RunWorkout('9/30/2021 2:20 PM','9/30/2021 2:50 PM', 250) 
print(rw1.get_calories()) # Output: 100.0
print(rw1.get_elev())     # Output: 250

rw2 = RunWorkout('9/30/2021 2:20 PM','9/30/2021 2:50 PM', 450, 700) 
print(rw2.get_calories()) # Output: 700
print(rw2.get_elev())     # Output: 450

rw3 = RunWorkout('9/30/2021 2:20 PM','9/30/2021 2:50 PM', calories=300) 
print(rw3.get_calories()) # Output: 300
print(rw3.get_elev())     # Output: 0


#############################################

#######################################################
############## AT HOME ####################
#######################################################
def total_elapsed_time(L):
    """ L is a list of tuples (e1, e2) where:
        e1 and e2 are strings representing a date and time. e.g. '9/30/2021 1:35 PM'
        e2 occurs later in time than e1
    Consider the elapsed time for a tuple to be the difference between e2 and e1.
    Returns the sum of all the elapsed times, in seconds, in L. 
    """
    total_seconds = 0
    for e1, e2 in L:
        start = parser.parse(e1)
        end = parser.parse(e2)
        total_seconds += (end - start).total_seconds()
    return total_seconds
    
t1 = '1/1/2021 2:00 PM'
t2 = '1/1/2021 2:05 PM'
t3 = '3/12/2021 1:22 PM'
t4 = '3/12/2021 1:32 PM'
t5 = '7/13/2021 6:00 PM'
t6 = '7/13/2021 6:02 PM'
L = [(t1, t2), (t3, t4), (t5, t6)]  # 5min + 10min + 2min = 1020 sec
print(total_elapsed_time(L))    # Output: 1020
    
#############################################

################# 
## HELPER FUNCTION: get the distance between two points
#################
from math import sin, cos, sqrt, atan2, radians

def gpsDistance(p1,p2):
    """ Given two points, represented as (lat,lon) tuples, return the
    distance between them in kilometers
    """
    R = 6373.0     # approximate radius of earth in km

    lat1 = radians(p1[0])
    lon1 = radians(p1[1])
    lat2 = radians(p2[0])
    lon2 = radians(p2[1])

    #compute haversine distance
    dlon = lon2 - lon1
    dlat = lat2 - lat1

    a = sin(dlat / 2)**2 + cos(lat1) * cos(lat2) * sin(dlon / 2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return R * c

point_1 = (-32.7485, -60.7336)
point_2 = (-32.9442, -60.6505)

km = gpsDistance(point_1, point_2)
print(km)  # Output: 23.1