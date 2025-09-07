import math
from manim import *


config.pixel_height = 1500
config.pixel_width = 1500
config.frame_height = 10
config.frame_width = 10



def lastTwoBits(num):
    return num & 3



def indexToPoint(index, order, scale):

    N = pow(2, order)
     
    points = [
        [0, 0, 0],
        [0, 1, 0],
        [1, 1, 0],
        [1, 0, 0]
    ]

    temp = lastTwoBits(index)
    x, y, _ = points[temp]
    index = index >> 2

    n = 4
    while (n <= N):

        n2 = n/2

        indexCheck = lastTwoBits(index)

        if (indexCheck == 0):
            temp = x
            x = y
            y = temp

        elif (indexCheck == 1):
            y = y + n2

        elif (indexCheck == 2):
            x = x + n2
            y = y + n2

        else:
            temp = y
            y = (n2 - 1) - x
            x = (n2 - 1) - temp
            x = x + n2


        index = index >> 2
        n *= 2


    normalize = pow(2, order) - 1
    
    return [
        scale * (x/normalize - normalize/2),
        scale * (y/normalize - normalize/2),
        0
    ]




def hilbertLines(order, scale):
    
    lineRange = pow(2, order) * pow(2, order) - 1
    lines = VGroup()
    
    for i in range(lineRange):
        lines.add(
            Line( 
                 stroke_width = 1.75,
                 start = indexToPoint(i, order, scale), 
                 end = indexToPoint(i+1, order, scale) 
            )
        )
    
    return lines
    

def orientation(line):
    
    if (line.get_end()[0] - line.get_start()[0]) != 0:
        return True
    return False


def subGrid(line, validPoints, length):
    
    align = orientation(line)

    if align:   
        center = line.get_center()[1]        
        for i in validPoints:
            if abs(center - i) <= length/100:
                return False
        return True
    
    else:
        center = line.get_center()[0]        
        for i in validPoints:
            if abs(center - i) <= length/100:
                return False
        
        return True




class hilbert(Scene):
    def construct(self):
        
        order = 3
        edges = pow(2, order) / 2 - 1
        
        curve = hilbertLines(order, 7).move_to(ORIGIN)    
        
        if orientation(curve[0]) == 0:     
            length = curve[0].get_end()[1] - curve[0].get_start()[1]
        else:
            length = curve[0].get_end()[0] - curve[0].get_start()[0]
        
        multiples = [0]
        
        while True:
            multiples.append((multiples[-1] + 3))
            multiples.append((multiples[-1] + 1))
            
            if multiples[-1] > edges:
                break
            
        multiples = [i for i in multiples if i <= edges]
        
        for i in range(len(multiples)):
            multiples.append(multiples[i] + (edges) + 1)
        
        
        validEdges = []  
        start = curve[0].get_start()[0]
        
    
        for i in multiples:
            validEdges.append(start + length*i)
            

        for i in range(len(curve)):
            
            if subGrid(curve[i], validEdges, length) and subGrid(curve[i-1], validEdges, length) and subGrid(curve[i+1], validEdges, length) :
                curve[i].put_start_and_end_on(
                    curve[i-1].get_start(),
                    curve[i+1].get_end()
                )
                curve[i-1].put_start_and_end_on(
                    curve[i-1].get_start(),
                    curve[i-1].get_start(),   
                )
                curve[i+1].put_start_and_end_on(
                    curve[i+1].get_end(),
                    curve[i+1].get_end(),   
                )
                continue
            
            if subGrid(curve[i], validEdges, length):
                curve[i].set_color(YELLOW)
            
        self.add(curve)