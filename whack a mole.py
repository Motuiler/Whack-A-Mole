import pgzrun
import random

WIDTH=800
HEIGHT=500
TITLE='Whack-A-Mole'

mole=Actor('mole')
mole.x=random.randint(50,WIDTH-50)
mole.y=random.randint(90,HEIGHT-50)
hammer=Actor('hammer')

score=0
gameover=False

def draw():
    if not gameover:
        screen.blit('grass',(0,0))
        mole.draw()
        hammer.draw()
        screen.draw.text('Whack-A-Mole',center=(WIDTH/2,20),fontsize=50,color='red')
        screen.draw.text(f"Score:{score}",center=(WIDTH/10,10),fontsize=35,color='white')
    else:
        screen.blit('gameover',(0,0))
        screen.draw.text(f"Your final score is {score}",center=(WIDTH/2,20),fontsize=35,color='white')

def timeup():
    global gameover
    gameover=True

def on_mouse_move(pos):
    hammer.pos=pos

def on_mouse_down(pos):
    global score
    print(pos)
    if not gameover:
        if mole.collidepoint(pos):
            mole.x=random.randint(50,WIDTH-50)
            mole.y=random.randint(90,HEIGHT-50)
            score=score+1
        else:
            score=score-1
    
clock.schedule(timeup,60)

pgzrun.go()
