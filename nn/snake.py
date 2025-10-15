import pygame
import random
import copy

#蛇   可能是多个点
snake_list = [[10,10]]


# 上下左右移动
move_up = False
move_down = True
move_left = False
move_right = False

#食物  点  随机的   (点不能有一半不显示)
food_point = [random.randint(10,790),random.randint(10,590)]

"""初始化游戏"""
pygame.init()
#fps 刷新帧率
clock = pygame.time.Clock()
#设置屏幕大小
screen = pygame.display.set_mode((800,600))
#绘制标题
pygame.display.set_caption("贪吃蛇小游戏")

"""进入游戏，玩游戏"""
running = True
while running:
    #设置fps为20   （化静为动）
    clock.tick(20)
    #绘制屏幕的颜色  白色
    screen.fill([255,255,255])

    #用键盘控制移动方向
    for event in pygame.event.get():
        #先判断按键是否按下
        if event.type == pygame.KEYDOWN:
            #再判断按键是什么类型的
            if event.key == pygame.K_UP:
                move_up = True
                move_down = False
                move_left = False
                move_right = False

            if event.key == pygame.K_DOWN:
                move_up = False
                move_down = True
                move_left = False
                move_right = False

            if event.key == pygame.K_LEFT:
                move_up = False
                move_down = False
                move_left = True
                move_right = False

            if event.key == pygame.K_RIGHT:
                move_up = False
                move_down = False
                move_left = False
                move_right = True



    #绘制食物
    food_rect = pygame.draw.circle(screen,[255,0,0],food_point,10,0)
    #绘制蛇  snake_rect  蛇的身子
    snake_rect = []
    for snake_point in snake_list:
        snake_rect_point = pygame.draw.circle(screen,[255,0,0],snake_point,10,0)
        snake_rect.append(snake_rect_point)
        #检测碰撞，吃掉食物
        if food_rect.collidepoint(snake_point):
            #蛇吃掉食物，增加一个点
            snake_list.append(food_point)
            #重新绘制食物  先绘制点 再绘制样式
            food_point = [random.randint(10, 790), random.randint(10, 590)]
            food_rect = pygame.draw.circle(screen, [255, 0, 0], food_point, 10, 0)
            break



    """ 让蛇动起来"""
    #蛇的长度
    pos = len(snake_list) - 1

    #移动身子
    while pos > 0:
        snake_list[pos] = copy.deepcopy(snake_list[pos - 1])
        pos -= 1

    #蛇头单独处理
    #更改蛇头的位置
    if move_up:
        snake_list[pos][1] = snake_list[pos][1] - 10
        if snake_list[pos][1] < 0:
            # snake_list[pos][1] = 600
            break
    if move_down:
        snake_list[pos][1] = snake_list[pos][1] + 10
        if snake_list[pos][1] > 600:
            # snake_list[pos][1] = 0
            break

    if move_left:
        snake_list[pos][0] = snake_list[pos][0] - 10
        if snake_list[pos][0] < 0:
            # snake_list[pos][0] = 800
            break

    if move_right:
        snake_list[pos][0] = snake_list[pos][0] + 10
        if snake_list[pos][0] > 800:
            # snake_list[pos][0] = 0
            break

    #如果蛇撞到自己 结束游戏
    # head_rect = snake_rect[0]
    # count = len(snake_rect)
    # while count > 1:
    #     #colliderect 矩形碰撞
    #     if head_rect.colliderect(snake_rect[count-1]):
    #         running = False
    #     count -= 1



    #将绘制的内容显示出来
    pygame.display.update()
print("游戏结束！！")
pygame.quit()










