from manim import *
import random
import math

config.frame_width = 16
config.frame_height = 9
config.pixel_width = 3840
config.pixel_height = 2160

config.background_color = "#0D0F14"

def returnValue(color):
    return int(color)

def getNeighbors(group, index, itemsPerRow):
    rows = itemsPerRow
    try:
        sum = returnValue(group[index].get_fill_opacity()) * 8 + returnValue(group[index + 1].get_fill_opacity()) * 4 + returnValue(group[index + rows].get_fill_opacity()) * 2 + returnValue(group[index + rows + 1].get_fill_opacity()) * 1 
        return sum
    except:
        return 0


def lineAdd(dot, distance, neighbor, lineGroup):

    x, y, _ = dot.get_center()

    if (neighbor == 0 or neighbor == 15):
        return

    if (neighbor == 6):       
        offset = [[0, .5, .5, 1], [.5, 0, 1, .5]] 

    if neighbor == 9:
        offset = [[.5, 1, 1, .5], [.5, 0, 0, .5]]

    if neighbor == 2 or neighbor == 13:
        offset = [0, .5, .5, 1]

    if neighbor == 10 or neighbor == 5:
        offset = [.5, 0, .5, 1]

    if neighbor == 3 or neighbor == 12:
        offset = [0, .5, 1, .5]

    if neighbor == 11 or neighbor == 4:
        offset = [.5, 0, 1, .5]

    if neighbor == 1 or neighbor == 14:
        offset = [.5, 1, 1, .5]

    if neighbor == 7 or neighbor == 8: 
        offset = [.5, 0, 0, .5]


    try:
        lineGroup.add(
            Line(
                [x + offset[0] * distance, y - offset[1] * distance, 0], 
                [x + offset[2] * distance, y - offset[3] * distance, 0], 
            stroke_width=1)) 
    
    except TypeError:
        for i in offset:
             lineGroup.add(
                Line(
                    [x + i[0] * distance, y - i[1] * distance, 0], 
                    [x + i[2] * distance, y - i[3] * distance, 0], 
                stroke_width=1))    
            


class march(Scene):
    def construct(self):
        
        cols = 70
        rows = int(cols * config.frame_height / config.frame_width)

        colors = [BLACK, WHITE]

        lines = VGroup()
        
        dots = VGroup(*[Dot(
            radius=(config.frame_width)/cols/2,
            fill_opacity = random.randint(0,1)
            #color=colors[random.randint(0,1)]
            ) for i in range(rows * cols)]).arrange_in_grid(rows, cols, buff=0)
        
        constDist = (dots[1].get_center() - dots[0].get_center())[0]
        
        for i in dots:
            i.scale(.25)
        
        for j in range(len(dots) - 1 - rows):
            
            if ((j+1) % cols == 0 and j!=0):
                continue
            
            neighborValue = (getNeighbors(dots, j, cols))
            lineAdd(dots[j], constDist, neighborValue, lines)    
        
        self.add(dots)
        self.play(Write(lines), run_time = 10)
        
        self.clear()
        self.add(dots)

        self.play(Create(lines), run_time = 10)