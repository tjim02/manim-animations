from manim import *
import math

config.pixel_height = 1080
config.pixel_width = 1080
config.frame_height = 12
config.frame_width = 12

DATA_PATH = "D:/Pro Ramming/Python Projects/Dataset/Monthly Temperature Deviation.csv"
RADIUS_NEG_1 = 1.25
RADIUS_0 = 2.5 
RADIUS_1 = 3.75
RADIUS_2 = 5

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", 
          "Oct", "Nov", "Dec"]

def rgb_to_hex(a):
    return "#{:02X}{:02X}{:02X}".format(a[0], a[1], a[2])

def colorLerp(a, b, t):
    return (
        int(a[0] + (b[0] - a[0]) * t),
        int(a[1] + (b[1] - a[1]) * t),
        int(a[2] + (b[2] - a[2]) * t)
    )

def interpolate3(a, b, c, t): 
    if (t < .5):
        return colorLerp(a, b, t * 2)
    return colorLerp(b, c, (t-.5) * 2)

def lerp(value, inputMin, inputMax, outputMin, outputMax):
    return outputMin + ((value - inputMin)/ (inputMax - inputMin)) * (outputMax - outputMin)

class spiral(Scene):
    def construct(self):

        colorInner = [0, 0, 255]
        colorMiddle = [220, 220, 220]
        colorOuter = [255, 0, 0]

        with open(DATA_PATH, "r") as f:
            fileContent = f.readlines()

        lines = VGroup()
        previousPoint = None

        for line in fileContent[2:]:
            monthlyData = line.split(",")[1:13]

            angle = 0
            for data in monthlyData:
                try:
                    newRadius = lerp(float(data), -1, 1, RADIUS_NEG_1, RADIUS_1)
                except ValueError:
                    continue

                newPoint = [newRadius * math.cos(angle), newRadius * math.sin(angle), 0]

                if not previousPoint: 
                    angle -= PI/6
                    previousPoint = newPoint
                    continue

                alpha = lerp(float(data), -1, 1, 0, 1)
                color = interpolate3(colorInner, colorMiddle, colorOuter, alpha)

                line = Line(previousPoint, newPoint, stroke_color=hex_to_rgb(color),
                    stroke_width =  DEFAULT_STROKE_WIDTH * .65
                )
                line.z_order = 0
                lines.add(line)

                previousPoint = newPoint
                angle -= PI/6


        lines.z_order = 0
        self.add(Circle(radius=RADIUS_NEG_1, color=TEAL_B))
        self.add(Circle(radius=RADIUS_0, color=TEAL_C))
        self.add(Circle(radius=RADIUS_1, color=TEAL_D))
        self.add(Circle(radius=RADIUS_2, color=TEAL_E))

        texts = ["-1", "0", "+1", "+2"]
        radii = [RADIUS_NEG_1, RADIUS_0, RADIUS_1, RADIUS_2]

        for text, radius in zip(texts, radii):
            textMobj = Text(text, font="Iosevka Nerd Font", font_size=28).move_to([
                    radius - .3, 0, 0
                ])
            textMobj.z_order = 1
            self.add(textMobj)

        empty = Dot().move_to([1880, 0, 0])
        year = Text(f"1880", font="Iosevka Nerd Font", font_size=48)
        year.add_updater(lambda d: d.become(Text(f"{int(empty.get_center()[0])}", font="Iosevka Nerd Font", font_size=48)))

        angle = 0
        for month in MONTHS:
            text = Text(month, font="Iosevka Nerd Font", font_size=28).move_to([
                    RADIUS_2 * 1.1 * math.cos(angle),
                    RADIUS_2 * 1.1 * math.sin(angle),
                    0
                ])
            text.z_index = 5
            self.add(
                text.rotate(angle, about_point=text.get_center()),
                year
            )
            angle -= PI/6

        self.play(Create(lines), empty.animate.move_to([2022, 0, 0]), run_time=10, rate_func=linear)
        self.wait(1)
        # self.add(lines)