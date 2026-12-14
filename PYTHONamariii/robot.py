import turtle

t=turtle.Turtle()
t._delay(10)
t.pensize(15)

###############################
#Outer square body
t.penup()
t.setheading(0)
t.setposition(-125, -250)
t.pendown()
t.setposition(125, -250)

t.circle(25, 90)
t.setposition(150, -50)

t.circle(25, 90)
t.setposition(-125, -25)

t.circle(25, 90)
t.setposition(-150, -225)

t.circle(25, 90)

###############################
#Inner body square
t.penup()
t.setposition(-100, -75)
t.setheading(0)
t.pendown()
t.setposition(100, -75)

t.setheading(90)
t.setposition(100, -200)

t.setheading(270)
t.setposition(-100, -200)

t.setheading(180)
t.setposition(-100, -75)

t.penup()
t.setheading(0)
t.setposition(225, -155)
t.circle(30, 180)

#left hand
t.penup()
t.setheading(0)
t.setposition(-150, -50)
t.pendown()
t.setposition(-225, -125)

t.setheading(90)
t.setposition(-225, -125)

t.penup()
t.setposition(-190, -155)
t.pendown()
t.circle(30, 180)

#Neck
t.penup()
t.setposition(75, -25)
t.setheading(90)
t.pendown()
t.setposition(75, 10)


#Head
t.penup()
t.setposition(-110, 10)
t.setheading(0)
t.pendown()
t.setposition(125, 10)
t.circle(25, 90)

t.setposition(150, 100)
t.circle(90,90)

t.setposition(-50, 100)
t.circle(90,90)

t.setposition(150, 100)
t.circle(90,90)
              
              
