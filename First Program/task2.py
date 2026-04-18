#Task 2
from OpenGL.GL import *      # Core OpenGL functions
from OpenGL.GLUT import *    # GLUT library for window and input handling
from OpenGL.GLU import *     # OpenGL Utility library
import math
import random

# ===== Global Variables =====
WINDOW_WIDTH, WINDOW_HEIGHT = 500, 500
ball_speed = 2           # Ball movement speed
max_speed = 10
balls =[]
freeze = False
blink = False # toggled by r8 click of moouse
blink_state = False
blink_timer = 0




# ===== Coordinate Conversion =====
def convert_coordinate(x, y):
    """
    Converts mouse (screen) coordinates to OpenGL (Cartesian) coordinates.
    Top-left of the window is (0,0) in screen space,
    but OpenGL center is (0,0).
    """
    a = x 
    b = WINDOW_HEIGHT - y
    return a, b

#draw
def draw_ball():
    glPointSize(8)
    glBegin(GL_POINTS)

    for i in balls:
        if blink and blink_state: # blinks 
            glColor3f(0,0,0)
        else:
            glColor3f(i["r"],i["g"],i["b"])

        glVertex2f(i["x"],i["y"]) # draws the ball
    glEnd()

# ===== Keyboard & Mouse Interaction =====
def keyboard_listener(key, x, y):
    """Handles normal keyboard inputs."""
    global freeze
    if key == b' ':
        freeze = not freeze
        
def special_key_listener(key, x, y):
    """Handles special keys (arrows, F-keys, etc.)."""
    global ball_speed
    if key == GLUT_KEY_UP:
        ball_speed *= 2
        print("Speed increased")
    elif key == GLUT_KEY_DOWN:
        ball_speed /= 2
        print("Speed decreased")
    

def mouse_listener(button, state, x, y):  #balls created here
    global blink,balls  # if we wanna update global val we need to declare them first like this
    
    if not freeze:
        if button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN :
            x,y = convert_coordinate(x,y)
            dx = random.choice([-1,1])  # direction
            dy = random.choice([-1,1])
            r = random.random()
            g = random.random()
            b = random.random()

            new_ball = {    # every time we press right click,new ball created
                "x": x,
                "y": y,
                "dx": dx,
                "dy": dy,
                "r": r,
                "g": g,
                "b": b
            }

            balls.append(new_ball)


        if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
            blink = not blink #blink only changes when we press the left key


# ===== Projection Setup =====
def setup_projection():
    """Defines a 2D orthographic coordinate system."""
    glViewport(0, 0, WINDOW_WIDTH, WINDOW_HEIGHT)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0,500,0,500,0,1)
    glMatrixMode(GL_MODELVIEW)


# ===== Display & Animation =====
def display():
    """Main display callback for rendering each frame."""
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    setup_projection()
    
    draw_ball()
    glutSwapBuffers()

def animate(value): #movement of the balls
    
    global balls,blink_state,blink_timer
    if not freeze:
        for i in balls:
            i["x"] += i["dx"]* ball_speed
            i["y"] += i["dy"]* ball_speed

            if i["x"] >=500 or i["x"]<=0:
                i["dx"] = -i["dx"]
            if i["y"] >=500 or i["y"]<=0:
                i["dy"] = -i["dy"]
        if blink:
            blink_timer +=7 # animate runs every 7 ms but blinking happens only when timer>=500;manual way to adjust blinking speed
            if blink_timer>=500: # bcz if we run animate every 500 ms then screens kinda glitchy and unclear
                blink_timer = 0
                blink_state = not blink_state  
         
    glutPostRedisplay()
    glutTimerFunc(7, animate, 0)
        


# ===== Main Function =====
def main():
    glutInit()
    glutInitDisplayMode(GLUT_RGBA)
    glutInitWindowSize(WINDOW_WIDTH, WINDOW_HEIGHT)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"OpenGL Interactive Animation")

    # Register callback functions
    glutDisplayFunc(display)
    glutTimerFunc(7, animate, 0)
    glutKeyboardFunc(keyboard_listener)
    glutSpecialFunc(special_key_listener)
    glutMouseFunc(mouse_listener)

    glutMainLoop()


# ===== Entry Point =====
if __name__ == "__main__":
    main()
