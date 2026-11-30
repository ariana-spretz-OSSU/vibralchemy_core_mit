################## YOU TRY IT #########################
# Create one Workout object saved as variable w_one, 
# from Jan 1 2021 at 3:30 PM until 4 PM. 
# You want to estimate the calories from this workout. 
# Print the number of calories for w_one.
pass

# Create another Workout object saved as w_two, 
# from Jan 1 2021 at 3:35 PM until 4 PM. 
# You know you burned 300 calories for this workout.  
# Print the number of calories for w_two. 
pass

#############################################

############## YOU TRY IT #######################
# Answer the question in the comments
# remember that cal_per_hr is 200
w1 = Workout('9/30/2021 2:20 PM','9/30/2021 2:50 PM')  
# # what is the calories val through get_calories()
# # what is the elevation val through get_elev()
# print(w1.get_calories())
# print(w1.get_elev())

w2 = Workout('9/30/2021 2:20 PM','9/30/2021 2:50 PM', 450)  
# # what is the calories val through get_calories()
# # what is the elevation val through get_elev()
# print(w2.get_calories())
# print(w2.get_elev())

rw1 = RunWorkout('9/30/2021 2:20 PM','9/30/2021 2:50 PM', 250) 
# # what is the calories val through get_calories()
# # what is the elevation val through get_elev()
# print(rw1.get_calories())
# print(rw1.get_elev())

rw2 = RunWorkout('9/30/2021 2:20 PM','9/30/2021 2:50 PM', 450, 700) 
# # what is the calories val through get_calories()
# # what is the elevation val through get_elev()
# print(rw2.get_calories())
# print(rw2.get_elev())

rw3 = RunWorkout('9/30/2021 2:20 PM','9/30/2021 2:50 PM', calories=300) 
# # what is the calories val through get_calories()
# # what is the elevation val through get_elev()
# print(rw3.get_calories())
# print(rw3.get_elev())

#############################################

#######################################################
############## AT HOME ####################
#######################################################
def total_elapsed_time(L):
    """ L is a list of tuples (e1, e2) where:
        e1 and e2 are strings representing a date and time. e.g. '9/30/2021 1:35 PM'
        e2 occurs later in time than e1
    Consider the elapsed time for a tuple to be the difference between e2 and e1.
    Returns the sum of all the elapsed times, in seconds, in L. """
    pass
    
# t1 = '1/1/2021 2:00 PM'
# t2 = '1/1/2021 2:05 PM'
# t3 = '3/12/2021 1:22 PM'
# t4 = '3/12/2021 1:32 PM'
# t5 = '7/13/2021 6:00 PM'
# t6 = '7/13/2021 6:02 PM'
# L = [(t1, t2), (t3, t4), (t5, t6)]  # 5min + 10min + 2min = 1020 sec
# print(total_elapsed_time(L))    # prints 1020
    
#############################################

################# 
## HELPER FUNCTION: get the distance between two points
#################
from math import sin, cos, sqrt, atan2, radians

def gpsDistance(p1,p2):
    """Given two points, represented as (lat,lon) tuples, return the
    distance between them in kilometers"""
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

    # def __add__(self, other):
    #     newStart = min(self.startDate, other.startDate)
    #     newEnd = max(self.endDate, other.endDate)
    #     newCalories = self.get_calories() + other.get_calories()
    #     return Workout(str(newStart), str(newEnd), newCalories)