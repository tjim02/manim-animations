from manim import *
import numpy as np
import math
import random

config.pixel_height = 2000
config.pixel_width = 2000
config.frame_height = 10
config.frame_width = 10
length = .5

class fractal(Scene):
    def construct(self):
        
        lines = VGroup(Line().rotate(PI/2).to_edge(DOWN))
        length = lines[0].get_end()[1] - lines[0].get_start()[1]
        renderLines = VGroup(lines[0])
        
        self.add(renderLines)
        
        for j in range(11):
            
            for line in lines:
                
                angle = line.get_angle()
                start = line.get_end()  
                                           
                for i in range(2):
                    
                    multiplier = math.pow(-1, i)

                    endX = start[0] + random.uniform(.65, 1) * length/(j+2)/1.1 * np.cos(angle + multiplier * PI/7)
                    endY = start[1] + random.uniform(.65, 1) * length/(j+2)/1.1 * np.sin(angle + multiplier * PI/7)           
                        
                    currentLine = (
                        Line(
                            start,
                            [
                                endX,
                                endY,
                                0
                            ]
                        )
                    )
                
                    renderLines.add(currentLine)
                    lines.add(currentLine)
                    
                lines.remove(line)
            
            self.wait()

                