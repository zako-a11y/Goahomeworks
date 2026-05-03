from turtle import *

 #We want to paint a house 

 #step 1: draw a square

speed(5)
width(7) 
color("purple")
forward(200)
left(90)

forward(200)
left(90)

forward(200)
left(90)

forward(200)
left(90)
 #end of square

 #drawing a door

forward(70)
color("yellow")
begin_fill()
left(90)
forward(120)
right(90)
forward(60) 
right(90)
forward(120)
end_fill()

penup()
goto(200, 200)
pendown()

color("red")
begin_fill()
right(150)
forward(200)
left(120)
forward(200)
end_fill()

penup()
goto(50, 160)
pendown()

setheading(0)  

 # left window
penup()
goto(15, 120)
pendown()

color("brown")
begin_fill()
for i in range(2):
    forward(40)
    left(90)
    forward(40)
    left(90)
end_fill()

  # right window
penup()
goto(145, 120)
pendown()

color("brown")
begin_fill()
for i in range(2):
    forward(40)
    left(90)
    forward(40)
    left(90)
end_fill()



exitonclick() 