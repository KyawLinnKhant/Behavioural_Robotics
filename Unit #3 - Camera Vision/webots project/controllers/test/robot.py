from controller import Robot, DistanceSensor, LightSensor, Motor

# Initialize the Robot
robot = Robot()
time_step = int(robot.getBasicTimeStep())

# Initialize Sensors and Motors
light_sensors = [robot.getLightSensor(f"ls{i}") for i in range(8)]  # 8 light sensors for e-puck
for sensor in light_sensors:
    sensor.enable(time_step)

distance_sensors = [robot.getDistanceSensor(f"ps{i}") for i in range(8)]  # 8 proximity sensors for obstacle detection
for sensor in distance_sensors:
    sensor.enable(time_step)

left_motor = robot.getMotor("left wheel motor")
right_motor = robot.getMotor("right wheel motor")
left_motor.setPosition(float('inf'))
right_motor.setPosition(float('inf'))
left_motor.setVelocity(0)
right_motor.setVelocity(0)

# Constants
MAX_SPEED = 6.28

# Function for Obstacle Avoidance
def obstacle_avoidance():
    left_obstacle = sum([distance_sensors[i].getValue() for i in range(3)])
    right_obstacle = sum([distance_sensors[i].getValue() for i in range(5, 8)])
    if left_obstacle > 80:
        return MAX_SPEED, -MAX_SPEED  # Turn right
    elif right_obstacle > 80:
        return -MAX_SPEED, MAX_SPEED  # Turn left
    return None

# Main Loop
while robot.step(time_step) != -1:
    # Read Light Sensor Values
    light_values = [sensor.getValue() for sensor in light_sensors]

    # Calculate Motor Speeds Based on Light Intensity
    left_speed = MAX_SPEED
    right_speed = MAX_SPEED

    # Check for Obstacle Avoidance
    obstacle_speeds = obstacle_avoidance()
    if obstacle_speeds:
        left_speed, right_speed = obstacle_speeds
    else:
        # Phototaxis Logic
        for i in range(4):  # Left side light sensors
            left_speed -= 0.1 * light_values[i]
        for i in range(4, 8):  # Right side light sensors
            right_speed -= 0.1 * light_values[i]

    # Set Motor Velocities
    left_motor.setVelocity(left_speed)
    right_motor.setVelocity(right_speed)
