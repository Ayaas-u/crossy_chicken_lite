from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random

# Camera-related variables
camera_pos = (0, -720, 820)
camera_target = (0, -120, 0)

fovY = 95
GRID_LENGTH = 600
rand_var = 423
# World settings
LANE_WIDTH = 120
GROUND_Z = 0

# River block settings
BLOCK_LENGTH_Y = 70
BLOCK_HEIGHT = 12

# Scroll settings
SCROLL_SPEED = 4.0

# Lane data
lanes = []
incoming_lane = None

# Scroll state
scroll_offset = 0.0
is_scrolling = False
rows_advanced = 0


def draw_text(x, y, text, font=GLUT_BITMAP_HELVETICA_18):
    glColor3f(1, 1, 1)
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()

    gluOrtho2D(0, 1000, 0, 800)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(font, ord(ch))

    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)


def get_lane_color(lane_type):
    color_table = {
        "pavement": (0.82, 0.82, 0.78),
        "road": (0.25, 0.25, 0.25),
        "median": (0.25, 0.65, 0.25),
        "river": (0.20, 0.50, 0.90)
    }
    return color_table[lane_type]


def create_river_blocks(direction, speed):
    return [
        {"x": -450, "width": 140, "speed": speed, "direction": direction},
        {"x": -50,  "width": 120, "speed": speed, "direction": direction},
        {"x": 300,  "width": 160, "speed": speed, "direction": direction},
    ]


def create_lane(lane_type):
    lane_info = {
        "type": lane_type,
        "color": get_lane_color(lane_type),
        "blocks": []
    }

    if lane_type == "river":
        direction = random.choice([-1, 1])
        speed = random.uniform(0.8, 1.5)
        lane_info["blocks"] = create_river_blocks(direction, speed)

    return lane_info


def choose_next_lane_type():
    """
    Simple rule-based generation for new rows.
    New rows are inserted at the far/top end.
    """
    if len(lanes) == 0:
        return "pavement"

    far_lane_type = lanes[0]["type"]

    if far_lane_type == "river":
        return random.choice(["river", "road", "median"])
    elif far_lane_type == "road":
        return random.choice(["road", "median", "pavement", "river"])
    elif far_lane_type == "median":
        return random.choice(["road", "river", "pavement"])
    else:  # pavement
        return random.choice(["road", "river", "median"])


def init_lanes():
    global lanes

    lane_sequence = [
        "pavement",
        "road",
        "road",
        "median",
        "river",
        "river",
        "pavement",
        "road"
    ]

    lanes = []
    for lane_type in lane_sequence:
        lanes.append(create_lane(lane_type))


def draw_lane(y_start, y_end, color):
    glColor3f(color[0], color[1], color[2])
    glBegin(GL_QUADS)
    glVertex3f(-GRID_LENGTH, y_start, GROUND_Z)
    glVertex3f(GRID_LENGTH, y_start, GROUND_Z)
    glVertex3f(GRID_LENGTH, y_end, GROUND_Z)
    glVertex3f(-GRID_LENGTH, y_end, GROUND_Z)
    glEnd()


def draw_lane_divider(y_value):
    glColor3f(1, 1, 1)
    glLineWidth(2)
    glBegin(GL_LINES)
    glVertex3f(-GRID_LENGTH, y_value, GROUND_Z + 1)
    glVertex3f(GRID_LENGTH, y_value, GROUND_Z + 1)
    glEnd()


def draw_block(x_center, y_center, width_x, length_y, height_z):
    x1 = x_center - width_x / 2
    x2 = x_center + width_x / 2
    y1 = y_center - length_y / 2
    y2 = y_center + length_y / 2
    z1 = GROUND_Z
    z2 = GROUND_Z + height_z

    glColor3f(0.72, 0.58, 0.34)

    glBegin(GL_QUADS)
    # Top
    glVertex3f(x1, y1, z2)
    glVertex3f(x2, y1, z2)
    glVertex3f(x2, y2, z2)
    glVertex3f(x1, y2, z2)

    # Front
    glVertex3f(x1, y1, z1)
    glVertex3f(x2, y1, z1)
    glVertex3f(x2, y1, z2)
    glVertex3f(x1, y1, z2)

    # Back
    glVertex3f(x1, y2, z1)
    glVertex3f(x2, y2, z1)
    glVertex3f(x2, y2, z2)
    glVertex3f(x1, y2, z2)

    # Left
    glVertex3f(x1, y1, z1)
    glVertex3f(x1, y2, z1)
    glVertex3f(x1, y2, z2)
    glVertex3f(x1, y1, z2)

    # Right
    glVertex3f(x2, y1, z1)
    glVertex3f(x2, y2, z1)
    glVertex3f(x2, y2, z2)
    glVertex3f(x2, y1, z2)
    glEnd()


