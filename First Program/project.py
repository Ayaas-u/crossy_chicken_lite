from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

# Camera-related variables
camera_pos = (0, -720, 820)
camera_target = (0, -120, 0)

fovY = 95
GRID_LENGTH = 600
rand_var = 423

CAR_OFFSET = 220
TRAFFIC_EDGE = 2600

# 2-lane road cars
car1_x = TRAFFIC_EDGE + 0
car1_y = 260

car2_x = TRAFFIC_EDGE + 700
car2_y = 140

# 3-lane road cars
car3_x = TRAFFIC_EDGE + 350
car3_y = -160

car4_x = TRAFFIC_EDGE + 1100
car4_y = -280

car5_x = TRAFFIC_EDGE + 1800
car5_y = -400

car_speed = 4
#########################
# =========================
# RIVER + MOVING LOGS
# =========================
RIVER_EDGE = 2000

RIVER_Y1 = -820
RIVER_Y2 = -560

RIVER_LANE1_Y = -620
RIVER_LANE2_Y = -740

LOG_LENGTH_Y = 70
LOG_HEIGHT = 12

river_logs_1 = [
    {"x": -700, "width": 140, "speed": 1.2, "direction": 1},
    {"x": -150, "width": 120, "speed": 1.2, "direction": 1},
    {"x": 450, "width": 160, "speed": 1.2, "direction": 1},
]

river_logs_2 = [
    {"x": -500, "width": 150, "speed": 1.0, "direction": -1},
    {"x": 80,   "width": 130, "speed": 1.0, "direction": -1},
    {"x": 700,  "width": 170, "speed": 1.0, "direction": -1},
]
########################################
def draw_text(x, y, text, font=GLUT_BITMAP_HELVETICA_18):
    glColor3f(1,1,1)
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    
    # Set up an orthographic projection that matches window coordinates
    gluOrtho2D(0, 1000, 0, 800)  # left, right, bottom, top

    
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    
    # Draw text at (x, y) in screen coordinates
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(font, ord(ch))
    
    # Restore original projection and modelview matrices
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

def draw_car():
    # main yellow body
    glPushMatrix()
    glTranslatef(0, 0, 42)
    glColor3f(0.95, 0.78, 0.18)
    glScalef(12.0, 4.4, 1.8)
    glutSolidCube(25)
    glPopMatrix()

    # front hood
    glPushMatrix()
    glTranslatef(117, 0, 48)
    glColor3f(0.98, 0.82, 0.22)
    glScalef(4.2, 3.6, 1.2)
    glutSolidCube(20)
    glPopMatrix()

    # upper white cabin
    glPushMatrix()
    glTranslatef(-15, 0, 88)
    glColor3f(0.96, 0.96, 0.96)
    glScalef(6.9, 3.2, 2.0)
    glutSolidCube(20)
    glPopMatrix()

    # front bumper / grill
    glPushMatrix()
    glTranslatef(150, 0, 34)
    glColor3f(0.25, 0.15, 0.1)
    glScalef(0.35, 3.0, 0.45)
    glutSolidCube(20)
    glPopMatrix()

    # wheels
    glPushMatrix()
    glTranslatef(-82, -38, 12)
    glColor3f(0, 0, 0)
    glScalef(1.2, 0.8, 0.8)
    glutSolidCube(20)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(82, -38, 12)
    glColor3f(0, 0, 0)
    glScalef(1.2, 0.8, 0.8)
    glutSolidCube(20)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(-82, 38, 12)
    glColor3f(0, 0, 0)
    glScalef(1.2, 0.8, 0.8)
    glutSolidCube(20)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(82, 38, 12)
    glColor3f(0, 0, 0)
    glScalef(1.2, 0.8, 0.8)
    glutSolidCube(20)
    glPopMatrix()

    # =========================
    # WINDOWS USING QUADS
    # =========================

 # left side window (less wide)
    glColor3f(0.08, 0.08, 0.08)
    glBegin(GL_QUADS)
    glVertex3f(-70, -41, 70)
    glVertex3f(35, -41, 70)
    glVertex3f(35, -41, 102)
    glVertex3f(-70, -41, 102)
    glEnd()

    # right side window (less wide)
    glBegin(GL_QUADS)
    glVertex3f(-70, 41, 70)
    glVertex3f(35, 41, 70)
    glVertex3f(35, 41, 102)
    glVertex3f(-70, 41, 102)
    glEnd()

    # front windshield (a bit bigger)
    glBegin(GL_QUADS)
    glVertex3f(57, -34, 66)
    glVertex3f(57, 34, 66)
    glVertex3f(57, 34, 108)
    glVertex3f(57, -34, 108)
    glEnd()

    # back window (a bit bigger)
    glBegin(GL_QUADS)
    glVertex3f(-92, -34, 66)
    glVertex3f(-92, 34, 66)
    glVertex3f(-92, 34, 104)
    glVertex3f(-92, -34, 104)
    glEnd()
