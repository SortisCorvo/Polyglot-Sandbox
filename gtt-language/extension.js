const vscode = require('vscode');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

let diagnosticCollection;

function activate(context) {
    console.log('GTT Auto-Checker activated (C backend)');

    // 1. 初始化诊断收集器（用来画红波浪线）
    diagnosticCollection = vscode.languages.createDiagnosticCollection('gtt');
    context.subscriptions.push(diagnosticCollection);

    // 2. 定位你的 C 程序编译后的文件
    let exeName = 'checker';
    if (process.platform === 'win32') exeName += '.exe';
    const checkerPath = context.asAbsolutePath(path.join('bin', exeName));

    // 检查文件是否存在，如果不存在提前警告
    if (!fs.existsSync(checkerPath)) {
        vscode.window.showErrorMessage(`找不到 C 检查工具，请将编译好的文件放在: ${checkerPath}`);
    }

    // 3. 核心自动检查函数（喂给 C 程序，并解析结果）
    function runAutoCheck(document) {
        // 只检查 .gtt 文件
        if (document.languageId !== 'gtt') return;
        // 如果找不到 C 程序，就不执行
        if (!fs.existsSync(checkerPath)) return;

        const text = document.getText();
        const diagnostics = [];

        // 启动子进程执行你的 C 程序
        const child = spawn(checkerPath);

        // 把文件内容通过标准输入（stdin）传给 C 程序
        child.stdin.write(text);
        child.stdin.end();

        let output = '';
        let errorOutput = '';

        // 设置超时定时器（5秒），并保存引用以便后面清除
        const timer = setTimeout(() => {
            if (!child.killed) {
                child.kill();
                vscode.window.showErrorMessage('检查超时，已终止');
            }
        }, 5000);

        child.stdout.on('data', (data) => { output += data.toString(); });
        child.stderr.on('data', (data) => { errorOutput += data.toString(); });

        child.on('close', (code) => {
            // 子进程已退出，清除超时定时器，避免误报
            clearTimeout(timer);

            if (code !== 0) {
                console.error('C 程序报错:', errorOutput);
                vscode.window.showErrorMessage(`检查工具执行失败 (错误码 ${code})`);
                return;
            }

            // 解析 C 程序的输出（按行分割）
            const lines = output.split('\n').filter(line => line.trim() !== '');
            
            if (lines.length === 0) {
                // 没有错误 -> 清除之前的红色波浪线
                diagnosticCollection.set(document.uri, []);
                return;
            }

            // 按约定解析 "行号|错误消息"
            lines.forEach(line => {
                const parts = line.split('|');
                if (parts.length >= 2) {
                    const lineNum = parseInt(parts[0]) - 1; // C 里的 1 对应 JS 里的 0
                    const message = parts.slice(1).join('|'); 

                    if (!isNaN(lineNum) && lineNum >= 0 && lineNum < document.lineCount) {
                        const lineText = document.lineAt(lineNum).text;
                        const range = new vscode.Range(
                            new vscode.Position(lineNum, 0),
                            new vscode.Position(lineNum, lineText.length)
                        );
                        const diagnostic = new vscode.Diagnostic(
                            range,
                            message,
                            vscode.DiagnosticSeverity.Error // 红色错误级别
                        );
                        diagnostics.push(diagnostic);
                    }
                }
            });

            // 将诊断结果画到编辑器上（红色波浪线）
            diagnosticCollection.set(document.uri, diagnostics);

            // 右下角弹窗提示
            if (diagnostics.length > 0) {
                vscode.window.showWarningMessage(`⚠️ 发现 ${diagnostics.length} 个重复键，请查看问题面板`);
            }
        });

        // 如果子进程启动失败，也要清除定时器
        child.on('error', (err) => {
            clearTimeout(timer);
            vscode.window.showErrorMessage(`启动检查工具失败: ${err.message}`);
        });
    }

    // 4. 注册各种自动触发事件

    // 事件 A：切换活动编辑器（点击文件标签页）时自动检查
    context.subscriptions.push(
        vscode.window.onDidChangeActiveTextEditor(editor => {
            if (editor) runAutoCheck(editor.document);
        })
    );

    // 事件 B：保存文件（Ctrl+S）时自动检查
    context.subscriptions.push(
        vscode.workspace.onDidSaveTextDocument(doc => {
            runAutoCheck(doc);
        })
    );

    // 事件 C：手动命令（保留，以防自动失效时手动执行）
    context.subscriptions.push(
        vscode.commands.registerCommand('gtt.checkDuplicates', () => {
            const editor = vscode.window.activeTextEditor;
            if (editor) {
                runAutoCheck(editor.document);
            } else {
                vscode.window.showInformationMessage('没有打开的文件');
            }
        })
    );

    // 事件 D：刚激活扩展时，自动检查当前打开的文件
    const activeEditor = vscode.window.activeTextEditor;
    if (activeEditor) runAutoCheck(activeEditor.document);

    console.log('GTT Auto-Checker is ready!');
}

function deactivate() {
    if (diagnosticCollection) {
        diagnosticCollection.clear();
        diagnosticCollection.dispose();
    }
}

exports.activate = activate;
exports.deactivate = deactivate;