


import pgzrun #import pygame
import random #importing random
TITLE="ping pong game" #creating a title
WIDTH=500 #setting the wdith of the screen
HEIGHT=500 #setting the height of the screen
ball=Actor("basketball.png")
ball.pos=(50,50)
posx=2
posy=2
bat=Rect((250,450),(100,20))
gameover=False

def draw():
    global gameover
    screen.clear()
    ball.draw()
    screen.draw.filled_rect(bat,"red")
    if gameover==True:
        screen.fill("white")
        screen.draw.text("GAME OVER",(200,200),fontsize=40,color="red")


def update():#allows us to control the robot
    global ball,posx,posy
    global gameover
    if keyboard.left:
        bat.x=bat.x-5
        
    elif keyboard.right:
        bat.x=bat.x+5
    
    ball.x=ball.x+posx
    ball.y=ball.y+posy

    if ball.colliderect(bat):
        posy=-posy
    if ball.right>WIDTH:
        posx=-posx
    if ball.left<0:
        posx=-posx
    if ball.top<0:
        posy=-posy
    if ball.bottom>HEIGHT:
        gameover=True
        









pgzrun.go()
