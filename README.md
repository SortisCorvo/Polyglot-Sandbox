# Polyglot-Sandbox
欢迎！  
这个仓库由 **一大堆** 语言组成！主要是我的 **跨语言瞎折腾现场**，在这里你将会看到：
- `C` 写的核心逻辑
- `Python` 写的界面和胶水
- `JavaScript` 写的编辑器扩展
- `Markdown` 写的一大堆笔记
- 以及一些我也不知道该怎么分类的东西......

**需要注意：** 因为我是一个 **完全的初学者**，所以该仓库之中的 **所有** 代码和笔记都 **仅供参考**，看到不够好的地方不要嘲笑我呜呜呜......  
另外这个仓库的代码基本都是 **能跑就行** 的状态，不要拿去上线（真的会炸）  
接下来我将分文件夹为您介绍！

## 一、gtt-language
这个是我给 **自定义文件格式 `.gtt`** 写的 **VS Code 语言扩展**！  
`.gtt` 是我在另一个仓库（CPP-Sandbox 的 RaylibGame 项目）里自己发明的一种配置文件格式，本来只是游戏用来存数据的，后来写着写着就想，那不如给它做个 **语法高亮 + 重复键检查**，于是就有了这个东西  
这个文件夹是 **C 和 JavaScript 混着用** 的：`JavaScript` 负责和 VS Code 打交道，`C` 负责真正干活（逐行解析、找重复键），两边通过 **标准输入输出** 通信，有点原始但是很好懂  
目前尚且是 ***v0.0.1***，连 `language-configuration.json` 都还没补上，所以括号匹配暂时是坏的（）
#### 笔记列表
  - [package.json 各字段讲解](gtt-language/package.md)
#### 主要结构
  - [扩展清单](gtt-language/package.json)
  - [扩展入口（调 C 后端 + 画红波浪线）](gtt-language/extension.js)
  - [C 写的重复键检查器](gtt-language/gtt.c)
  - [语法高亮定义](gtt-language/syntaxes/gtt.tmLanguage.json)
  - [编译好的检查器（不要手动改这个）](gtt-language/bin/checker.exe)

## 二、mail
这个是我在 **设想一个通信协议** 的文件夹！  
全名是 **Consciousness Lantern Protocol（CLP，意识灯笼协议）**，名字听起来很中二，但内容其实是在认真扯 *寻址分层* 这件事：怎么用一个唯一又难改的 `Light Lock` 当地址，怎么让可以随便改名的 `Username` 和它保持同步，中间还要插一个 `Patrol Layer` 负责牵线......  
目前这个文件夹 **一行业务代码都没有**，只有一堆越写越长的脑内笔记，因为在想明白之前写代码只会重写三遍（
#### 目录
  - [CLP 原始笔记](mail/CLP-raw-notes.md)

## 三、TicTacToe
这个是我用 **两种语言配合** 写的井字棋小游戏！  
思路很朴素：**界面归 Python，规则归 C**。`C` 编译成 `lib.dll` 负责棋盘、落子、判胜负这些纯逻辑，`Python` 用 `pygame` 画棋盘、收鼠标点击，再用 `ctypes` 把两边接起来  
写这个的时候我第一次体会到 **动态语言和静态语言互调** 有多麻烦——每个函数的参数类型、返回类型都得在 `ctypes` 里重新声明一遍，漏一个就会得到莫名其妙的数字或者直接崩掉  
目前是 ***v.1***，能玩，但是有不少小毛病（见下面“已知问题”），所以暂时不做过多描述
#### 已知问题（老实交代）
  - `logic.py` 里的 DLL 路径是 **写死的绝对路径**，换台电脑就跑不起来
  - `function.py` 里加载背景图时把变量名当成字符串传进去了，所以背景其实一直是黑的
  - `assets/red.bmp` 是红色的，但代码里变量叫 `WHITE_IMG`，属于历史遗留命名事故
#### 主要结构
  - [游戏入口主函数](tictactoe/v.1/game.py)
  - [窗口与格子的封装](tictactoe/v.1/function.py)
  - [ctypes 调用 DLL 的绑定层](tictactoe/v.1/logic.py)
  - [C 写的棋局逻辑（导出成 DLL）](tictactoe/v.1/w.tictactoe.c)
  - [编译好的动态库](tictactoe/v.1/lib.dll)

**最后：** 因为我是一个 **完全的初学者**，所以请不要指望这里有什么工程化、单元测试、CI 之类的东西，这个仓库只是一堆 *能跑起来的草稿* 而已，看到奇怪的地方请轻点骂呜呜呜......
