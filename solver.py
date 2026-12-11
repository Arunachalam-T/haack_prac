
from calculator import travel_time,angle_time
def greedy(initial, centre, velocity,angular_velo,initial_angle):

    n = len(centre)
    visited = [False] * n

    current = initial
    total_time = 0
    path = [initial]

    for i in range(n):

        mintime = float('inf')
        nearest = -1

        for j in range(n):

            if visited[j]:
                continue

            time = travel_time(
                current, centre[j], velocity
            )
            cam_time=angle_time(initial_angle,centre[j][2],angular_velo)
            fin_time=max(cam_time,time)
            if fin_time < mintime:
                mintime = fin_time
                nearest = j
                angle=centre[j][2]


        visited[nearest] = True
        total_time += mintime
        initial_angle=angle

        current = centre[nearest]
        path.append((current[0],current[1]))

    return total_time, path
