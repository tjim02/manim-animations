from manim import *

config.pixel_height = 1500
config.pixel_width = 1500
config.frame_height = 10
config.frame_width = 10

class fractal(Scene):
    def construct(self):

            lines = VGroup(Line().rotate(PI/2).set_color_by_gradient(YELLOW_C, GREEN_C, TEAL_C).scale(2).shift(DOWN))
            self.add(lines[0])             
            
            for i in range(8):
                
                tempGroup = VGroup() 
                  
                for line in lines:
                
                    lineTop = line.copy().scale(.5, about_point=line.get_start()).shift(
                        line.get_end() -line.get_start()
                    )
                    lineLeft = line.copy().rotate(PI/2, about_point=line.get_start()).scale(.5, about_point=line.get_start()).shift(
                        line.get_end() - line.get_start()
                    )
                    lineRight = line.copy().rotate(-PI/2, about_point=line.get_start()).scale(.5, about_point=line.get_start()).shift(
                        line.get_end() - line.get_start()
                    )
                    
                    lines.add(lineTop, lineRight, lineLeft)
                    tempGroup.add(lineTop, lineRight, lineLeft)
                    lines.remove(line)
                
            
                self.play(Write(tempGroup.set_color_by_gradient(GREEN_C, TEAL_C)), run_time=.8)