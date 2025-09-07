from manim import *

class sort(Scene):
    def construct(self):

        a = [7, 4, 6, 1, 5]
        print(a)
        
        numbers = VGroup(*[MathTex(f"{{{i}}}").scale(1.5) for i in a])
        
        squares = VGroup(*[Square(side_length=numbers[0].get_height()*2.5) for i in a])
        squares.arrange(RIGHT, buff=0.2)

        for i in range(len(numbers)):
            numbers[i].move_to(squares[i].get_center())
                    
        self.add(numbers, squares)

        while True:
            
            notSorted = False
                
            for i in range(len(numbers) - 1):
                
                if i == 0:
                    rectangle = Rectangle(width=3, height=1.5, color=TEAL_E).align_to(squares[0], LEFT).shift(LEFT*.095)
                    self.add(rectangle)
                if (i > 0):
                    self.play(rectangle.animate.shift([1.5, 0, 0]), run_time=.6)
                
                if a[i+1] < a[i]:
                    notSorted = True        
                    temp = a[i]
                    a[i] = a[i+1]
                    a[i+1] = temp
                    
                    tempMobj = numbers[i]

                    self.play(numbers[i].animate.move_to(numbers[i+1].get_center()), numbers[i+1].animate.move_to(numbers[i].get_center()), run_time=.6)
                    
                    numbers[i] = numbers[i+1]
                    numbers[i+1] = tempMobj                   
    
            if (i >= (len(numbers) - 2)):
                self.play(FadeOut(rectangle, shift=RIGHT*1.5))
                
            if notSorted == False:
                break