from manim import *
import random


openingScreenOnly = False
uptoSummation = False

aspectRatio = 16 / 9
randomSeed = 91
leastCount = 13
resolution = 1500

initClusterLocs = [(1.35,1.6), (3.5, 1.4), (1.85, 3.5)]
selectedIndices = [6, 45, 79]
colors = [RED_C, BLUE_D, GREEN_E, RED, BLUE, GREEN]
initialColor = TEAL_C

height = 14
radius = .175
randomSpread = 1.1
pointsPerCluster = 30
totalClusters = 3
firstClusterAnimIndex = None

width = height * aspectRatio
config.pixel_width = int(resolution * aspectRatio)
config.pixel_height = resolution
config.frame_height = height
config.frame_width = width
totalPoints = totalClusters * pointsPerCluster


def getSlope(p1, p2):
    return (p2[1] - p1[1]) / (p2[0] - p1[0]) 


def isolatePoint(self, index, group):
    selectedCircleIndex = index
    self.play(group.animate.set_fill(opacity=.2).set_stroke(opacity=.2), run_time=1)
    self.play(group[selectedCircleIndex].animate.set_fill(
        opacity=.6).set_stroke(opacity=1)
    )


def singleMinDistance(clusterMeans, point):
    minimumDistance = 10e6
    clusterIndex = -1
    for j in range(len(clusterMeans)):
        start = clusterMeans[j].get_center()
        end = point.get_center()
        distance = np.linalg.norm(start - end)
        if distance < minimumDistance:
            minimumDistance = distance
            clusterIndex = j
    return clusterIndex



def newClusterMeanPosition(clusterMean, samplePoints):
    color = clusterMean.get_color()
    xCoords, yCoords = 0, 0
    count = 0

    for point in samplePoints:
        if point.get_color() == color:
            count += 1
            x, y, _ = point.get_center()
            xCoords += x
            yCoords += y

    return (xCoords/count, yCoords/count)



