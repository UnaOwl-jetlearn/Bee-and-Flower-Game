import pgzrun 
import random

WIDTH = 600
HEIGHT = 500

player = Actor("bee.png")
player.pos = (300,300)

flowerimage = Actor("flower.png")
flowerimage.pos = (500,389)

score = 0

def draw():
    screen.blit("background.png", (0,0))

    flowerimage.draw()
    player.draw()

    screen.draw.text("Score:"+ str(score), (10,10))

def update():
    global score

    if keyboard.left:
        player.x -= 2
        
    elif keyboard.right:
        player.x += 2
    
    elif keyboard.up:
        player.y -= 2

    elif keyboard.down:
        player.y += 2

    flower_collected = player.colliderect(flowerimage)
    if flower_collected:
        a = random.randint(10,590)
        b = random.randint(10,490)

        flowerimage.x = a
        flowerimage.y = b

        score = score + 10





pgzrun.go()