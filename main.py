import pgzrun,random
HEIGHT = 500
WIDTH = 800



CENTER = (WIDTH/2,HEIGHT/2)
FINAL_LEVEL = 6
START_SPEED = 10
ITEMS = ["bag","battery","bottle","chips"]

game_over = False
game_complete = False
current_level = 1

items = []
animation = []

score = 0


def draw():
    screen.clear()
    screen.blit("natureimg",(-200,0))
    screen.draw.text(str(score),topleft=(50,50),fontsize = 25)
    if game_over:
        message("YOU LOSE","try again")
    elif game_complete:
        message("YOU WIN","congrats!")
    else:
        for item in items:
            item.draw()


def update():
    global items
    if not items:
        items = make_items(current_level)




def make_items(level):
    item_names = ["paper"]+[random.choice(ITEMS) for _ in range(level)]
    new__item = [Actor(name+"img") for name in item_names]
    gap = WIDTH/(len(new__item)+1)
    random.shuffle(new__item)
    for i,item in enumerate(new__item):
        item.x = (i+1)*gap
        item.anchor=("center","bottom")


        anim = animate(
            item,
            duration = START_SPEED-current_level,
            y=HEIGHT,
        )
        animation.append(anim)
    return new__item
 
def game_over_fun():
    global game_over
    game_over = True

def on_mouse_down(pos):
    for item in items:
        if item.collidepoint(pos):
            if "paper" in item.image:
                game_complete_fun()
            else:
                game_over_fun()
                
def game_complete_fun():
    global game_complete,FINAL_LEVEL,current_level,score
    for anim in animation:
        anim.stop()
    if current_level  == FINAL_LEVEL:
        game_complete = True
    else:
        current_level += 1 
        score += 1
        items.clear()
        animation.clear()

def message(title,subtitle):
    screen.draw.text(title,center=CENTER,fontsize = 50,color = "black")
    screen.draw.text(subtitle,center=(CENTER[0],CENTER[1]+40),fontsize = 20,color = "black")





pgzrun.go()