# Behavioural Robotics

**Author:** Kyaw Linn Khant

![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python)
![Webots](https://img.shields.io/badge/Webots-e--puck-444444?style=flat-square)
![OpenCV](https://img.shields.io/badge/OpenCV-Vision-5C3EE8?style=flat-square&logo=opencv)

Behaviour-based controllers for the e-puck robot in Webots, built up from single reflexes to a robot that balances several drives at once. Each controller is a standalone Python file (saved without the `.py` extension) for the e-puck's two wheels, eight infrared proximity sensors, light sensors, ground sensors and camera.

---

## Controllers

**Reactive behaviours**

| File | Behaviour |
|------|-----------|
| `explore` | Braitenberg-style exploration driven by the two outer light sensors |
| `Line Follower` | Follows a line with the ground sensors |
| `Maze` | Solves a maze by following the left wall with the proximity sensors |
| `ball following` | Steers toward an orange object seen by the camera |

**Predator and prey (camera)**

| File | Behaviour |
|------|-----------|
| `HUNT` | Chases blue objects, steering toward the centre of the blue pixels |
| `ESCAPE` | Backs away and turns 180 degrees when it sees red |
| `Hunt+Escape` | Both at once: escape from red takes priority, otherwise chase blue |
| `KLK FOX and RABBIT` | Splits the camera image into a 5 x 5 grid, masks a fox colour (orange) and a rabbit colour (pink) in HSV, and counts the grid cells where each colour fills at least 40%. With 3 or more fox cells it flees; with 3 or more rabbit cells it chases. Shows the grid overlay with OpenCV. |

**Motivated behaviour (internal drives)**

| File | Behaviour |
|------|-----------|
| `food and water` | Hunger and thirst count down; below a threshold the robot uses GPS to drive to the food or water source and refills |
| `default_behaviour + line_following` | Line following as the default activity, interrupted by health needs |
| `7 behaviours` | Hunger, thirst and sleep drives with eating, drinking and sleeping actions, localisation with GPS, and Braitenberg wandering in between |

**Camera vision unit**

`Unit #3 - Camera Vision/webots project` is a full Webots project: the world `Actual Simulation.wbt` and the `BBR` controller, which follows an orange object for a set time and combines it with the hunger, thirst and sleep drives. `Unit #3 - Camera Vision.zip` is an archive of the same project.

## Running

1. Install [Webots](https://cyberbotics.com/) and the Python packages the camera controllers use:
   ```bash
   pip install opencv-python numpy
   ```
2. Open `Unit #3 - Camera Vision/webots project/worlds/Actual Simulation.wbt`, or any world with an e-puck.
3. To try another behaviour, copy its file into a controller folder as `<name>/<name>.py` and set it as the e-puck's controller.

`7 behaviours` imports a `robot` helper module; use the `robot.py` from `Unit #3 - Camera Vision/webots project/controllers/BBR/`.
