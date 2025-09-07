from manim import *

class riemann(Scene):
    
    def construct(self):
        

        axes = Axes(x_range=(-5,5,1), x_length=30, y_length=22, y_range=(-10,10,1), tips=False).scale(.5)
        plot = axes.plot(lambda x: .1 * (x-4) * (x-1) * (x+3) )
        
        dx_list = [.5, .25, .125, .075, .0375, .0375/2]
        bars = VGroup(*[axes.get_riemann_rectangles(plot, fill_opacity=.85, stroke_width=0, dx=i).set_color_by_gradient(GREEN, BLUE) for i in dx_list])
        
        self.add(axes)
        self.play(Create(plot))
        self.play(Create(bars[0]))
        old_area = bars[0]
        for i in range(1, len(dx_list)):
            new_area = bars[i]
            self.play(Transform(old_area, new_area), run_time=1.75)
        