from manim import *
import math

class pascal(Scene):
    
    def construct(self):
        
        o_pyramid = VGroup()
        og_pyramid = VGroup()
 
        for i in range(0, 11):
            layer = VGroup()
            for j in range(0, i):
                text = f"{{{j}}}"
                layer.add(MathTex(text))
            
            og_pyramid.add(layer.arrange(RIGHT, buff=.6))
        
        for i in range(0, 11):
            layer = VGroup()
            for j in range(0, i):
                text = f"_{{{i-1}}}C_{{{j}}}"
                layer.add(MathTex(text))
            
            o_pyramid.add(layer.arrange(RIGHT))
        

        squares = VGroup()
        pyramid = VGroup()
 
        for i in range(0, 11):
            layer = VGroup()
            layer2 = VGroup()
            for j in range(0, i):
                square = (Square(side_length=.45))
                text = math.comb(i-1, j)
                layer.add(square)
                layer2.add(MathTex(text))
            
            squares.add(layer.arrange(RIGHT, buff=.5))
            pyramid.add(layer2)
        
        squares.arrange(DOWN)
        
        for i in range(len(squares)):
            for j in range(i):
                pyramid[i][j].move_to(squares[i][j].get_center())



        # self.add(og_pyramid.arrange(DOWN))     
        # self.play(ReplacementTransform(og_pyramid, o_pyramid.arrange(DOWN)), run_time=2)
        # self.wait()
        # self.play(ReplacementTransform(o_pyramid, pyramid), run_time=2)
        
        
        pyramid2 = VGroup()
        
        for i in range(len(pyramid)):
            try:
                pyramid2.add(pyramid[i][0])
                pyramid2.add(pyramid[i][len(pyramid[i])-1])
            except IndexError:
                pass
            
            
        self.play(Write(pyramid2))

        for i in range(len(pyramid)):
            temp_group = VGroup()
            
            for j in range(len(pyramid[i])):
                if j!=0 and j!= len(pyramid[i])-1:
                    temp_group += pyramid[i][j]
                    
            if len(temp_group) != 0:
                self.play(Write(temp_group), run_time=.45)
                    
                    
            