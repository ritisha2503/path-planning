Project Title:
Path Planning on IIT Kharagpur Map

Description:
This project implements the RRT* (Rapidly-exploring Random Tree Star) path planning algorithm on a map of IIT Kharagpur. The program allows the user to interactively select multiple locations on the map. The algorithm then computes collision-free paths between each pair of consecutive locations and finally returns to the starting location, forming a complete tour.

The implementation uses OpenCV for visualization and user interaction.

--------------------------------------------------

System Requirements

Python version:
Python 3.8 or higher

Required Python libraries:
1. opencv-python
2. numpy

--------------------------------------------------

Installation

Install the required packages using pip:

pip install opencv-python numpy

--------------------------------------------------

Files Required

Place the following files in the same directory:

1. main python file
2. iitkgp_map.jpg

Example folder structure:

project_folder/
    rrt_star_path_planning.py
    iitkgp_map.jpg
    README.txt

--------------------------------------------------

Running the Program

Run the program using:

python rrt_star_path_planning.py

--------------------------------------------------

How to Use the Program

1. When the program starts, a map of IIT Kharagpur will appear.

2. Instructions will be displayed at the top of the screen:
   "Click to select locations"
   "Click green box when done"

3. Use the mouse to click on road locations on the map.
   Each selected location will be marked with a blue point
   and numbered sequentially.

4. After selecting all locations, click the green box.

5. The program will automatically compute paths between
   consecutive locations using the RRT* algorithm.

6. The final path between locations will be displayed in red.

7. The path will also return to the starting location to form a loop.

--------------------------------------------------

Algorithm Used

The project uses the RRT* (Rapidly-exploring Random Tree Star) algorithm, which is an optimized version of the RRT algorithm. RRT* improves path quality by rewiring the tree whenever a shorter path is discovered.

--------------------------------------------------

Notes

1. Points must be selected on traversable regions (roads).
2. If a path between two locations cannot be found within
   the iteration limit, the program prints:
   "Path not found".
3. Increasing the iteration count can improve reliability
   but will increase runtime.

--------------------------------------------------