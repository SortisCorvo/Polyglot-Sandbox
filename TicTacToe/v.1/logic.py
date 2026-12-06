import ctypes
import sys
import os

#加载DLL
dll_path = r"D:\\project\\otherproject\\TicTacToe\\lib.dll"
lib = ctypes.CDLL(dll_path)

#设置函数的参数和返回类型
#C是静态类型语言，每个函数参数和返回值都有确定的类型，而Python是动态类型
lib.getcell.argtypes = [ctypes.c_int, ctypes.c_int]
lib.getcell.restype = ctypes.c_char
lib.clear_board.argtypes = []
lib.clear_board.restype = None
lib.inrule.argtypes = [ctypes.c_int, ctypes.c_int]
lib.inrule.restype = ctypes.c_int
lib.move.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char]
lib.move.restype = None
lib.winner.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char]
lib.winner.restype = ctypes.c_char
lib.isfull.argtypes = []
lib.isfull.restype = ctypes.c_int