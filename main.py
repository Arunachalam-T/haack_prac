
import sys
from file_handler import read_input, write_output
from wafer import calculate_centres
from solver import greedy


def main():

    filename = sys.argv[1]

    data = read_input(filename)

    initial = data["InitialPosition"]
    dies = data["Dies"]
    velocity = data["StageVelocity"]
    angular_velocity=data["CameraVelocity"]
    initial_angle=data["InitialAngle"]

    centre = calculate_centres(dies)
    total_time, path = greedy(
       initial, centre, velocity,angular_velocity,initial_angle
    )

    result = {
        "TotalTime": round(total_time, 3),
        "Path": path
    }

    print(result)

    write_output("Output.json", result)


if __name__ == "__main__":
    main()
