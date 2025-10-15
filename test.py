import pygame
import random

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("tanchishe")
GRID_SIZE = 20
direction = (GRID_SIZE,0)
red = (255,0,0)
white = (255,255,255)
black = (0,0,0)
green = (0,255,0)
snake_list = [[100,100],[80,100],[60,100]]
grow = False
score = 0

def generate_food():
    x = random.randint(0,(800 - GRID_SIZE) // GRID_SIZE) * GRID_SIZE
    y = random.randint(0,(600 - GRID_SIZE)// GRID_SIZE) * GRID_SIZE
    food = [x,y]
    if food not in snake_list:
        return food

food_point = generate_food()


running = True
while running:
    clock = pygame.time.Clock()
    screen.fill(black)
    # pygame.event.get() 获取当前所有待处理的事件（如键盘按键、鼠标点击等）。
    # 遍历这些事件，对每个事件进行处理。
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0,GRID_SIZE):
                direction = (0,-GRID_SIZE)
            if event.key == pygame.K_DOWN and direction != (0,-GRID_SIZE):
                direction = (0,GRID_SIZE)
            if event.key == pygame.K_LEFT and  direction != (GRID_SIZE,0):
                direction = (-GRID_SIZE,0)
            if event.key == pygame.K_RIGHT and  direction != (GRID_SIZE,0):
                direction = (GRID_SIZE,0)
            # 按ESC键退出游戏
            if event.key == pygame.K_ESCAPE:
                running = False
    new_head = [snake_list[0][0] + direction[0],snake_list[0][1] + direction[1]]
    snake_list.insert(0, new_head)

    if new_head == food_point:
        grow = True
        score += 10
        food_point = generate_food()
    else:
        snake_list.pop()

    if new_head in snake_list[1:]:
        running = False

    if new_head[0] < 0 or new_head[0] >= 800 or new_head[1] < 0 or new_head[1] >= 600:
        running = False

    for i,snake in enumerate(snake_list):
        color = green
        if i == 0:
            color = red
        pygame.draw.rect(screen, color, (snake[0],snake[1],GRID_SIZE,GRID_SIZE))

    pygame.draw.circle(screen, white, (food_point[0]+GRID_SIZE//2,food_point[1]+GRID_SIZE//2) ,GRID_SIZE//2)

    #显示分数
    # font = pygame.font.Font("freesansbold.ttf", 20)
    # score_text = font.render(f"Score:{score}",True,white)
    font = pygame.font.SysFont("SimHei", 20)  # 使用支持中文的字体
    score_text = font.render(f"分数:{score}", True, white)
    screen.blit(score_text,(10,10))
    # 更新屏幕
    pygame.display.update()
    # 控制游戏速度
    clock.tick(10)


#游戏结束画面
font = pygame.font.SysFont("SimHei", 20)
game_over_text = font.render(f"游戏结束！！", True, white)
final_score_text = font.render(f"最终分数:{score}", True, white)
screen.blit(game_over_text,(200,200))
screen.blit(final_score_text,(400,200))
# 更新屏幕
pygame.display.update()

#等待用户退出
waiting = True
while waiting:
    #pygame.event.get() 获取当前所有待处理的事件（如键盘按键、鼠标点击等）。
    #遍历这些事件，对每个事件进行处理。
    for event in pygame.event.get():

        if event.type == pygame.QUIT or event.type == pygame.KEYDOWN:
            waiting = False
     #检查当前事件的类型：
    # pygame.QUIT：用户点击窗口的关闭按钮（×）。
    # pygame.KEYDOWN：用户按下任意键盘按键。
    # 如果检测到这两种事件之一，将 waiting 设置为 False。
    # 这会导致外层的 while 循环在下一次检查条件时终止，从而退出游戏。

print(f"游戏介绍，最终分数:{score}")
pygame.quit()


