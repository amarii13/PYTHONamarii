import turtle
t=turtle.Turtle()
t._delay (10)
t.pensize (30)
#draw the first wheel
t.penup()
t.setposition (-150, -165)
t.pendown()
t.circle (85)
#draw the second wheel
t.penup()
t.setposition (150, -165)
t.pendown()
t.circle (85)
##
#draw the head tube
t.penup()
t.setposition (150, -75)
t.pendown()
t.setposition (75, 150)
#draw the circular part of the handle
t.penup()
t.setheading(90)
t.setposition(150,125)
t.pendown()
t.circle(25, 90)
t.setposition(75, 150)
#draw the seat tube
t.penup()
t.setposition(0, -75)
t.pendown()
t.setposition(-100, 100)
##################
#draw thge seat
t.penup()
t.setposition(-150, 100)
t.pendown()
t.setposition(-50, 100)
######################
#draw the seat stay
t.penup()
t.setposition(-70, 50)
t.pendown()
t.setposition(90, 90)
t.setposition(0, -75)
#####################
#draw the chain stay
t.penup()
t.setposition(0, -75)
t.pendown()
t.setposition(-150, -75)
t.setposition(-70, 50)
