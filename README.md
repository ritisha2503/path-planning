Implemented the RRT* (Rapidly-exploring Random Tree Star) algorithm for path planning on a real-world map of IIT Kharagpur. The system preprocesses the map using OpenCV to generate a binary occupancy grid, distinguishing traversable road regions from obstacles.

An interactive interface allows users to select multiple waypoints directly on the map. The algorithm then computes collision-free paths between consecutive points using sampling-based motion planning, with tree rewiring to optimize path cost.

The implementation includes nearest-neighbor search, steering functions, collision checking, and cost-based parent selection, with real-time visualization of path generation.