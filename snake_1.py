import pygame
import random



#初始化游戏
pygame.init()
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("贪吃蛇小游戏")
clock = pygame.time.Clock()

#游戏参数
GRID_SIZE = 20    #网格大小
SPEED = 10        #游戏速度

#蛇的初始状态
snake_list = [[100,100],[80,100],[60,100]]   #初始长度为3
direction = [GRID_SIZE,0]   #初始方向 向右
grow = False   #是否需要增长

#食物的初始化（确保食物在网格上） generate 生成
def generate_food():
    while True:
        x = random.randint(1,(800-GRID_SIZE)//GRID_SIZE) * GRID_SIZE
        y = random.randint(1, (600 - GRID_SIZE) // GRID_SIZE) * GRID_SIZE
        food = [x,y]
        if food not in snake_list:
            return food
food_point = generate_food()

#游戏主循环
running = True
while running:
    #小窗口填充颜色
    screen.fill((255,255,255))
    #事件处理
    for event in pygame.event.get():
        # 当用户点击窗口关闭按钮时，退出游戏
        if event.type == pygame.QUIT:
            running = False
        #判断按键是否按下
        elif event.type == pygame.KEYDOWN:
            #再判断按下的按钮是什么类型
            if event.key == pygame.K_UP and direction != [0,GRID_SIZE]:
                direction = [0,-GRID_SIZE]
            elif event.key == pygame.K_DOWN and direction != [0,-GRID_SIZE]:
                direction = [0,GRID_SIZE]
            elif event.key == pygame.K_LEFT and direction != [GRID_SIZE,0]:
                direction = [-GRID_SIZE,0]
            elif event.key == pygame.K_RIGHT and direction != [-GRID_SIZE,0]:
                direction = [GRID_SIZE,0]
    #移动蛇
    new_head = [snake_list[0][0]+direction[0],snake_list[0][1]+direction[1]]
    snake_list.insert(0,new_head)   #添加新头部 在snake_list列表中的首个元素前再添加一个元素 变为头部

    #边界检测
    if (new_head[0] < 0 or new_head[0] >= 800 or new_head[1] <0 or new_head[1] >= 600):
        running = False

    #碰撞检测（是否吃到食物）
    if new_head == food_point:    #吃到食物
        grow = True  #标记增长
        food_point = generate_food()  #重新生成食物 调用函数
    else:     #没吃到
        snake_list.pop()   #删除尾部   删除列表中的最后一个元素

    #自身碰撞检测
    if new_head in snake_list[1:]:
        running = False

    # 绘制蛇  enumerate 函数用于遍历 snake_list 并同时获取元素的索引和值。这个函数在处理需要知道元素位置的列表遍历时非常有用。
    for i, point in enumerate(snake_list):
        color = (0, 255, 0)  # 绿色身体
        if i == 0:
            color = (0, 0, 255)  # 蓝色头部
        pygame.draw.rect(screen, color, [point[0], point[1], GRID_SIZE, GRID_SIZE])#point[0] 和 point[1] 是矩形左上角的坐标。GRID_SIZE 是矩形的宽度和高度（蛇身方块的大小）。

    #绘制食物
    pygame.draw.circle(screen, (255,0,0),[food_point[0]+ GRID_SIZE // 2 , food_point[1]+ GRID_SIZE // 2] ,GRID_SIZE // 2)
    # 更新显示
    pygame.display.update()
    clock.tick(SPEED)
print("游戏结束！！！")
pygame.quit()

"""    
pygame.draw.circle(screen, (255,0,0),[food_point[0] + GRID_SIZE // 2, food_point[1] + GRID_SIZE // 2],GRID_SIZE // 2)
        screen：游戏窗口的 Surface 对象
        (255, 0, 0)：红色，表示食物颜色
        [food_point[0] + GRID_SIZE//2, food_point[1] + GRID_SIZE//2]：圆心坐标
        GRID_SIZE//2：圆的半径
为什么需要偏移？
    食物位置的表示：
        food_point 是食物的左上角坐标（例如 [100, 100]），这是蛇碰撞检测的参考点。
        但圆形的 pygame.draw.circle() 需要圆心坐标。
    居中显示：
        通过 + GRID_SIZE//2 将圆心从左上角偏移到正方形网格的中心。
        例如，当 GRID_SIZE = 20 时，food_point=[100,100] 的圆心会被计算为 [110, 110]。
"""