# Here begins the main function
class kmeansclustering(MovingCameraScene):

    random.seed(13)
    def construct (self):

        def focusGroup(color, pointGroup: VGroup):
            tempGroup = pointGroup.copy()
            for point in tempGroup:
                if point.get_color() != color:
                    point.set_fill(opacity=.2).set_stroke(opacity=.2)
                else:
                    point.set_fill(opacity=.6).set_stroke(opacity=1)
            self.play(Transform(pointGroup, tempGroup))


        axes = Axes(x_range=[0, 5], y_range=[0, 5], 
                    x_length = (width - width/10),
                    y_length = height - height/10, 
                    tips=False,
                    axis_config={
                        "include_numbers": True
                    }
                )

        initialText = Tex("K-Means Clustering", font_size=48, color=colors[1]).scale(2)
        plotDataText = Tex("Plot Data", font_size=48, color=colors[1]).scale(2)
        subText = Tex(r"A machine learning algorithm to group data points\\into k clusters based on similarity.", font_size=32).scale(1.5)
        openScreen = VGroup(initialText, subText).arrange(DOWN, buff=1.35)

        self.play(DrawBorderThenFill(openScreen), run_time=1.5)
        self.wait(3)
        self.play(Create(axes), FadeToColor(openScreen, BLACK), Write(plotDataText))
        self.wait()
        self.play(FadeOut(plotDataText))


        # set openingScreenOnly to True to only render the opening textx
        if not openingScreenOnly:

            # Assign random positions to circles
            circleVGroup = VGroup()
            for cluster in initClusterLocs:
                for i in range(pointsPerCluster):
                    randomX = random.random() * (randomSpread * 2) - randomSpread
                    randomY = random.random() * (randomSpread * 2) - randomSpread
                    pointX = cluster[0] + randomX
                    pointY = cluster[1] + randomY
                    circleMobj = Circle(fill_opacity=.6, color=initialColor, 
                        radius=radius).move_to( axes.c2p( pointX, pointY)
                    )
                    circleVGroup.add(circleMobj)
            self.play(Write(circleVGroup))

            # Assign cluster means to n random points
            random.seed(randomSeed)
            clusterMeans, clusterOutlines = VGroup(), VGroup()
            clusterMeans.z_index, clusterOutlines.z_index = 10, 10

            for i in range(totalClusters):
                index = random.randint(0, len(circleVGroup) - 1)
                x, y, _ = circleVGroup[index].get_center()
                x, y = axes.p2c((x, y, 0))

                clusterMeans.add(Circle(color=colors[i], radius=radius,
                        fill_opacity=1).move_to(axes.c2p(x, y)
                    ))
                clusterOutlines.add(DashedVMobject(Circle(color=WHITE, radius=radius*2,
                        fill_opacity=0).move_to(axes.c2p(x, y)
                    )))
            self.play(Write(clusterMeans), Write(clusterOutlines), run_time=1)


            # Select 3 points and find the nearest cluster
            for i in range(len(selectedIndices)):
                index = selectedIndices[i] % totalPoints
                pointClusterDashedLine, pointClusterDistance = VGroup(), VGroup()

                # Isolate the point
                if not i:
                    isolatePoint(self, index, circleVGroup)
                else:
                    self.play(circleVGroup[index].animate.set_fill(
                        opacity=.6).set_stroke(opacity=1)
                    )

                # Draw one line for each cluster, find minimum and assign color
                for j in range(len(clusterMeans)):
                    start = clusterMeans[j].get_center()
                    end = circleVGroup[index].get_center()
                    distance = np.linalg.norm(start - end)
                    slope = getSlope(start, end)
                    clusterIndex = singleMinDistance(clusterMeans, circleVGroup[index])

                    line = DashedLine(start, end, color = clusterMeans[j].get_color())
                    text = Text(f"{distance:.2f}", font="Iosevka").move_to(line).shift(DOWN*.3).rotate(
                        np.arctan(slope), about_point=line.get_center()).scale(.6)

                    minLine = Line(
                        color=clusterMeans[clusterIndex].get_color(), start=circleVGroup[index].get_center(), 
                        end=clusterMeans[clusterIndex].get_center(), stroke_width=DEFAULT_STROKE_WIDTH*2
                    )

                    pointClusterDashedLine.add(line)
                    pointClusterDistance.add(text)
                
                self.play(Create(pointClusterDashedLine), Write(pointClusterDistance))
                self.wait()
                self.play(FadeIn(minLine), run_time=.75)
                self.play(
                    circleVGroup[index].animate.set_fill(color = colors[clusterIndex]).set_stroke(color=colors[clusterIndex]),
                    FadeOut(pointClusterDashedLine, pointClusterDistance, minLine), 
                    run_time=1
                )
            
            # Append animations for playing back later
            tempOutlines = VGroup()
            animations = []
            for _ in range(totalClusters):
                tempOutlines.add(VGroup())
                animations.append([])

            for circle in circleVGroup:
                clusterIndex = singleMinDistance(clusterMeans, circle)
                clusterMean = clusterMeans[clusterIndex]
                clusterColor = clusterMean.get_color()
                if circle.get_color() != clusterColor:
                    tempOutlines[clusterIndex].add(DashedVMobject(Line(clusterMean, circle, color=clusterColor, stroke_width=DEFAULT_STROKE_WIDTH*.7)))
                animations[clusterIndex].append(circle.animate.set_fill(opacity=.6, color=clusterColor).set_stroke(opacity=1, color=clusterColor))

            for i in range(totalClusters):
                self.play(Write(tempOutlines[i]))
                self.play(animations[i], FadeOut(tempOutlines[i]))


            # Find the cluster containing the least amount of points
            minCluster = -1
            minCount = 10e6
            for i, j in enumerate(animations):
                if len(j) < minCount:
                    minCount = len(j)
                    minCluster = i
            firstClusterAnimIndex = minCluster
            self.wait(1)

            # if minCount > leastCount:
            #     print(f"Min count greater than {leastCount}")
            #     quit()


            # Control animation
            if True:
                focusGroup(colors[firstClusterAnimIndex], circleVGroup)
                self.camera.frame.save_state()
                self.play(
                    self.camera.frame.animate.move_to(clusterMeans[firstClusterAnimIndex]).shift(UP * 5).shift(RIGHT * 2.5),
                    FadeOut(clusterMeans), FadeOut(clusterOutlines),
                    run_time=2
                )
                self.wait(1)

                coordTextGroup, countTextGroup = VGroup(), VGroup(Text(""))
                xPosSum, yPosSum, num = 0, 0, 0
                countBoundingBox = SurroundingRectangle(circleVGroup[-1])
                boundingBox = False

                # For each circle find out its x and y, add highlight around the circle
                for circle in circleVGroup:
                    xPos, yPos = axes.p2c(circle.get_center())

                    if circle.get_color() == colors[firstClusterAnimIndex]:

                        pointCoordText = Text(f"({xPos:.2f}, {yPos:.2f})", font="Iosevka").scale(.75).move_to(circle.get_center()).shift(DOWN * .75)
                        pointCoordBoundingBox = SurroundingRectangle(pointCoordText, fill_color=BLACK, fill_opacity=1).scale(1.05)
                        currentPointOutline = Circle(radius=radius, color=WHITE).move_to(circle.get_center())

                        self.remove(countTextGroup)
                        countTextGroup.remove(countTextGroup[-1])
                        countTextGroup.add(Text(f"n = {num + 1}", font="Iosevka").scale(.75).move_to(clusterMeans[firstClusterAnimIndex]).shift(UP * 3))
                        if not boundingBox:
                            countBoundingBox = SurroundingRectangle(countTextGroup[-1]).scale(1.2)
                            self.add(countBoundingBox)
                            boundingBox = True

                        textX = Text(f"{xPos:.2f}", font="Iosevka").scale(.70)
                        textY = Text(f"{yPos:.2f}", font="Iosevka").scale(.70)
                        if len(coordTextGroup) > 1:
                            textX.next_to(coordTextGroup[len(coordTextGroup) - 2], DOWN*.73)
                            textY.next_to(coordTextGroup[len(coordTextGroup) - 1], DOWN*.73)
                        else:
                            textX.move_to(clusterMeans[firstClusterAnimIndex]).shift(RIGHT * 5.5).shift(UP * 10)
                            textY.next_to(textX, RIGHT*7)
                        coordTextGroup.add(textX, textY)

                        xPosSum += xPos
                        yPosSum += yPos
                        num += 1

                        self.add(textX, textY, currentPointOutline, pointCoordBoundingBox, pointCoordText, countTextGroup)
                        self.wait(.5)
                        self.remove(currentPointOutline, pointCoordBoundingBox, pointCoordText)


                belowCoordsLeft, belowCoordsRight = [], []
                belowCoordsLeftMobjects, belowCoordsRightMobjects = VGroup(), VGroup()

                try:
                    belowCoordsLeft.extend(["-----", f"{xPosSum:.2f}", f"÷{num}(n)", "-----", f"{(xPosSum/num):.2f}", "Mean X"])
                    belowCoordsRight.extend(["-----", f"{yPosSum:.2f}", f"÷{num}(n)", "-----", f"{(yPosSum/num):.2f}", "Mean Y"])
                except ZeroDivisionError:
                    belowCoordsLeft.extend(["-----", f"{xPosSum:.2f}", f"÷{num}(n)", "-----", f"0", "Mean X"])
                    belowCoordsRight.extend(["-----", f"{yPosSum:.2f}", f"÷{num}(n)", "-----", f"0", "Mean Y"])

                for i in range(len(belowCoordsLeft)):
                    belowCoordsLeftMobjects.add(Text(belowCoordsLeft[i], font="Iosevka").scale(.70).next_to(coordTextGroup[i-2], DOWN*.73)),
                    belowCoordsRightMobjects.add(Text(belowCoordsRight[i], font="Iosevka").scale(.70).next_to(coordTextGroup[i-1], DOWN*.73))

                self.play(
                    Write(belowCoordsLeftMobjects.arrange(DOWN, center=False, aligned_edge=LEFT).next_to(coordTextGroup, DOWN*.73).align_to(coordTextGroup, LEFT)),
                    Write(belowCoordsRightMobjects.arrange(DOWN, center=False, aligned_edge=RIGHT).next_to(coordTextGroup, DOWN*.73).align_to(coordTextGroup, RIGHT))
                )
                self.wait(1.5)

                arrow = Arrow(clusterMeans[firstClusterAnimIndex].get_center(), axes.c2p(xPosSum/num, yPosSum/num))
                targetDashedCircle = DashedVMobject(Circle(radius=radius*1.5, color=WHITE).move_to(axes.c2p(xPosSum/num, yPosSum/num)))
                targetCoordinates = VGroup(belowCoordsRightMobjects[-2].copy(), belowCoordsLeftMobjects[-2].copy()).arrange(LEFT).next_to(targetDashedCircle, UP)
                targetBoundingBox = SurroundingRectangle(targetCoordinates, fill_opacity=.8, fill_color=BLACK, stroke_opacity=.5).scale(1.1)

                # Control animation
                if not uptoSummation:
                    self.play(Create(targetBoundingBox), Create(targetCoordinates), FadeIn(clusterMeans[firstClusterAnimIndex]), 
                            FadeIn(clusterOutlines[firstClusterAnimIndex]), Create(arrow),
                            Create(targetDashedCircle)
                            )
                    self.play(ApplyWave(targetCoordinates[-1]), ApplyWave(belowCoordsLeftMobjects[-2]))
                    self.play(ApplyWave(targetCoordinates[-2]), ApplyWave(belowCoordsRightMobjects[-2]))

                    self.play(FadeOut(coordTextGroup), FadeOut(belowCoordsLeftMobjects), FadeOut(belowCoordsRightMobjects), 
                            FadeOut(targetBoundingBox), FadeOut(targetCoordinates), FadeOut(countTextGroup), FadeOut(countBoundingBox)
                    )

                    self.play(
                        clusterMeans[firstClusterAnimIndex].animate.move_to(targetDashedCircle.get_center()),
                        clusterOutlines[firstClusterAnimIndex].animate.move_to(targetDashedCircle.get_center()),
                        FadeOut(targetDashedCircle), FadeOut(arrow)
                    )

                    # Bring back the cluster means and their outlines
                    self.play(
                        FadeIn(VGroup(*[clusterMeans[i] for i in range(totalClusters) if i != firstClusterAnimIndex])), 
                        FadeIn(VGroup(*[clusterOutlines[i] for i in range(totalClusters) if i != firstClusterAnimIndex])), 
                        run_time=1
                    )


                    # Exclude the cluster mean dealt with in the previous step
                    remainingClusterMeans = [i for i in range(len(clusterMeans)) if i != firstClusterAnimIndex]
                    self.play(self.camera.frame.animate.restore())

                    for p in range(2):
                        i = remainingClusterMeans[p]
                        newX, newY = newClusterMeanPosition(clusterMeans[i], circleVGroup)
                        newPos = [newX, newY, 0]
                        dashedTemp = DashedVMobject(Circle(color=WHITE, radius=radius*2,
                                fill_opacity=0).move_to(newPos))

                        focusGroup(colors[i], circleVGroup)
                        self.play(
                            Create(dashedTemp), run_time=1.5
                        )
                        self.play(
                            clusterMeans[i].animate.move_to(newPos),
                            clusterOutlines[i].animate.move_to(newPos),
                            FadeOut(dashedTemp)
                        )

                    self.wait(.75)
                    self.play(circleVGroup.animate.set_fill(
                        opacity=.6).set_stroke(opacity=1)
                    )


                    iterations = 15

                    change = True
                    for i in range(iterations):

                        if not change:
                            print("No change in this current iteration. Quitting!")
                            break
                        change = False
                        tempGroup = circleVGroup.copy()
                        tempOutlines = VGroup()

                        for circle in tempGroup:
                            clusterIndex = singleMinDistance(clusterMeans, circle)
                            clusterMean = clusterMeans[clusterIndex]
                            clusterColor = clusterMeans[clusterIndex].get_color()
                            if circle.get_color() != clusterColor:
                                change = True
                                circle.set_color(clusterColor)
                                tempOutlines.add(DashedVMobject(Line(clusterMean, circle, color=clusterColor)))

                        self.play(Create(tempOutlines))
                        self.play(Transform(circleVGroup, tempGroup), FadeOut(tempOutlines))


                        Animations, AnimationsOutline = [], []
                        for j in range(totalClusters):
                            clusterMean = clusterMeans[j]
                            clusterOutline = clusterOutlines[j]
                            newX, newY = newClusterMeanPosition(clusterMean, circleVGroup)
                            newPos = [newX, newY, 0]
                            dashedCircle = DashedVMobject(Circle(color=WHITE, radius=1.5*radius)).move_to(newPos)
                            AnimationsOutline.append(FadeIn(dashedCircle))
                            Animations.extend([
                                clusterMean.animate.move_to(newPos),
                                clusterOutline.animate.move_to(newPos),
                                FadeOut(dashedCircle)
                            ])
                        self.play(*AnimationsOutline)
                        self.play(*Animations)
