from manim import *
import random

    
num = 51
rule = 150

config.frame_width = 16
config.frame_height = 32
config.pixel_height = 2000
config.pixel_width = 1000

length = config.frame_width/num



def decimalBinary(n):

    binary_str = bin(n)[2:]    
    padded_binary_str = binary_str.zfill(8)
    binary_array = [int(digit) for digit in padded_binary_str]
    return binary_array
    
    
    
def neighbors(group, index, indexElem):
    
    neighbors = []

    if (indexElem == 0):
        neighbors = (
           int(group[index-1][-1].get_fill_opacity()),
           int(group[index-1][indexElem].get_fill_opacity()),
           int(group[index-1][indexElem+1].get_fill_opacity())
            )
        
    elif (indexElem == num-1):
        neighbors = (
            int(group[index-1][indexElem-1].get_fill_opacity()), 
            int(group[index-1][indexElem].get_fill_opacity()), 
            int(group[index-1][0].get_fill_opacity())
            )
    else:
        neighbors = (
            int(group[index-1][indexElem-1].get_fill_opacity()), 
            int(group[index-1][indexElem].get_fill_opacity()), 
            int(group[index-1][indexElem+1].get_fill_opacity())
            )
    
    
    return neighbors




def setOpacity(neighbors):
    
    sums = (neighbors[0] * 4 + neighbors[1] * 2 + neighbors[2] * 1)
    ruleArr =  decimalBinary(rule)
    return ruleArr[7 - sums]
    
    
   
class spiral(Scene):
    
    def construct(self):

    
        reference = Dot(radius=.25).move_to([0, -config.frame_height/2, 0]).get_center()[1]
        
        squaresGroup = VGroup()            
        squares = VGroup(*[Square(length,
            stroke_width = 0).set_fill(
            TEAL_C, opacity=0
            ) for i in range(num)]).arrange(RIGHT, buff=0).to_edge(UP, buff=0)

        
        squares[int(num/2)].set_opacity(1)

        squaresGroup.add(squares)
        self.add(squaresGroup)
    
    
        i = 1
        
        while True:

            squares = VGroup(*[Square(length,
                stroke_width = 0).set_fill(
                TEAL_C, opacity=random.randint(0, 1)
                ) for i in range(num)]).arrange(RIGHT, buff=0).next_to(squaresGroup[i-1], DOWN, buff=0)
            squaresGroup.add(squares)



            for j in range(num):  

                opacity = setOpacity(neighbors(squaresGroup, i, j))
                squaresGroup[i][j].set_fill(TEAL_C, opacity=opacity)
                
                
            i += 1
            
            yCoord = squares[-1].get_critical_point(DOWN)[1]      
            if (reference - yCoord) > 0:
                break
                        
            
            self.wait(1/13)