def draw_roads():
    ROAD_EDGE = 2000
    SNOW_TOP = 700
    SNOW_BOTTOM = -900

    lane_half = 45
    road_margin = 20

    # road bounds based on current car lanes
    top_road_min = min(car1_y, car2_y) - lane_half - road_margin
    top_road_max = max(car1_y, car2_y) + lane_half + road_margin

    bottom_road_min = min(car3_y, car4_y, car5_y) - lane_half - road_margin
    bottom_road_max = max(car3_y, car4_y, car5_y) + lane_half + road_margin

    # =========================
    # FULL SNOW GROUND FIRST
    # =========================
    glColor3f(0.90, 0.93, 0.97)
    glBegin(GL_QUADS)
    glVertex3f(-ROAD_EDGE, SNOW_BOTTOM, 0)
    glVertex3f(ROAD_EDGE, SNOW_BOTTOM, 0)
    glVertex3f(ROAD_EDGE, SNOW_TOP, 0)
    glVertex3f(-ROAD_EDGE, SNOW_TOP, 0)
    glEnd()

    # =========================
    # TOP ROAD : 2 lanes only
    # =========================
    glColor3f(0.26, 0.29, 0.35)
    glBegin(GL_QUADS)
    glVertex3f(-ROAD_EDGE, top_road_min, 1)
    glVertex3f(ROAD_EDGE, top_road_min, 1)
    glVertex3f(ROAD_EDGE, top_road_max, 1)
    glVertex3f(-ROAD_EDGE, top_road_max, 1)
    glEnd()

    # top road borders
    glColor3f(0.95, 0.95, 0.95)
    glBegin(GL_QUADS)
    glVertex3f(-ROAD_EDGE, top_road_min, 2)
    glVertex3f(ROAD_EDGE, top_road_min, 2)
    glVertex3f(ROAD_EDGE, top_road_min + 5, 2)
    glVertex3f(-ROAD_EDGE, top_road_min + 5, 2)
    glEnd()

    glBegin(GL_QUADS)
    glVertex3f(-ROAD_EDGE, top_road_max - 5, 2)
    glVertex3f(ROAD_EDGE, top_road_max - 5, 2)
    glVertex3f(ROAD_EDGE, top_road_max, 2)
    glVertex3f(-ROAD_EDGE, top_road_max, 2)
    glEnd()

    # divider between the 2 lanes
    top_divider_y = (car1_y + car2_y) / 2
    glColor3f(0.95, 0.95, 0.95)
    for x in range(-2000, 2100, 180):
        glBegin(GL_QUADS)
        glVertex3f(x, top_divider_y - 4, 2)
        glVertex3f(x + 90, top_divider_y - 4, 2)
        glVertex3f(x + 90, top_divider_y + 4, 2)
        glVertex3f(x, top_divider_y + 4, 2)
        glEnd()

    # =========================
    # BOTTOM ROAD : 3 lanes only
    # =========================
    glColor3f(0.26, 0.29, 0.35)
    glBegin(GL_QUADS)
    glVertex3f(-ROAD_EDGE, bottom_road_min, 1)
    glVertex3f(ROAD_EDGE, bottom_road_min, 1)
    glVertex3f(ROAD_EDGE, bottom_road_max, 1)
    glVertex3f(-ROAD_EDGE, bottom_road_max, 1)
    glEnd()

    # bottom road borders
    glColor3f(0.95, 0.95, 0.95)
    glBegin(GL_QUADS)
    glVertex3f(-ROAD_EDGE, bottom_road_min, 2)
    glVertex3f(ROAD_EDGE, bottom_road_min, 2)
    glVertex3f(ROAD_EDGE, bottom_road_min + 5, 2)
    glVertex3f(-ROAD_EDGE, bottom_road_min + 5, 2)
    glEnd()

    glBegin(GL_QUADS)
    glVertex3f(-ROAD_EDGE, bottom_road_max - 5, 2)
    glVertex3f(ROAD_EDGE, bottom_road_max - 5, 2)
    glVertex3f(ROAD_EDGE, bottom_road_max, 2)
    glVertex3f(-ROAD_EDGE, bottom_road_max, 2)
    glEnd()

    # dividers between the 3 lanes
    lower_lanes = sorted([car3_y, car4_y, car5_y])
    divider1_y = (lower_lanes[0] + lower_lanes[1]) / 2
    divider2_y = (lower_lanes[1] + lower_lanes[2]) / 2

    glColor3f(0.95, 0.95, 0.95)
    for x in range(-2000, 2100, 180):
        glBegin(GL_QUADS)
        glVertex3f(x, divider1_y - 4, 2)
        glVertex3f(x + 90, divider1_y - 4, 2)
        glVertex3f(x + 90, divider1_y + 4, 2)
        glVertex3f(x, divider1_y + 4, 2)
        glEnd()

        glBegin(GL_QUADS)
        glVertex3f(x, divider2_y - 4, 2)
        glVertex3f(x + 90, divider2_y - 4, 2)
        glVertex3f(x + 90, divider2_y + 4, 2)
        glVertex3f(x, divider2_y + 4, 2)
        glEnd()
