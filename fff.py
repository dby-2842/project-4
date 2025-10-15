# import pygame
# import random
#
# # 初始化游戏
# pygame.init()
# screen = pygame.display.set_mode((800, 600))
# pygame.display.set_caption("贪吃蛇小游戏")
# clock = pygame.time.Clock()
#
# # 游戏参数
# GRID_SIZE = 20  # 网格大小
# SPEED = 10  # 游戏速度
#
# # 蛇的初始状态
# snake_list = [[100, 100], [80, 100], [60, 100]]  # 初始长度为3
# direction = [GRID_SIZE, 0]  # 初始向右移动
# grow = False  # 是否需要增长
#
#
# # 食物初始化（确保在网格上）
# def generate_food():
#     while True:
#         x = random.randint(1, (800 - GRID_SIZE) // GRID_SIZE) * GRID_SIZE
#         y = random.randint(1, (600 - GRID_SIZE) // GRID_SIZE) * GRID_SIZE
#         food = [x, y]
#         if food not in snake_list:
#             return food
#
#
# food_point = generate_food()
#
# # 游戏主循环
# running = True
# while running:
#     screen.fill((255, 255, 255))
#
#     # 事件处理
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
#         elif event.type == pygame.KEYDOWN:
#             # 方向控制（防止180度转向）
#             if event.key == pygame.K_UP and direction != [0, GRID_SIZE]:
#                 direction = [0, -GRID_SIZE]
#             elif event.key == pygame.K_DOWN and direction != [0, -GRID_SIZE]:
#                 direction = [0, GRID_SIZE]
#             elif event.key == pygame.K_LEFT and direction != [GRID_SIZE, 0]:
#                 direction = [-GRID_SIZE, 0]
#             elif event.key == pygame.K_RIGHT and direction != [-GRID_SIZE, 0]:
#                 direction = [GRID_SIZE, 0]
#
#     # 移动蛇
#     new_head = [snake_list[0][0] + direction[0], snake_list[0][1] + direction[1]]
#     snake_list.insert(0, new_head)  # 添加新头部
#
#     # 边界检测
#     if (new_head[0] < 0 or new_head[0] >= 800 or
#             new_head[1] < 0 or new_head[1] >= 600):
#         running = False
#
#     # 碰撞检测（吃到食物）
#     if new_head == food_point:
#         grow = True  # 标记需要增长
#         food_point = generate_food()  # 重新生成食物
#     else:
#         # 如果没吃到食物，移除尾部
#         snake_list.pop()
#
#     # 自身碰撞检测
#     if new_head in snake_list[1:]:
#         running = False
#
#     # 绘制蛇
#     for i, point in enumerate(snake_list):
#         color = (0, 255, 0)  # 绿色身体
#         if i == 0:
#             color = (0, 0, 255)  # 蓝色头部
#         pygame.draw.rect(screen, color, [point[0], point[1], GRID_SIZE, GRID_SIZE])
#
#     # 绘制食物
#     pygame.draw.circle(screen, (255, 0, 0),
#                        [food_point[0] + GRID_SIZE // 2, food_point[1] + GRID_SIZE // 2],
#                        GRID_SIZE // 2)
#
#     # 更新显示
#     pygame.display.update()
#     clock.tick(SPEED)
#
# print("游戏结束！！")
# pygame.quit()