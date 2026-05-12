# Path Planning using RRT* on IIT KGP Map 🗺️🚗

An interactive path planning project that uses the **RRT*** (Rapidly-exploring Random Tree Star) algorithm to generate optimized paths between multiple user-selected locations on a real map image of IIT Kharagpur. The project combines computer vision, graph-based planning, and interactive UI elements for visual route generation. 

---

## Features ✨

* Interactive point selection using mouse clicks
* Multi-location tour/path generation
* Real map-based navigation
* Obstacle-aware path planning
* Optimized routing using RRT*
* Dynamic path visualization
* Automatic node rewiring for shorter paths

---

## Algorithm Used 🧠

### RRT* (Rapidly-exploring Random Tree Star)

The project implements the **RRT*** algorithm, an optimized version of RRT used in robotics and autonomous navigation.

Key operations include:

* Random point sampling
* Nearest node search
* Tree expansion using steering
* Collision checking
* Parent optimization
* Tree rewiring for cost minimization

The algorithm continuously explores the free space of the map and generates efficient obstacle-free paths between selected points. 

---

## Tech Stack ⚙️

* Python
* OpenCV
* NumPy
* Graph-based path planning
* Image processing

---

## How It Works 🔍

```text
Load Map → Select Locations → Generate RRT* Tree → Optimize Paths → Visualize Final Tour
```

1. The map image is converted into a binary occupancy map.
2. Users select multiple valid locations using mouse clicks.
3. RRT* generates obstacle-free paths between consecutive points.
4. The final route is drawn dynamically on the map.

---

## Interactive Controls 🎮

| Action           | Function               |
| ---------------- | ---------------------- |
| Left Mouse Click | Select location        |
| Green Box Click  | Finish point selection |
| Window Close     | Exit program           |

---

## Installation 🚀

Clone the repository:

```bash
git clone https://github.com/ritisha2503/path-planning.git
cd path-planning
```

Install dependencies:

```bash
pip install opencv-python numpy
```

---

## Usage ▶️

Run the script:

```bash
python main.py
```

### Steps:

1. The IIT KGP map window opens.
2. Click on valid white regions to select locations.
3. Select multiple points for the full tour.
4. Click the green confirmation box when done.
5. Watch the optimized path get generated in real time.

---

## Project Structure 📂

```bash
path-planning/
│
├── task1.py
├── iitkgp_map.jpg
├── README.md
└── documentation.pdf
```

---

## Applications 💡

* Robotics navigation
* Autonomous vehicle planning
* Campus navigation systems
* AI motion planning
* Drone route optimization
* Search-space visualization

---

## Future Improvements 🌱

* GUI controls for algorithm parameters
* Weighted terrain costs
* Dynamic obstacle handling
* Shortest-tour optimization
* Real-time vehicle simulation
* Multiple planning algorithms comparison

---

## Author 👩‍💻

Created by Ritisha Bajaj