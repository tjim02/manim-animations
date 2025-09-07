from manim import *
import math

padding = 1.2
run_time = 1.5
stroke_width = DEFAULT_STROKE_WIDTH * .65
stroke_multiply_factor = 1.3

config.frame_height = 5
config.frame_width = 5
config.pixel_height = 1080
config.pixel_width= 1080

class dragon(MovingCameraScene):
    def construct(self):

        initialLine = Line(start=(0, -1, 0), end=(0, 1, 0), stroke_width = stroke_width)
        secondLine = initialLine.copy()
        initialLine.shift(4 * DOWN)

        text = Tex("Dragon Fractal")

        self.play(Write(text), run_time = 2.25)

        self.play(text.animate.shift(UP * 4), initialLine.animate.shift(4 * UP), run_time = 1.25)

        self.play(
            secondLine.animate.rotate(-PI/2, about_point=initialLine.get_end()),
        )

        self.remove(text)
        masterGroup = VGroup(initialLine, secondLine)
        rotateGroup = masterGroup.copy()


        for i in range(13):

            tempGroup = masterGroup.copy()
            tempMasterGroup = masterGroup.copy()
            tempTempGroup = masterGroup.copy()

            tempTempGroup.rotate(-PI/2, about_point=rotateGroup[int(-1 * math.pow(2, i))].get_start())
            tempMasterGroup.add(*tempTempGroup)

            centerDot = Dot().move_to(tempMasterGroup.get_center())

            surrRect = (SurroundingRectangle(tempMasterGroup))

            if surrRect.height > surrRect.width:
                self.play(
                    tempGroup.animate.rotate(-PI/2, about_point=rotateGroup[int(-1 * math.pow(2, i))].get_start()),
                    self.camera.frame.animate.move_to(centerDot).set(height=surrRect.height * padding),
                    run_time = run_time
                )
            
            else:
                self.play(
                    tempGroup.animate.rotate(-PI/2, about_point=rotateGroup[int(-1 * math.pow(2, i))].get_start()),
                    self.camera.frame.animate.move_to(centerDot).set(width=surrRect.width * padding),
                    run_time = run_time
                )
            
            self.remove(surrRect)

            masterGroup.add(*tempGroup)

            for i in masterGroup:
                i.stroke_width *= stroke_multiply_factor

            rotateGroup = VGroup(*tempGroup)