def draw_log_block(x_center, y_center, width_x, length_y, height_z):
    x1 = x_center - width_x / 2
    x2 = x_center + width_x / 2
    y1 = y_center - length_y / 2
    y2 = y_center + length_y / 2
    z1 = 0
    z2 = height_z

    glColor3f(0.72, 0.58, 0.34)

    glBegin(GL_QUADS)
    # top
    glVertex3f(x1, y1, z2)
    glVertex3f(x2, y1, z2)
    glVertex3f(x2, y2, z2)
    glVertex3f(x1, y2, z2)

    # front
    glVertex3f(x1, y1, z1)
    glVertex3f(x2, y1, z1)
    glVertex3f(x2, y1, z2)
    glVertex3f(x1, y1, z2)

    # back
    glVertex3f(x1, y2, z1)
    glVertex3f(x2, y2, z1)
    glVertex3f(x2, y2, z2)
    glVertex3f(x1, y2, z2)

    # left
    glVertex3f(x1, y1, z1)
    glVertex3f(x1, y2, z1)
    glVertex3f(x1, y2, z2)
    glVertex3f(x1, y1, z2)

    # right
    glVertex3f(x2, y1, z1)
    glVertex3f(x2, y2, z1)
    glVertex3f(x2, y2, z2)
    glVertex3f(x2, y1, z2)
    glEnd()


def draw_river():
    # river water
    glColor3f(0.20, 0.50, 0.90)
    glBegin(GL_QUADS)
    glVertex3f(-RIVER_EDGE, RIVER_Y1, 0.5)
    glVertex3f(RIVER_EDGE, RIVER_Y1, 0.5)
    glVertex3f(RIVER_EDGE, RIVER_Y2, 0.5)
    glVertex3f(-RIVER_EDGE, RIVER_Y2, 0.5)
    glEnd()

    # river borders
    glColor3f(0.90, 0.93, 0.97)
    glBegin(GL_QUADS)
    glVertex3f(-RIVER_EDGE, RIVER_Y1, 1)
    glVertex3f(RIVER_EDGE, RIVER_Y1, 1)
    glVertex3f(RIVER_EDGE, RIVER_Y1 + 6, 1)
    glVertex3f(-RIVER_EDGE, RIVER_Y1 + 6, 1)
    glEnd()

    glBegin(GL_QUADS)
    glVertex3f(-RIVER_EDGE, RIVER_Y2 - 6, 1)
    glVertex3f(RIVER_EDGE, RIVER_Y2 - 6, 1)
    glVertex3f(RIVER_EDGE, RIVER_Y2, 1)
    glVertex3f(-RIVER_EDGE, RIVER_Y2, 1)
    glEnd()

    # first log lane
    for log in river_logs_1:
        draw_log_block(
            x_center=log["x"],
            y_center=RIVER_LANE1_Y,
            width_x=log["width"],
            length_y=LOG_LENGTH_Y,
            height_z=LOG_HEIGHT
        )

    # second log lane
    for log in river_logs_2:
        draw_log_block(
            x_center=log["x"],
            y_center=RIVER_LANE2_Y,
            width_x=log["width"],
            length_y=LOG_LENGTH_Y,
            height_z=LOG_HEIGHT
        )


