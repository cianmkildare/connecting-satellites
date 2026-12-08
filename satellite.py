








import pgzrun
from random import randint
from time import time

WIDTH = 500
HEIGHT = 500
TITLE = "Connecting Satellites"

satellites = []
lines = []

start_time = 0
end_time = 0
total_time = 0
number_of_satellites = 10
next_satellite = 0


def place_satellite():
    global start_time
    for i in range (10):
        sat = Actor ("satellite")
        sat.pos = randint(40,(WIDTH-40)),randint(40,(HEIGHT-40))

        satellites.append(sat)

    start_time = time()

def draw():
    global total_time,satellites
    screen.blit("backround",(0,0))
    number = 1
    for i in satellites:
        screen.draw.text(str(number),(i.pos[0]+20,i.pos[1]+20))
        i.draw()
        number = number + 1

    for line in lines:
        screen.draw.line(line[0],line[1],(255,255,255))
    if next_satellite < number_of_satellites:
        total_time = time()-start_time
        screen.draw.text(str(round(total_time,2)),(400,400),fontsize = 20)
    else:
        screen.draw.text(str(round(total_time,2)),(400,400),fontsize = 20)



def on_mouse_down(pos):
    global next_satellite,lines
    if next_satellite < 10:
        if satellites [next_satellite].collidepoint(pos):
            if next_satellite:
                lines.append((satellites[next_satellite-1].pos,satellites[next_satellite].pos))
            next_satellite = next_satellite + 1
        else:
            lines = []
            next_satellite = 0
        

            
    





place_satellite()



        

















pgzrun.go()
