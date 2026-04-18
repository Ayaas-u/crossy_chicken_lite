#Task1
from OpenGL.GL import *     # Core OpenGL functions (drawing, colors, etc.)
from OpenGL.GLUT import *   # GLUT library (window creation, display, loop)
from OpenGL.GLU import *    # OpenGL Utility Library (projection utilities)
                            # Press Downward key for changing background dark to white and upward for oppossite
import random


raindrops = 220
wind = 0
maxwind = 1.5
r,g,b = 0.0,0.0,0.0
x1=[]
y1=[]
x2=[]
y2=[]

def ini_Rain():
    for i in range(raindrops):

        start_x = random.randint(0,500)
        start_y = random.randint(0,500)

        x1.append(start_x)
        y1.append(start_y)
        x2.append(start_x)
        y2.append(start_y-15)

def background():
    glColor(0.59,0.29,0.0)
    glPointSize(270)
    glBegin(GL_POINTS)
    glVertex2f(125,90)
    glVertex2f(375,90)
    glEnd()

# ===== Function to draw a single point =====
def draw_points():
    
    glPointSize(300)
    glColor3f(r,g,b)       #back ground sky part
    glBegin(GL_POINTS)
    glVertex2f(125,375)
    glVertex2f(375,375)
    glEnd()
    
    glColor3f(0.25, 0.45, 0.25)   #rectangle part of house
    glPointSize(100)         
    glBegin(GL_POINTS)      
    glVertex2f(200,200)        
    glVertex2f(300,200)
    glEnd()                 
    glColor3f(0.1, 0.35, 0.15)    #Window part
    glPointSize(35) 

    glBegin(GL_POINTS) 
    glVertex2f(210,220)
    glVertex2f(285,220)
    glEnd()


    glColor3f(0,0,0)    #DOOR
    glBegin(GL_POINTS)
    glVertex2f(250,167)
    glVertex2f(250,185)
    glEnd()
    
    



def door_knob():
    glPointSize(10) 
    glColor3f(0.1, 0.35, 0.15)
    glBegin(GL_POINTS)
    glVertex2f(262,180)
    glEnd()


def draw_rain():
    glLineWidth(3)
    glColor3f(0.68, 0.85, 0.90)
    glBegin(GL_LINES)
    for i in range(raindrops):
        glVertex2f(x1[i],y1[i])
        glVertex2f(x2[i],y2[i])
    glEnd()
def update(value):
    for i in range(raindrops):
        y1[i]-=5
        y2[i]-=5

        x1[i]+=wind
        x2[i]+=wind

        if y1[i]<0:
            y1[i]=500
            y2[i]= y1[i]-9
            x1[i]=random.randint(0,500)
            x2[i]=x1[i]
        if x1[i]<0:
            x1[i]=500
            x2[i]=500
        elif x1[i]>500:
            x1[i]=0
            x2[i]=0




        
           
    glutPostRedisplay()
    glutTimerFunc(9, update, 0)  
    

def tilt_right_left(key,x,y):
    global wind,r,g,b

    if key==  GLUT_KEY_RIGHT:
        wind+=0.1
        if wind>maxwind:
            wind = maxwind
    elif key== GLUT_KEY_LEFT:
        wind-=0.1
        if wind< -maxwind:
            wind = -maxwind
    if key == GLUT_KEY_DOWN:
        r +=0.05
        g += 0.05
        b +=0.05
        if r>1.0:
            r = 1.0
            g = 1.0
            b = 1.0
    elif key == GLUT_KEY_UP:
        r -=0.05
        g -= 0.05
        b -=0.05
        if r<0.0:
            r = 0.0
            g = 0.0
            b = 0.0

            
    
def draw_lines():
    glColor3f(0.4, 0.5, 0.2)
    glLineWidth(8)       
    
    
    glBegin(GL_LINES)                         
    glVertex2f(193,220)    
    glVertex2f(228,220)

    glVertex2f(230,220)
    glVertex2f(230,220)

    glVertex2f(210,203)    
    glVertex2f(210,238)

    glVertex2f(268,220)    
    glVertex2f(303,220)

    glVertex2f(285,203)    
    glVertex2f(285,238)
    glEnd()                    
def draw_triangles():
    # Triangle
    glBegin(GL_TRIANGLES)
    glColor3f(0.1, 0.35, 0.15)
    glVertex2d(125,250)
    glVertex2d(250,320)
    glVertex2d(375,250)
    glEnd()

# ===== Set up 2D coordinate system =====
def setup_projection():
    glViewport(0, 0, 500, 500)     # Define the portion of the window to render to
    glMatrixMode(GL_PROJECTION)    # Switch to the projection matrix
    glLoadIdentity()               # Reset the projection matrix
    glOrtho(0.0, 500, 0.0, 500, 0.0, 1.0)  # Define a 2D orthographic projection
    glMatrixMode(GL_MODELVIEW)     # Switch back to the modelview matrix


# ===== Display callback =====
def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)  # Clear screen and depth buffer
    glLoadIdentity()                                    # Reset transformations
    setup_projection()                                  # Set up coordinate system
    glColor3f(1.0, 0.5, 0.5)                            # Set color (R, G, B) → Yellow
    background()
    draw_points() 
    draw_triangles()
    draw_lines() 
    door_knob() 
    draw_rain()                             
    glutSwapBuffers()                                   #



# ===== Main entry point =====
def main():
    glutInit()                               # Initialize GLUT
    glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE | GLUT_DEPTH)
          # Set display mode: RGBA color
    glutInitWindowSize(500, 500)             # Set window size (width, height)
    glutInitWindowPosition(0, 0)             # Set window position (top-left corner)
    glutCreateWindow(b"OpenGL 2D Point")     # Create window with a title
    ini_Rain()

    glutDisplayFunc(display)                 # Register display callback
    glutTimerFunc(0,update,0)
    glutSpecialFunc(tilt_right_left)

    glutMainLoop()                           # Start the main event-processing loop

   


# ===== Run the program =====
if __name__ == "__main__":
    main()

#######################################
# Task 2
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
blink = False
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
        if blink and blink_state:
            glColor3f(0,0,0)
        else:
            glColor3f(i["r"],i["g"],i["b"])

        glVertex2f(i["x"],i["y"])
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
    glutPostRedisplay()

def mouse_listener(button, state, x, y):
    global blink,balls  # if we wanna update global val we need to declare them first like this
    
    if not freeze:
        if button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN :
            x,y = convert_coordinate(x,y)
            dx = random.choice([-1,1])
            dy = random.choice([-1,1])
            r = random.random()
            g = random.random()
            b = random.random()

            new_ball = {    # every time we press left click,new ball created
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
    glOrtho(0,500,0,500,-1,1)
    glMatrixMode(GL_MODELVIEW)


# ===== Display & Animation =====
def display():
    """Main display callback for rendering each frame."""
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    setup_projection()
    
    draw_ball()
    glutSwapBuffers()

def animate(value):
    
    global balls,blink_state,blink_timer
    if not freeze:
        for i in balls:
            i["x"] += i["dx"]* ball_speed
            i["y"] += i["dy"]* ball_speed

            if i["x"] >500 or i["x"]<0:
                i["dx"] = -i["dx"]
            if i["y"] >500 or i["y"]<0:
                i["dy"] = -i["dy"]
        if blink:
            blink_timer +=7 # animate runs every 7 ms but blinking happends only when timer>=500;manual way to adjust blinking speed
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