def draw_lane_with_contents(lane, y1, y2):
    y_center = (y1 + y2) / 2

    draw_lane(y1, y2, lane["color"])
    draw_lane_divider(y2)

    if lane["type"] == "river":
        for block in lane["blocks"]:
            draw_block(
                x_center=block["x"],
                y_center=y_center,
                width_x=block["width"],
                length_y=BLOCK_LENGTH_Y,
                height_z=BLOCK_HEIGHT
            )


def update_lane_blocks(lane):
    if lane["type"] != "river":
        return

    for block in lane["blocks"]:
        block["x"] += block["speed"] * block["direction"]

        half_width = block["width"] / 2

        if block["direction"] == 1 and block["x"] - half_width > GRID_LENGTH:
            block["x"] = -GRID_LENGTH - half_width

        if block["direction"] == -1 and block["x"] + half_width < -GRID_LENGTH:
            block["x"] = GRID_LENGTH + half_width


def update_river_blocks():
    for lane in lanes:
        update_lane_blocks(lane)

    if incoming_lane is not None:
        update_lane_blocks(incoming_lane)


def start_forward_scroll():
    global is_scrolling, incoming_lane

    if is_scrolling:
        return

    next_type = choose_next_lane_type()
    incoming_lane = create_lane(next_type)
    is_scrolling = True


def finish_forward_scroll():
    global lanes, incoming_lane, scroll_offset, is_scrolling, rows_advanced

    # Remove nearest/front row and add a new far/top row
    lanes.pop()
    lanes.insert(0, incoming_lane)

    incoming_lane = None
    scroll_offset = 0.0
    is_scrolling = False
    rows_advanced += 1


def update_world_scroll():
    global scroll_offset

    if not is_scrolling:
        return

    scroll_offset += SCROLL_SPEED

    if scroll_offset >= LANE_WIDTH:
        finish_forward_scroll()


def keyboardListener(key, x, y):
    global lanes, incoming_lane, scroll_offset, is_scrolling, rows_advanced

    if key == b'w' or key == b'W':
        start_forward_scroll()

    elif key == b'r' or key == b'R':
        init_lanes()
        incoming_lane = None
        scroll_offset = 0.0
        is_scrolling = False
        rows_advanced = 0


def specialKeyListener(key, x, y):
    global camera_pos
    cam_x, cam_y, cam_z = camera_pos

    if key == GLUT_KEY_LEFT:
        cam_x -= 10
    if key == GLUT_KEY_RIGHT:
        cam_x += 10
    if key == GLUT_KEY_UP:
        cam_y -= 10
    if key == GLUT_KEY_DOWN:
        cam_y += 10

    camera_pos = (cam_x, cam_y, cam_z)


def mouseListener(button, state, x, y):
    pass


def setupCamera():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(fovY, 1.25, 0.1, 1500)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    x, y, z = camera_pos
    gluLookAt(
        x, y, z,
        0, 0, 0,
        0, 0, 1
    )


def draw_environment_step5():
    total_rows = len(lanes)
    base_start_y = -(total_rows // 2) * LANE_WIDTH

    # Draw the incoming far/top row while scrolling
    if incoming_lane is not None:
        incoming_y1 = base_start_y - LANE_WIDTH + scroll_offset
        incoming_y2 = base_start_y + scroll_offset
        draw_lane_with_contents(incoming_lane, incoming_y1, incoming_y2)

    current_y = base_start_y + scroll_offset

    for lane in lanes:
        y1 = current_y
        y2 = current_y + LANE_WIDTH

        draw_lane_with_contents(lane, y1, y2)

        current_y += LANE_WIDTH


def idle():
    update_river_blocks()
    update_world_scroll()
    glutPostRedisplay()


def showScreen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glViewport(0, 0, 1000, 800)

    setupCamera()
    draw_environment_step5()

    draw_text(10, 770, "Step 5: Row recycling / forward progression")
    draw_text(10, 740, "Press W to move forward one row")
    draw_text(10, 710, "Press R to reset")
    draw_text(10, 680, f"Rows Advanced: {rows_advanced}")
    draw_text(10, 650, f"Scrolling: {is_scrolling}")
    draw_text(10, 620, f"Camera Position: {camera_pos}")

    glutSwapBuffers()


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(1000, 800)
    glutInitWindowPosition(0, 0)
    glutCreateWindow(b"Crossy Road - Step 5")

    glEnable(GL_DEPTH_TEST)
    glClearColor(0.08, 0.08, 0.12, 1.0)

    init_lanes()

    glutDisplayFunc(showScreen)
    glutKeyboardFunc(keyboardListener)
    glutSpecialFunc(specialKeyListener)
    glutMouseFunc(mouseListener)
    glutIdleFunc(idle)

    glutMainLoop()


if __name__ == "__main__":
    main()