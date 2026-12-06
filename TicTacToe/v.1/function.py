import pygame
import sys
import logic
pygame.init ()

import sys
import os

def resource_path(relative_path):
    """获取资源的绝对路径，兼容开发环境和打包后的 exe"""
    if hasattr(sys, '_MEIPASS'):
        # 打包后的临时目录
        base_path = sys._MEIPASS
    else:
        # 开发环境当前目录
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

try:
    BLACK_IMG = pygame.image.load('assets/black.bmp')
    WHITE_IMG = pygame.image.load('assets/red.bmp')
    # 缩放到合适大小
    BLACK_IMG = pygame.transform.scale(BLACK_IMG, (51, 51))
    WHITE_IMG = pygame.transform.scale(WHITE_IMG, (51, 51))
except pygame.error as e:
    print(f"图片加载失败: {e}")
    sys.exit(1)   # 退出程序，避免后续错误

class background_mode:
    #负责创建窗口并加载背景图片
    def __init__ (self):
        #加载背景图片 
        self.screen = pygame.display.set_mode ((300,300))
        bg_path = resource_path ("assets/basic.png")
        background = pygame.image.load ("bg_path")
        self.scaled_image = pygame.transform.scale (background, (300,300))
        self.screen.blit (self.scaled_image, (0,0))
        pygame.display.set_caption ("TicTacToe game")

class boardgrid:
    #创建格子并缩放
    def __init__ (self, scale_factor = 3):
        self.scale = scale_factor
        raw_coords = [
            (25,21),(45,21),(65,21),
            (25,42),(45,42),(65,42),
            (25,63),(45,63),(65,63)
        ]
        self.cells = []
        for (x,y) in raw_coords:
            rect = pygame.Rect(
                x * self.scale,
                y * self.scale,
                17 * self.scale,
                17 * self.scale
            )
            self.cells.append (rect)
    def incell (self, x, y):
        #判断鼠标点击是否在有效范围内
        for idx, rect in enumerate (self.cells):
            if rect.collidepoint (x,y):
                row = idx // 3
                col = idx % 3
                return (row, col)
        return None

def get_mouse (self):
    #获得鼠标输入的坐标
    for event in pygame.event.get ():
        if event.type == pygame.MOUSEBUTTONDOWN:
            ip = event.pos
            return ip

def cell_image(screen, board_grid):
    for idx, rect in enumerate(board_grid.cells):
        row = idx // 3
        col = idx % 3
        piece_char = logic.lib.getcell(row, col)   # 返回字节串 b'X', b'O', b' '
        if piece_char == b'X':
            screen.blit(BLACK_IMG, BLACK_IMG.get_rect(center=rect.center))
        elif piece_char == b'O':
            screen.blit(WHITE_IMG, WHITE_IMG.get_rect(center=rect.center))
        # 空格子不绘制
