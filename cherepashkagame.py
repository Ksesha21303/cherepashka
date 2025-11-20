from turtle import *
t = Turtle()
t.color('pink')
t.pensize(5)
t.shape('turtle')
t.pendown()
t.speed(10)

def setGreen():
   t.color('blue')

scr = t.getscreen()
scr.listen()
scr.onkey(setGreen,'b')

def stepRight():
  t.goto(t.xcor() + 5, t.ycor())

scr.onkey(stepRight,'Right')

def stepLeft():
  t.goto(t.xcor() - 5, t.ycor())

scr.onkey(stepLeft,'Left')

def stepDown():
  t.goto(t.xcor(), t.ycor()- 5)

scr.onkey(stepDown,'Down')

def stepUp():
  t.goto(t.xcor(), t.ycor() + 5)

scr.onkey(stepUp,'Up')

scr.onkey(t.begin_fill, '1')
scr.onkey(t.end_fill, '0')


def move(x,y):
    t.penup()
    t.goto(x,y)
    t.pendown()

scr.onscreenclick(move)

def draw(x, y):
  t.goto(x, y)

t.ondrag(draw)
