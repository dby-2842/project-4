import pygame
import random


pygame.init()
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption('贪吃蛇qq')

GRID_SIZE = 20
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)  # 蛇头颜色
RED = (255, 0, 0)    # 蛇身颜色
BLACK = (0, 0, 0)    # 背景颜色

snake_list = [[100,100],[80,100],[60,100]]
direction = [GRID_SIZE,0]
grow = False

def generate_food():
    while True:
        x = random.randint(0,(screen.get_width()-GRID_SIZE)//GRID_SIZE)*GRID_SIZE
        y = random.randint(0,(screen.get_height()-GRID_SIZE)//GRID_SIZE)*GRID_SIZE
        food_point = [x,y]
        if food_point not in snake_list:
            return food_point
food_point = generate_food()



def direction_change():
    global direction,running
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != [0,GRID_SIZE]:
                direction = [0,-GRID_SIZE]
            elif event.key == pygame.K_DOWN and direction != [0,-GRID_SIZE]:
                direction = [0,GRID_SIZE]
            elif event.key == pygame.K_LEFT and direction != [GRID_SIZE,0]:
                direction = [-GRID_SIZE,0]
            elif event.key == pygame.K_RIGHT and direction != [-GRID_SIZE,0]:
                direction = [GRID_SIZE,0]
    return True

def update_snake():
    global snake_list,food_point,grow
    new_head = [snake_list[0][0]+direction[0],snake_list[0][1]+direction[1]]
    snake_list.insert(0,new_head)

    if new_head == food_point:
        food_point = generate_food()
        grow = True
    else:
        if not grow:
            snake_list.pop()
        grow = False

def check_over_screen():
    head = snake_list[0]
    if head[0] < 0 or head[0] >= 800 or head[1] < 0 or head[1] >= 600:
        return False
    else:
        return True

def check_collision():
    if snake_list[0] in snake_list[1:]:
        return False
    return True

def draw_snake():
    for i, point in enumerate(snake_list):
        color = GREEN if i == 0 else RED  # 头部为绿色，身体为红色
        pygame.draw.rect(screen, color, (point[0], point[1], GRID_SIZE, GRID_SIZE))

def draw_food():
    pygame.draw.circle(screen,(255,255,255),(food_point[0]+GRID_SIZE//2,food_point[1]+GRID_SIZE//2),GRID_SIZE//2)

def main():
    global running
    running = True
    clock = pygame.time.Clock()
    while running:
        if not direction_change():
            running = False

        update_snake()
        if not check_over_screen() or not check_collision():
            running = False

        screen.fill((0,0,0))
        draw_snake()
        draw_food()
        pygame.display.update()
        clock.tick(10)
    pygame.quit()

if __name__ == '__main__':
    main()

"""“if not” 是 Python 中用于判断 “否” 逻辑的条件语句结构，
通常用于检查某个条件是否为 False 或 空值（如 None、空列表、空字符串等）。

条件 = False
if not 条件:
    print("条件为 False，所以这里会执行")
当 条件 为 False 时，not 条件 结果为 True，执行缩进内的代码。
当 条件 为 True 时，not 条件 结果为 False，不执行缩进内的代码。  
data = []  # 空列表
if not data:
    print("数据为空")  # 会执行，因为空列表被视为 False"""

