from manim import *

class selection(Scene):
    def construct(self):

        a = [7, 4, 6, 1, 5, 3, 2]
    
 
        numbers = VGroup(*[MathTex(f"{{{i}}}").scale(0) for i in a])
        
        squares = VGroup(*[Rectangle(width=.35, height=i) for i in a])
        squares.arrange(RIGHT, buff=0.1)
        
        consDist = (squares[1].get_center() - squares[0].get_center())[0]
        
        
        
        for i in range(1, len(numbers)):
            squares[i].align_to(squares[i-1], DOWN)

        for i in range(len(numbers)):
            numbers[i].move_to(squares[i].get_center())    
       
       
        self.add(numbers, squares)
 
           
        i = 0
        
        while (True):
            
            self.play(squares[i].animate.set_color(TEAL_C), run_time=.35)

            minm = a[i]
            minmRect = squares[i]
            pos = i
            swap = False
            
            for j in range(i+1, len(a)):
                
                self.play(squares[j].animate.set_color(RED_C), run_time=.35)
                self.play(squares[j].animate.set_color(WHITE), run_time=.35)

                if a[j] < minm:
                    minm = a[j]
                    minmRect = squares[j]

                    if (j != i):
                        self.play(squares[pos].animate.set_color(WHITE), squares[j].animate.set_color(YELLOW_C), run_time=.35)
                    else:
                        self.play(squares[j].animate.set_color(YELLOW_C), run_time=.35)
                    
                    pos = j
                    swap = True
            
            
            if swap:
                
                temp = a[i]
                tempRect = squares[i]
                
                self.play(squares[i].animate.set_color(WHITE), run_time=.35)
                self.play(squares[i].animate.move_to([squares[pos].get_center()[0], squares[i].get_center()[1], 0]), squares[pos].animate.move_to([tempRect.get_center()[0], squares[pos].get_center()[1], 0]))
                
                a[i] = minm
                squares[i] = minmRect
                
                a[pos] = temp
                squares[pos] = tempRect
            
            
            self.play(squares[i].animate.set_color(WHITE), run_time=.35)
   
            i = i+1
            if (i == len(a)):
                break
        

        

        
        
        
        
                

        # self.wait()