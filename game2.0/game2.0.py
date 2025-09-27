import pgzrun
import random
import time
HEIGHT=650
WIDTH=650
bee2=Actor("bee2")
bee=Actor("bee")
flower=Actor("flower")

flower.pos=(200,200)
bee2.pos=(100,100)
score=0
score2=0
game_over= False
def draw():
    screen.fill("blue")
    bee.draw()
    bee2.draw()
    flower.draw()
    screen.draw.text("player1:"+str(score),topleft=(10,10),color="white",fontsize=20)
    screen.draw.text("player2:"+str(score2),topright=(580,10),color="white",fontsize=20)
    if game_over:
       if score>score2:
            screen.fill("green")
            screen.draw.text("yayyy player1 won:whth the score" +str(score),midtop=(WIDTH/2,20),color="red",fontsize=40)
       else:    
             screen.fill("light blue")
             screen.draw.text("well done player 2: with the score"+str(score2),midtop=(WIDTH/2,20),color="red",fontsize=40)
def place_flower ():
   flower.x =random.randint (70, (WIDTH-70) )
   flower.y = random.randint (70, (HEIGHT-70))

def time_up () :
   global game_over
   game_over = True

def update () :
   global score
   global score2

   if keyboard.left:
      bee. x = bee.x - 2
   if keyboard.right:
       bee.x=bee.x+2  
   
   if keyboard.up:
      bee. y = bee. y - 2
    
   if keyboard.down:
      bee.y = bee.y + 2
    

 
   if keyboard.a:
      bee2. x = bee2.x - 2
   if keyboard.d:
       bee2.x=bee2.x+2  
   
   if keyboard.w:
      bee2. y = bee2. y - 2
    
   if keyboard.s:
      bee2.y = bee2.y + 2
    

      
   flower_collected = bee.colliderect(flower)
 
   if flower_collected:
     score = score + 10
     place_flower ()
   
   flower_collected2= bee2.colliderect(flower)
   if flower_collected2:
     score2 = score2 + 10
     place_flower ()

clock.schedule(time_up, 60.0)


pgzrun.go()
 

 
