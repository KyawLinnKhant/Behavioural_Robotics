from controller import Robot, Camera
import time

TIMESTEP = 64
MAX_SPEED = 6.28  # Maximum allowable motor speed
FOLLOW_DURATION = 5  # Duration to follow orange object in seconds

# Survival parameters
HUNGER = 1000
THIRST = 1000
SLEEP = 1000

# Thresholds
HUNGER_THRESHOLD = 600
THIRST_THRESHOLD = 600
SLEEP_THRESHOLD = 600


def clamp_speed(speed):
    """Ensure the speed does not exceed the maximum or minimum allowed values."""
    return max(-MAX_SPEED, min(MAX_SPEED, speed))


def follow_orange_for_duration(robot, camera, duration):
    """Follow an orange object for a specified duration."""
    left_motor = robot.getDevice('left wheel motor')
    right_motor = robot.getDevice('right wheel motor')
    end_time = time.time() + duration

    while time.time() < end_time and robot.step(TIMESTEP) != -1:
        # Get camera image
        image = camera.getImage()
        width = camera.getWidth()
        height = camera.getHeight()

        # Initialize orange intensity and pixel count
        orange_intensity = 0
        orange_count = 0

        # Process the image to detect orange
        for x in range(width):
            for y in range(height):
                r = camera.imageGetRed(image, width, x, y)
                g = camera.imageGetGreen(image, width, x, y)
                b = camera.imageGetBlue(image, width, x, y)

                # Detect orange pixels (adjust thresholds)
                if r > 200 and g > 100 and g < 200 and b < 100 and r > g and r > b:
                    orange_intensity += x - (width // 2)  # Calculate relative position
                    orange_count += 1

        # Compute motor speeds based on orange object position
        if orange_count > 0:
            orange_center = orange_intensity / orange_count
            proportional_gain = 0.02  # Scale turning based on target's position
            left_speed = MAX_SPEED - proportional_gain * orange_center
            right_speed = MAX_SPEED + proportional_gain * orange_center
        else:
            # No orange detected - stop motors
            left_speed = 0.0
            right_speed = 0.0

        # Clamp speeds
        left_speed = clamp_speed(left_speed)
        right_speed = clamp_speed(right_speed)

        # Debugging output
        print(f"[Following Orange] Pixels Detected: {orange_count}, Center: {orange_intensity}")
        print(f"[Following Orange] Left Speed: {left_speed}, Right Speed: {right_speed}")

        # Set motor speeds
        left_motor.setVelocity(left_speed)
        right_motor.setVelocity(right_speed)


def eating(robot):
    global HUNGER
    print("🟢 Eating to reduce hunger...")
    time.sleep(2)  # Simulate eating
    HUNGER = 950  # Reset hunger level
    print(f"🟢 Hunger level now at {HUNGER}.")


def drinking(robot):
    global THIRST
    print("💧 Drinking water to quench thirst...")
    time.sleep(2)  # Simulate drinking
    THIRST = 950  # Reset thirst level
    print(f"💧 Thirst level now at {THIRST}.")


def sleeping(robot):
    global SLEEP
    print("🛌 Sleeping to recharge energy...")
    time.sleep(2)  # Simulate sleeping
    SLEEP = 950  # Reset sleep level
    print(f"🛌 Sleep level now at {SLEEP}.")


def update_survival_params():
    """Decrease survival parameters over time."""
    global HUNGER, THIRST, SLEEP
    HUNGER -= 1
    THIRST -= 1
    SLEEP -= 1


def run_robot(robot):
    # Initialize motors and camera
    left_motor = robot.getDevice('left wheel motor')
    right_motor = robot.getDevice('right wheel motor')
    left_motor.setPosition(float('inf'))
    right_motor.setPosition(float('inf'))
    left_motor.setVelocity(0.0)
    right_motor.setVelocity(0.0)

    camera = robot.getDevice('camera')
    camera.enable(TIMESTEP)

    while robot.step(TIMESTEP) != -1:
        update_survival_params()

        # Check if robot should follow orange ball
        image = camera.getImage()
        width = camera.getWidth()
        height = camera.getHeight()
        orange_detected = False

        for x in range(width):
            for y in range(height):
                r = camera.imageGetRed(image, width, x, y)
                g = camera.imageGetGreen(image, width, x, y)
                b = camera.imageGetBlue(image, width, x, y)

                if r > 200 and g > 100 and g < 200 and b < 100 and r > g and r > b:
                    orange_detected = True
                    break

            if orange_detected:
                break

        if orange_detected:
            print("[Trigger] Orange detected! Following for 5 seconds...")
            follow_orange_for_duration(robot, camera, FOLLOW_DURATION)
        elif HUNGER < HUNGER_THRESHOLD:
            eating(robot)
        elif THIRST < THIRST_THRESHOLD:
            drinking(robot)
        elif SLEEP < SLEEP_THRESHOLD:
            sleeping(robot)
        else:
            # Default behavior: simple movement
            print("🚶 Default movement. No immediate needs or targets.")
            left_motor.setVelocity(0.5 * MAX_SPEED)
            right_motor.setVelocity(0.5 * MAX_SPEED)

        # Debugging output
        print(f"Status: Hunger={HUNGER}, Thirst={THIRST}, Sleep={SLEEP}")


if __name__ == "__main__":
    my_robot = Robot()
    run_robot(my_robot)
