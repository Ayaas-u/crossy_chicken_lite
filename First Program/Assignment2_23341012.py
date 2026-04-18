from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import time

# ===== Global var
W_WIDTH, W_HEIGHT = 400, 600
catcher_x = 0  
catcher_y = -260
diamond_x = random.randint(-180, 180)
diamond_y = 250
diamond_speed = 200
score = 0
game_over = False
paused = False
cheat_on = False
last_time = time.time()

# for bright random color
diamond_color = [0.5 + random.random() , 0.5 + random.random(), 0.5 + random.random()]


 #mdl algo start

def draw_pixel(x, y):
    glBegin(GL_POINTS)
    glVertex2f(x, y)
    glEnd()

def get_zone(x1, y1, x2, y2):
    dx= x2 - x1
    dy = y2 - y1
    if abs(dx) >= abs(dy):
        if dx >= 0 and dy >= 0:
            return 0
        if dx <= 0 and dy >= 0:
            return 3
        if dx <= 0 and dy <= 0:
            return 4
        return 7 # so dx>0 , dy<0
    else:
        if dx >= 0 and dy >= 0:
            return 1
        if dx >= 0 and dy <= 0:
            return 6
        if dx <= 0 and dy <= 0:
            return 5
        return 2 # so dy> 0 , dx <0

def convert_to_zone_zero(x, y, zone):
    if zone == 0:
        return x, y
    if zone == 1:
        return y, x
    if zone == 2:
        return y, -x
    if zone == 3:
        return -x, y
    if zone == 4:
        return -x, -y
    if zone == 5:
        return -y, -x
    if zone == 6:
        return -y, x
    if zone == 7:
        return x, -y

def convert_from_zone_zero(x, y, zone):
    if zone == 0:
        return x, y
    if zone == 1:
        return y, x
    if zone == 2:
        return -y, x
    if zone == 3:
        return -x, y
    if zone == 4:
        return -x, -y
    if zone == 5:
        return -y, -x
    if zone == 6:
        return y, -x
    if zone == 7:
        return x, -y

def draw_line(x1, y1, x2, y2): # only this func used to draw lines using mdl
    zone = get_zone(x1, y1, x2, y2)
    x1_0, y1_0 = convert_to_zone_zero(x1, y1, zone)
    x2_0, y2_0 = convert_to_zone_zero(x2, y2, zone)
    dx= x2_0 - x1_0
    dy =  y2_0 - y1_0
    d = 2*dy-dx
    increment_NE = 2*(dy-dx)
    increment_E = 2*dy
    y = y1_0
    x= int(x1_0)
    while x<=  x2_0:
        converted_x, converted_y = convert_from_zone_zero(x, y, zone)
        draw_pixel(converted_x, converted_y)
        if d > 0:
            d += increment_NE
            y += 1
        else:
            d += increment_E
        x+=1

# ===== Rendering Functions =====

def draw_diamond(x, y):
    glColor3f(diamond_color[0], diamond_color[1], diamond_color[2])
    draw_line(x, y+16, x+11, y) #upper right 
    draw_line(x+11, y, x, y-16) # bottom right
    draw_line(x, y-16, x-11, y) #bottom left

    draw_line(x-11, y, x, y+16) #upper left

def draw_catcher():
    if game_over:
        glColor3f(1, 0, 0) # red if game over
    else: 
        glColor3f(1, 1, 1)         # White 

    draw_line(catcher_x- 30, catcher_y, catcher_x + 30, catcher_y) #bottom
    draw_line(catcher_x- 40, catcher_y + 18, catcher_x + 40, catcher_y + 18) #upper
    draw_line(catcher_x - 30, catcher_y, catcher_x - 40, catcher_y + 18) #left
    draw_line(catcher_x + 30, catcher_y, catcher_x + 40, catcher_y + 18)   #right
  
