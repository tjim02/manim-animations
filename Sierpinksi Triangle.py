from manim import *

config.pixel_height = 2000
config.pixel_width = 2000
config.frame_height = 10
config.frame_width = 10
DEFAULT_STROKE_WIDTH = 25

class fractal(Scene):
    def construct(self):
        
        strokeWidth = 2
        baseScale = 4
        triangles = VGroup(Triangle(stroke_width = strokeWidth))
        renderTri = VGroup(triangles[0].scale(baseScale))
        
        self.wait()
        self.add(renderTri)
        self.wait()
        
        for i in range(7):
            
            temp = VGroup()
            
            for triangle in triangles:
                
                leftLoc = triangle.get_boundary_point(LEFT)
                leftTri = Triangle(stroke_width = strokeWidth).scale(baseScale / pow(2, i+1)).align_to(leftLoc, DL)
                renderTri.add(leftTri)
                triangles.add(leftTri)

                rightLoc = triangle.get_boundary_point(RIGHT)
                rightTri = Triangle(stroke_width = strokeWidth).scale(baseScale / pow(2, i+1)).align_to(rightLoc, DR)
                renderTri.add(rightTri)
                triangles.add(rightTri)

                topLoc = triangle.get_boundary_point(UP)
                topTri = Triangle(stroke_width = strokeWidth).scale(baseScale / pow(2, i+1)).align_to(topLoc, UP) 
                renderTri.add(topTri)
                triangles.add(topTri)
                renderTri[-1].shift([topLoc[0] - topTri.get_boundary_point(UP)[0], 0, 0])
                
                temp.add(leftTri, topTri, rightTri)
                
                triangles.remove(triangle)
            
            self.play(Write(temp))
                