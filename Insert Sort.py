from manim import *

class insert(Scene):
    def construct(self):

        a = [7, 4, 6, 1, 5, -3, 13, 0, 7]
        print(a)
        
        numbers = VGroup(*[MathTex(f"{{{i}}}").scale(1.5) for i in a])
        
        squares = VGroup(*[Square(side_length=numbers[0].get_height()*2.5) for i in a])
        squares.arrange(RIGHT, buff=0.2)
        
        consDist = squares[1].get_center() - squares[0].get_center()
        
        for i in range(len(numbers)):
            numbers[i].move_to(squares[i].get_center())
        
        self.add(numbers, squares)
        
        for i in range(1, len(a)):
            
            self.play(VGroup(squares[i], numbers[i]).animate.shift(UP*1.5))
            swap = False
            done = 0
            desired = None

            for k in range(0, i):
                
                self.play(squares[k].animate.set_color(RED_C), squares[i].animate.set_color(TEAL_C), run_time=.35)
                self.play(squares[k].animate.set_color(WHITE), squares[i].animate.set_color(WHITE), run_time=.35)
                
                if (a[i] < a[k]):
                        
                    temp_pos = squares[k]
                    
                    
                    self.play(VGroup(squares[i], numbers[i]).animate.move_to(temp_pos.get_center()), VGroup(squares[k:i], numbers[k:i]).animate.shift(consDist))
                    
                                      
                    desired = k              
                    tempVN = numbers[i]
                    tempVS = squares[i]
                    temp = a[i]
                    swap = True
                    
                    for l in range(i, k, -1):
                        
                        a[l] = a[l-1]
                        numbers[l] = numbers[l-1]
                        squares[l] = squares[l-1]
                        
                    a[desired] = temp;
                    numbers[desired] = tempVN;
                    squares[desired] = tempVS;

                    break
                
                    
                
            if swap == False:
                self.play(VGroup(squares[i], numbers[i]).animate.shift(DOWN*1.5))
 


        self.wait()