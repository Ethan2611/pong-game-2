


import pgzrun #import pygame
import random #importing random
TITLE="colour changing squares" #creating a title
WIDTH=500 #setting the wdith of the screen
HEIGHT=500 #setting the height of the screen
squarex=250
squarey=250
squarew=50
squareh=50
current_colour="white"
speed=5
def draw():
    screen.clear()
    screen.fill("black")
    screen.draw.filled_rect(Rect((squarex,squarey),(squarew,squareh)),current_colour)

def update():
    global squareh,squarew,squarex,squarey,current_colour,speed
    if keyboard.left:
        squarex=squarex-speed
    elif keyboard.right:
        squarex=squarex+speed
    elif keyboard.up:
        squarey=squarey-speed
    elif keyboard.down:
        squarey=squarey+speed
    if squarex<50:
        current_colour="red"
    










pgzrun.go()