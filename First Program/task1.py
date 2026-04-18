

from OpenGL.GL import *     # Core OpenGL functions (drawing, colors, etc.)
from OpenGL.GLUT import *   # GLUT library (window creation, display, loop)
from OpenGL.GLU import *    # OpenGL Utility Library (projection utilities)
                            # Press Downward key for changing background dark to white and upward for oppossite
import random


raindrops = 220
wind = 0
maxwind = 2.2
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
        y2.append(start_y-12)

def background():  
    glColor(0.59,0.39,0.0)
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
    
    



def door_knob(): #No need for a sep func.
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
def update(value): #makes the rain dropping animation
    for i in range(raindrops):
        y1[i]-=5
        y2[i]-=5

        x1[i]+=wind
        x2[i]= x1[i] + wind *3   # so that x2 bends more which looks natural

        if y1[i]<0:
            y1[i]=500
            y2[i]= y1[i]-12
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
    

def tilt_right_left(key,x,y): # also changed rgb of background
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
    glutTimerFunc(0,update,0)#####################wrong
    glutSpecialFunc(tilt_right_left)

    glutMainLoop()                           # Start the main event-processing loop

   


# ===== Run the program =====
if __name__ == "__main__":
    main()

