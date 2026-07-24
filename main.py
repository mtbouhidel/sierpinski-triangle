import pygame as pg
import sys, random, math


HEIGHT = 600 
WIDTH = math.floor(HEIGHT * 2 / math.sqrt(3)) # derived from height (so the triangle_heads fits the window)
LIMIT = 5e5 # points limit

# display
pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("sierpinski triangle")

# clock
clock = pg.time.Clock() 

# triangle_heads
triangle_size = HEIGHT * (2/3) * 0.9 # derived from height to fit the window
triangle_center = [WIDTH / 2, HEIGHT / 2 + triangle_size / 4 ] # the "+triangle_size/4" makes the traingle fit the window)
triangle_heads = [(triangle_center[0] + math.cos(math.tau/3 * i + math.pi/2) * triangle_size, 
             triangle_center[1] - math.sin(math.tau/3 * i + math.pi/2) * triangle_size) 
             for i in range(0, 3)] 

def main():
    draw_triangle()
    point = triangle_heads[0] # starting point
    count = 0 # points counter

    while True: 
        for event in pg.event.get():
            # checking for quit event
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()
        
        if (count < LIMIT):
            # drawing a new point using the previous point and random head (midpoint)
            random_head = random.choice(triangle_heads)
            point = [(p + h)/2 for p, h in zip(point, random_head)]
            pg.draw.rect(screen, "green", (*point, 1, 1))
            count = count + 1
        elif (count == LIMIT):
            print("stopped")
            count = count + 1

        pg.display.flip() 
        clock.tick()


def draw_triangle():
    """ draw the triangle_heads's heads (3 points) """
    for head in triangle_heads:
        pg.draw.rect(screen, "green", (*head, 1, 1))


if __name__ == "__main__":
    main()