def draw_ui():
    glColor3f(0.0, 0.9, 0.8) # restart button
    draw_line(-180, 270, -150, 270)
    draw_line(-180, 270, -170, 280) 
    draw_line(-180,270, -170, 260)

    glColor3f(1.0, 0.7, 0.0) # Pause button
    if paused:
        draw_line(-10, 280, -10, 260)
        draw_line(-10, 280, 10, 270)
        draw_line(-10, 260, 10, 270)

    else:
        draw_line(-5, 280, -5, 260) 
        draw_line(5, 280, 5, 260)
    glColor3f(1.0, 0.0, 0.0) # exit button
    draw_line(150, 280, 180, 260)

    draw_line(150, 260, 180, 280)

# ===== Inputs
def keyboard_listener(key, x, y):
    global cheat_on
    if key == b'c' or key == b'C': 
        cheat_on = not cheat_on
        print(f"Cheat Mode: {cheat_on}")
    glutPostRedisplay()

def special_key_listener(key,x, y): 
    global catcher_x
    if not game_over and not paused:
        i = 12
        if key == GLUT_KEY_LEFT and catcher_x>-150:
                catcher_x-= i
        elif key== GLUT_KEY_RIGHT and catcher_x<150:
            catcher_x+=i


def mouse_listener(button, state, x, y):
    global paused, score, diamond_speed,game_over , diamond_y, catcher_x, diamond_color
    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        m_x, m_y = x - 200, 300 - y # mapping and +10 for easy click 
        if -190 < m_x < -140 and 250 <m_y < 290: # Restart
            print("starting Over")
            game_over, paused, score,diamond_speed,diamond_y = False, False, 0, 200, 250
            diamond_color = [0.5 + (random.random() * 0.5), 0.5 + (random.random() * 0.5), 0.5 + (random.random() * 0.5)]
        elif -20 < m_x < 20 and 250 <m_y < 290: # Pause
            paused = not paused
        elif 140 < m_x < 190 and 250 < m_y < 290: # Exit
            print(f"Goodbye! Final Score: {score}")
            glutLeaveMainLoop()

# ===== Main Logic =====

def animate():
    global diamond_x,diamond_y,diamond_speed,game_over,last_time,score,diamond_color,catcher_x
    current_time = time.time() # time func part of pyhtons time module
    del_t = current_time - last_time
    last_time = current_time

    if not game_over and not paused:
        move_speed =400  #ctcher speed
        if cheat_on:
            if catcher_x > diamond_x:
                catcher_x -= move_speed * del_t

            if catcher_x < diamond_x:
                catcher_x += move_speed * del_t

            if catcher_x>160:
                catcher_x = 160
            elif catcher_x <-160:
                catcher_x = -160
            

        diamond_y = diamond_y-diamond_speed * del_t
        diamond_speed += 5 * del_t #game speedin up
        
        # diamond , catcher collision
        if diamond_y - 16 < catcher_y + 18 and diamond_y + 16 > catcher_y:
            if diamond_x + 11 > catcher_x - 40 and diamond_x - 11 < catcher_x + 40: #inside catcher
                score += 1
                print(f"Score: {score}")
                diamond_y, diamond_x = 250, random.randint(-180, 180)
                diamond_color = [0.5 + random.random() , 0.5 + random.random(), 0.5 + random.random()]# bright
        # Check if missed
        if diamond_y <=-300:
            game_over = True
            print(f"Game Over. score: {score}")
    glutPostRedisplay()

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glOrtho(-200, 200, -300, 300, 0, 1)
    draw_ui()
    if not game_over:
        draw_diamond(diamond_x, diamond_y) # values set from animate
    draw_catcher()
    glutSwapBuffers()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE)
    glutInitWindowSize(W_WIDTH, W_HEIGHT)
    glutCreateWindow(b"Catch Diamonds!")
    glutDisplayFunc(display)
    glutIdleFunc(animate)
    glutKeyboardFunc(keyboard_listener)
    glutSpecialFunc(special_key_listener)
    glutMouseFunc(mouse_listener)
    glutMainLoop()

if __name__ == "__main__":
    main()