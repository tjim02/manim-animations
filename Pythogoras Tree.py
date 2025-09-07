from manim import *
import numpy as np

class pyth(Scene):
    
    def construct(self):
        
        squares = VGroup(Square(stroke_color = GREEN_C, stroke_width = DEFAULT_STROKE_WIDTH * .75).scale(.8).shift(2 * DOWN))
        
        renderSquares = VGroup()
        renderSquares.add(squares[0].copy())
        self.add(renderSquares)

        scaleLeft = .5
        angleLeft = PI/6
        
        rCos = 1 - scaleLeft * np.cos(angleLeft)
        rSin = scaleLeft * np.sin(angleLeft)
        
        angleRight = np.arctan(rSin / rCos)
        scaleRight = rSin / np.sin(angleRight)
        
        masterGroup = VGroup()
        
        for i in range(8):
            
            temp = VGroup()
            
            for square in squares:
                
                topLeft = square.points[3]
                topRight = square.points[0]
                bottomLeft = square.points[7]
                
                shift = topLeft - bottomLeft
                
                squareLeft = square.copy().shift(shift).set_stroke(width = .5 + DEFAULT_STROKE_WIDTH / (i + 3))
                squareLeft.scale(np.sqrt(2)/2, about_point = squareLeft.points[7])
                squareLeft.rotate(PI/4).shift(
                    topLeft - squareLeft.points[7]
                )
 
                squareRight = square.copy().shift(shift).set_stroke(width = .5 + DEFAULT_STROKE_WIDTH / (i + 3))
                squareRight.scale(np.sqrt(2)/2, about_point = topRight)
                squareRight.rotate(-PI/4).shift(
                    topRight - squareRight.points[12]
                )

                temp.add(squareLeft, squareRight)                
                squares.remove(square)
                squares.add(squareLeft, squareRight)
                
            
            masterGroup.add(*temp)
            self.play(Create(temp))
        
        self.wait()
        self.play(Unwrite(masterGroup), run_time=7)
        self.wait()