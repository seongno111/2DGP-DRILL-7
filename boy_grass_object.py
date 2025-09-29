from pico2d import *
import random

class Grass:
    def __init__(self): # 생성자 함수에서 초기화 진행
        # grass 객채의 속설 정의, 초기화
        self.image = load_image('grass.png')

    def draw(self):
        self.image.draw(400,30)

    def update(self):
        pass


def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False



open_canvas()


class Boy:
    def __init__(self):
        self.image = load_image('run_animation.png')
        self.x = random.randint(100,700)
        self.frame = random.randint(0,7)
    def draw(self):
        self.image.clip_draw(self.frame*100,0,100,100,self.x,90)
    def update(self):
        self.x += 5
        self.frame = (self.frame+1)%8

class Zombie:
    def __init__(self):
        self.x, self.y = 100, 170
        self.frame = 0
        self.image = load_image('zombie_run_animation.png')
    def update(self):
        self.frame = (self.frame+1)%10
        self.x += 5
    def draw(self):
        frame_width = self.image.w // 10
        frame_height = self.image.h
        self.image.clip_draw(self.frame * frame_width, 0, frame_width, frame_height, self.x, self.y, frame_width//2, frame_height//2)

class big_Ball:
    def __init__(self):
        self.x, self.y = random.randint(20,780), 599
        self.image = load_image('ball41x41.png')
        self.speed = random.randint(5,20)
    def draw(self):
        self.image.draw(self.x, self.y)

    def update(self):
        self.y -= self.speed
        if self.y < 75:
            self.y = 75
    pass


class small_Ball:
    def __init__(self):
        self.x, self.y = random.randint(20,780), 599
        self.image = load_image('ball21x21.png')
        self.speed = random.randint(5,20)
    def draw(self):
        self.image.draw(self.x, self.y)
    def update(self):
        self.y -= self.speed
        if self.y < 65:
            self.y = 65
    pass


def reset_world():
    global running
    global world # world list

    world = [] #하나도 객체가 없는 월드
    running = True

    grass = Grass()
    world.append(grass)
    team = [Boy() for _ in range(11)]
    world += team
    zombie = Zombie()
    world.append(zombie)
    big_balls = [big_Ball() for _ in range(10)]
    small_balls = [small_Ball() for _ in range(10)]
    world += big_balls
    world += small_balls

#게임 로직
def update_world():
    #월드에 있는 객체들을 업데이트 한다
    for game_object in world:
        game_object.update()



def render_world():
    #월드에 객체들을 그린다
    clear_canvas()
    for game_object in world:
        game_object.draw()
    update_canvas()

reset_world()

while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)

close_canvas()
