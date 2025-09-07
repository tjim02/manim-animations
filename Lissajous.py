from manim import *
import numpy as np
import random

class DotsWithValueTracker(Scene):
    def construct(self):

        radius = .6
        possibleValues = [.4, .8, 1.2, 1.6, 2.0, 2.4]

        value_tracker = ValueTracker(0)
        numTop = 6
        numLeft = 4
        
        # Create dots
        dotsTop = VGroup(*[Dot().scale(.7) for _ in range(numTop)])
        dotsLeft = VGroup(*[Dot().scale(.7) for _ in range(numLeft)])
        
        circlesTop = VGroup(*[Circle().scale(radius) for _ in range(numTop)]).arrange(RIGHT).to_edge(UP)
        circlesLeft = VGroup(*[Circle().scale(radius) for _ in range(numLeft)]).arrange(DOWN).to_edge(LEFT).shift(DOWN*.75)
        
        # Function to update dot positions
        def update_dots(dots):
            for i, dot in enumerate(dots):
                dot.move_to([
                    circlesTop[i].get_center()[0] + radius * np.cos(possibleValues[i] * value_tracker.get_value()), 
                    circlesTop[i].get_center()[1] + radius * np.sin(possibleValues[i] * value_tracker.get_value()), 
                    0
                    ])

        def update_dots_left(dotsLeft):
            for i, dot in enumerate(dotsLeft):
                dot.move_to([
                    circlesLeft[i].get_center()[0] + radius * np.cos(possibleValues[i] * value_tracker.get_value()), 
                    circlesLeft[i].get_center()[1] + radius * np.sin(possibleValues[i] * value_tracker.get_value()), 
                    0
                    ])
        
        # Add updater to the dots
        dotsTop.add_updater(update_dots)
        dotsLeft.add_updater(update_dots_left)
        
        linesVertical = VGroup(*[Line() for _ in range(numTop)])
        linesHorizontal = VGroup(*[Line() for _ in range(numLeft)])

        def updateLines(Lines):
            for i, line in enumerate(Lines):
                line.become(Line(
                    stroke_width = 1,
                    start = [
                        circlesTop[i].get_center()[0] + radius * np.cos(possibleValues[i] * value_tracker.get_value()), 
                        circlesTop[i].get_center()[1] + radius * np.sin(possibleValues[i] * value_tracker.get_value()), 
                        0],
                        
                    end = [
                        circlesTop[i].get_center()[0] + radius * np.cos(possibleValues[i] * value_tracker.get_value()), 
                        -3.7, 0]
                ))
 
        def updateLinesHz(Lines):
            for i, line in enumerate(Lines):
                line.become(Line(
                    stroke_width = 1,
                    start = [
                        circlesLeft[i].get_center()[0] + radius * np.cos(possibleValues[i] * value_tracker.get_value()), 
                        circlesLeft[i].get_center()[1] + radius * np.sin(possibleValues[i] * value_tracker.get_value()), 
                        0],
                        
                    end = [
                        6,
                        circlesLeft[i].get_center()[1] + radius * np.sin(possibleValues[i] * value_tracker.get_value()), 
                        0]
                ))
                       
        linesVertical.add_updater(updateLines)
        linesHorizontal.add_updater(updateLinesHz)
        
        intersects = VGroup(*[Dot().scale(.7) for _ in range(len(circlesTop) * len(circlesLeft))])

        for i in range(len(dotsLeft)):
            for j in range(len(dotsTop)):
                intersects[i*numTop + j].move_to([
                    circlesTop[j].get_center()[0] + radius * np.cos(possibleValues[j] * value_tracker.get_value()), 
                    circlesLeft[i].get_center()[1] + radius * np.sin(possibleValues[i] * value_tracker.get_value()), 
                    0
                ])       

        def updateIntersects(intersects):
            for i in range(len(dotsLeft)):
                for j in range(len(dotsTop)):
                    intersects[i*numTop + j].move_to([
                        circlesTop[j].get_center()[0] + radius * np.cos(possibleValues[j] * value_tracker.get_value()), 
                        circlesLeft[i].get_center()[1] + radius * np.sin(possibleValues[i] * value_tracker.get_value()), 
                        0
                    ])
                    
        
        intersects.add_updater(updateIntersects)

        traces = VGroup(*[TracedPath(intersects[i].get_center) for i in range(numTop * numLeft)])
  
        # Add dots to the scene
        self.add(circlesTop, circlesLeft, linesVertical, linesHorizontal, dotsTop, dotsLeft, intersects)
        self.wait()
        self.add(traces)
        
        # Animate the value tracker
        self.play(value_tracker.animate.set_value(8*PI), run_time=15, rate_func=linear)
        
        # # Wait for a moment
        self.wait()
