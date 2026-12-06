一、整体结构
{
    "name": "game-Text",
    "displayName": "GTT Duplicate Checker",
    ...
}
1. name
扩展的**内部唯一标识符**，全部小写，用于npm包名和VSCode内部识别。这里叫 “game-Text”
2. displayName
在 VS Code 扩展市场里**显示给用户的名字**，可以包含空格和大小写，这里叫 “GTT Duplicate Checker”
3. description
扩展的简短描述，会显示在扩展列表里，这里说明是“检查 .gtt 文件中的重复键”
4. version
扩展的版本号（遵循语义化版本），这里是 `0.0.1`，表示开发早期

二、engines
"engines": {
    "vscode": "^1.105.0"
}
指定该扩展**兼容的 VS Code 版本**。`^1.105.0` 表示需要 VS Code 1.105.0 或更高版本（但小于 2.0.0）。如果用户装的 VS Code 太老，扩展会提示不兼容

三、categories
"categories": ["Linters"]
告诉 VS Code 这个扩展属于哪一类。“Linters”表示它是一个**代码检查工具**，安装后会在扩展面板里显示在“Linters”分类下

四、main
"main": "./extension.js"
指定扩展的**入口文件**。当 VS Code 启动这个扩展时，会加载并执行extension.js。这个文件里通常包含activate和deactivate函数，负责注册命令、监听事件等

五、contributes（贡献点）—— 最核心的部分
contributes定义了扩展**向 VS Code 添加了什么功能**。这里写了三种贡献：
1. 命令（Commands）
"commands": [
    {
        "command": "gtt.checkDuplicates",
        "title": "GTT: Check Duplicate Keys"
    }
]
- 注册了一个命令，ID是gtt.checkDuplicates
- 用户在命令面板（Ctrl+Shift+P）里输入GTT: Check Duplicate Keys就能触发这个命令
- 这个命令的**实际逻辑**要在extension.js里通过vscode.commands.registerCommand实现，否则命令注册了但没反应
2. 语言定义（Languages）
"languages": [
    {
        "id": "gtt",
        "extensions": [".gtt"],
        "configuration": "./language-configuration.json"
    }
]
- 告诉 VS Code 存在一种新语言，内部ID是gtt
- 所有.gtt文件会被自动识别为gtt语言
- configuration指向一个文件（language-configuration.json），这个文件可以定义该语言的**括号匹配、注释、自动缩进**等行为（比如花括号配对、行注释符号等）
3. 语法高亮（Grammars）
"grammars": [
    {
        "language": "gtt",
        "scopeName": "source.gtt",
        "path": "./syntaxes/gtt.tmLanguage.json"
    }
]
- 为gtt语言提供**语法高亮**。
- scopeName是 TextMate 语法作用域名称，通常固定格式为source.<语言id>
- path指向一个**TextMate 语法文件**（.tmLanguage.json），该文件用正则表达式定义哪些文本应该被高亮成什么颜色（如关键字、字符串、注释等）

六、其他没写但常见的字段
- activationEvents：指定扩展在什么条件下激活（比如打开.gtt文件时）
- repository、license等：用于发布到扩展市场