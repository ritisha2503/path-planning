import cv2 as cv
import numpy as np

# ----------------------------
# LOAD MAP
# ----------------------------
img = cv.imread("iitkgp_map.jpg")
display_img = img.copy()

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
_, binary = cv.threshold(gray, 240, 255, cv.THRESH_BINARY)

map_array = binary // 255
h, w = map_array.shape


# ----------------------------
# NODE CLASS
# ----------------------------
class Node:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.parent = None
        self.cost = 0


# ----------------------------
# RRT UTILS
# ----------------------------
def get_random_point(width, height):

    while True:
        x = np.random.randint(0, width)
        y = np.random.randint(0, height)

        if map_array[y][x] == 1:
            return (x, y)


def nearest_node(nodes, point):

    closest = nodes[0]
    min_dist = float('inf')

    for node in nodes:
        d = (node.x-point[0])**2 + (node.y-point[1])**2

        if d < min_dist:
            min_dist = d
            closest = node

    return closest


def steer(from_node, to_point, step_size=8):

    theta = np.arctan2(to_point[1]-from_node.y, to_point[0]-from_node.x)

    new_x = int(from_node.x + step_size*np.cos(theta))
    new_y = int(from_node.y + step_size*np.sin(theta))

    new_node = Node(new_x, new_y)
    new_node.parent = from_node

    return new_node


def edge_is_free(map_array, x1, y1, x2, y2):

    steps = max(abs(x2-x1), abs(y2-y1))

    if steps == 0:
        return False

    for i in range(steps+1):

        t = i/steps
        x = int(x1 + t*(x2-x1))
        y = int(y1 + t*(y2-y1))

        if x < 0 or x >= w or y < 0 or y >= h:
            return False

        if map_array[y][x] == 0:
            return False

    return True


def dist(n1, n2):
    return np.sqrt((n1.x-n2.x)**2 + (n1.y-n2.y)**2)


def near_nodes(nodes, new_node, radius=25):

    nearby = []

    for node in nodes:
        if dist(node, new_node) < radius:
            nearby.append(node)

    return nearby


def choose_parent(near_nodes_list, nearest, new_node):

    best_parent = nearest
    best_cost = nearest.cost + dist(nearest, new_node)

    for node in near_nodes_list:

        if edge_is_free(map_array, node.x, node.y, new_node.x, new_node.y):

            cost = node.cost + dist(node, new_node)

            if cost < best_cost:
                best_parent = node
                best_cost = cost

    new_node.parent = best_parent
    new_node.cost = best_cost

    return new_node


def rewire(nodes, near_nodes_list, new_node):

    for node in near_nodes_list:

        new_cost = new_node.cost + dist(new_node, node)

        if new_cost < node.cost:

            if edge_is_free(map_array, new_node.x, new_node.y, node.x, node.y):

                node.parent = new_node
                node.cost = new_cost


# ----------------------------
# LOCATION SELECTION UI
# ----------------------------

points = []

cv.putText(display_img,
            "Click to select locations",
            (30,40),
            cv.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,255),
            2)

cv.putText(display_img,
            "Click green box when done",
            (30,80),
            cv.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0,255,255),
            2)

box_top_left = (30,110)
box_bottom_right = (80,160)

cv.rectangle(display_img,
                box_top_left,
                box_bottom_right,
                (0,255,0),
                -1)


def click_event(event, x, y, flags, param):

    global display_img

    if event == cv.EVENT_LBUTTONDOWN:

        # checkbox clicked
        if (box_top_left[0] <= x <= box_bottom_right[0] and
            box_top_left[1] <= y <= box_bottom_right[1]):

            # clear UI elements
            display_img = img.copy()

            # redraw selected points
            for i,(px,py) in enumerate(points):
                cv.circle(display_img,(px,py),7,(255,0,0),-1)
                cv.putText(display_img,str(i+1),(px+10,py-10),
                            cv.FONT_HERSHEY_SIMPLEX,0.6,(255,255,255),2)

            cv.imshow("Select Points", display_img)
            cv.waitKey(300)
            cv.destroyWindow("Select Points")
            return


        if map_array[y][x] == 1:

            points.append((x,y))
            idx = len(points)

            cv.circle(display_img,(x,y),7,(255,0,0),-1)

            cv.putText(display_img,
                        str(idx),
                        (x+10,y-10),
                        cv.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (255,255,255),
                        2)

            cv.imshow("Select Points", display_img)


cv.imshow("Select Points", display_img)
cv.setMouseCallback("Select Points", click_event)

while True:
    if cv.getWindowProperty("Select Points", cv.WND_PROP_VISIBLE) < 1:
        break
    cv.waitKey(50)

if len(points) < 2:
    print("Please select at least 2 locations.")
    exit()

points.append(points[0])


# ----------------------------
# RRT* FUNCTION
# ----------------------------
def rrt_star(start_xy, goal_xy):

    nodes = []

    start = Node(start_xy[0], start_xy[1])
    goal = Node(goal_xy[0], goal_xy[1])

    nodes.append(start)

    for i in range(80000):

        rand_point = get_random_point(w, h)

        nearest = nearest_node(nodes, rand_point)

        new_node = steer(nearest, rand_point)

        if new_node.x == nearest.x and new_node.y == nearest.y:
            continue

        if edge_is_free(map_array, nearest.x, nearest.y, new_node.x, new_node.y):

            near_list = near_nodes(nodes, new_node)

            new_node = choose_parent(near_list, nearest, new_node)

            nodes.append(new_node)

            rewire(nodes, near_list, new_node)

            if dist(new_node, goal) < 70:
                goal.parent = new_node
                goal.cost = new_node.cost + dist(new_node, goal)
                return goal

    return None


def extract_path(goal):

    path = []
    node = goal

    while node is not None:
        path.append((node.x,node.y))
        node = node.parent

    return path[::-1]


# ----------------------------
# RUN TOUR
# ----------------------------
for i in range(len(points)-1):

    start_xy = points[i]
    goal_xy = points[i+1]

    goal_node = rrt_star(start_xy, goal_xy)

    if goal_node is None:
        print("Path not found")
        continue

    path = extract_path(goal_node)

    for j in range(len(path)-1):

        cv.line(display_img,
                path[j],
                path[j+1],
                (0,0,255),
                4,
                cv.LINE_AA)

        cv.imshow("Tour Path", display_img)
        cv.waitKey(1)


cv.waitKey(0)
cv.destroyAllWindows()