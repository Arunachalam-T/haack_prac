import math
def calculate_centres(dies):
    centre = []

    for i in range(len(dies)):
        sumx = 0
        sumy = 0
        a=dies[i]["Corners"][0]
        b=dies[i]["Corners"][1]
        dy=b[1]-a[1]
        dx=b[0]-a[0]
        for j in range(4):
            sumx += dies[i]["Corners"][j][0]
            sumy += dies[i]["Corners"][j][1]

        centre.append((sumx / 4, sumy / 4,math.degrees(math.atan2(dy,dx))))

    return centre
