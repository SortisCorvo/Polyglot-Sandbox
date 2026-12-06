import pygame
import logic
import function
import sys

pygame.init ()

# 在文件开头，初始化之后加载图片
try:
    BLACK_IMG = pygame.image.load(function.resource_path("assets/black.bmp"))
    WHITE_IMG = pygame.image.load(function.resource_path("assets/red.bmp"))
    # 缩放图片到格子大小（51x51）
    BLACK_IMG = pygame.transform.scale(BLACK_IMG, (51, 51))
    WHITE_IMG = pygame.transform.scale(WHITE_IMG, (51, 51))
except pygame.error as e:
    print(f"图片加载失败: {e}")
    sys.exit(1)

def cell_image(screen, board_grid):
    for idx, rect in enumerate(board_grid.cells):
        row = idx // 3
        col = idx % 3
        piece_char = logic.lib.getcell(row, col)
        if piece_char == b'X':
            screen.blit(BLACK_IMG, BLACK_IMG.get_rect(center=rect.center))
        elif piece_char == b'O':
            screen.blit(WHITE_IMG, WHITE_IMG    .get_rect(center=rect.center))
        # 注意：getcell 返回的是字节串，所以直接比较 b'X'，不需要 decode

def main ():
    #创建背景和格子对象
    bg = function.background_mode ()
    grid = function.boardgrid (scale_factor = 3)

    #初始化棋盘
    logic.lib.clear_board ()

    #当前玩家
    current_player = b'X'

    clock = pygame.time.Clock ()
    running = True

    while running:
        #事件处理
        for event in pygame.event.get ():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                #获得鼠标点击坐标
                mouse_x, mouse_y = event.pos
                cell = grid.incell (mouse_x, mouse_y)
                if cell is not None:
                    row, col = cell
                    #检查落子是否合法
                    if logic.lib.inrule (row, col):
                        #落子
                        logic.lib.move (row, col, current_player)
                        winner = logic.lib.winner (row, col, current_player)
                        if winner != b' ':
                            print (f"Player {winner.decode ()} is victory!")
                            #清空棋盘继续
                            logic.lib.clear_board ()
                        elif logic.lib.isfull ():
                            print ("Draw!")
                            logic.lib.clear_board ()
                        else:
                            #切换玩家
                            current_player = b'O' if current_player == b'X' else b'X'
                    else:
                        print ("Invalid move.")
                else:
                    print ("Clicked outside the chessboard.")
        #绘制背景（每次循环都要重新绘制）
        bg.screen.blit (bg.scaled_image, (0,0))

        #绘制棋子
        function.cell_image (bg.screen, grid)

        #刷新屏幕
        pygame.display.flip ()
        clock.tick (60)
    
    pygame.quit ()
    sys.exit ()

if __name__ == '__main__':
    main ()
