
import math
def distance(a, b):
    dist = ((a[0] - b[0]) ** 2 +
            (a[1] - b[1]) ** 2) ** 0.5

    return dist


def travel_time(a, b, velocity):
    dist = distance(a, b)

    return dist / velocity

def angle_time(initial,target,camera_velocity):
    diff=(initial-target)%360
    diff=min(diff,360-diff)
    return diff/camera_velocity