def update_log_group(log_group):
    for log in log_group:
        log["x"] += log["speed"] * log["direction"]

        half_width = log["width"] / 2

        if log["direction"] == 1 and log["x"] - half_width > RIVER_EDGE:
            log["x"] = -RIVER_EDGE - half_width

        if log["direction"] == -1 and log["x"] + half_width < -RIVER_EDGE:
            log["x"] = RIVER_EDGE + half_width


def update_river_logs():
    update_log_group(river_logs_1)
    update_log_group(river_logs_2)
def keyboardListener(key, x, y):
    """
    Handles keyboard inputs for player movement, gun rotation, camera updates, and cheat mode toggles.
    """


def specialKeyListener(key, x, y):
    """
    Handles special key inputs (arrow keys) for adjusting the camera angle and height.
    """
    global camera_pos
    x, y, z = camera_pos
   

    # moving camera left (LEFT arrow key)
    if key == GLUT_KEY_LEFT:
        x -= 10  # Small angle decrement for smooth movement

    # moving camera right (RIGHT arrow key)
    if key == GLUT_KEY_RIGHT:
        x += 10  # Small angle increment for smooth movement

    camera_pos = (x, y, z)


def mouseListener(button, state, x, y):
    """
    Handles mouse inputs for firing bullets (left click) and toggling camera mode (right click).
    """
     

def setupCamera():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(fovY, 1.25, 0.1, 2000)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    x, y, z = camera_pos
    tx, ty, tz = camera_target

    gluLookAt(x, y, z,
              tx, ty, tz,
              0, 0, 1)

def idle():
    global car1_x, car2_x, car3_x, car4_x, car5_x

    car1_x -= car_speed
    car2_x -= car_speed
    car3_x -= car_speed
    car4_x -= car_speed
    car5_x -= car_speed

    # reset only after the WHOLE car is fully outside the left side
    if car1_x < -TRAFFIC_EDGE:
        car1_x = TRAFFIC_EDGE

    if car2_x < -TRAFFIC_EDGE:
        car2_x = TRAFFIC_EDGE + 700

    if car3_x < -TRAFFIC_EDGE:
        car3_x = TRAFFIC_EDGE + 350

    if car4_x < -TRAFFIC_EDGE:
        car4_x = TRAFFIC_EDGE + 1100

    if car5_x < -TRAFFIC_EDGE:
        car5_x = TRAFFIC_EDGE + 1800
    
    #########
    update_river_logs()
    glutPostRedisplay()


def showScreen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glViewport(0, 0, 1000, 800)

    setupCamera()

    # draw roads first
    draw_roads()
    ###
    draw_river()

    # 2-lane road cars
    glPushMatrix()
    glTranslatef(car1_x, car1_y, 0)
    draw_car()
    glPopMatrix()

    glPushMatrix()
    glTranslatef(car2_x, car2_y, 0)
    draw_car()
    glPopMatrix()

    # 3-lane road cars
    glPushMatrix()
    glTranslatef(car3_x, car3_y, 0)
    draw_car()
    glPopMatrix()

    glPushMatrix()
    glTranslatef(car4_x, car4_y, 0)
    draw_car()
    glPopMatrix()

    glPushMatrix()
    glTranslatef(car5_x, car5_y, 0)
    draw_car()
    glPopMatrix()

    glutSwapBuffers()
# Main function to set up OpenGL window and loop
def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)  # Double buffering, RGB color, depth test
    glutInitWindowSize(1000, 800)  # Window size
    glutInitWindowPosition(0, 0)  # Window position
    wind = glutCreateWindow(b"3D OpenGL Intro")  # Create the window

    glutDisplayFunc(showScreen)  # Register display function
    glutKeyboardFunc(keyboardListener)  # Register keyboard listener
    glutSpecialFunc(specialKeyListener)
    glutMouseFunc(mouseListener)
    glutIdleFunc(idle)  # Register the idle function to move the bullet automatically

    glutMainLoop()  # Enter the GLUT main loop

if __name__ == "__main__":
    main()