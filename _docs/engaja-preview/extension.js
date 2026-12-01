const vscode = require('vscode');

function activate(context) {
    // 1. Registrar o comando
    let disposable = vscode.commands.registerCommand('engaja.processarMidia', function () {
        vscode.window.showInformationMessage('Engaja: Iniciando processamento de mídia...');

        const workspacePath = vscode.workspace.workspaceFolders ? vscode.workspace.workspaceFolders[0].uri.fsPath : "E:\\Engaja-Central";
        const scriptPath = workspacePath + "\\processar_midia.py";

        const terminal = vscode.window.createTerminal("Engaja Media");
        terminal.show();
        terminal.sendText(`python "${scriptPath}"`);
    });

    context.subscriptions.push(disposable);

    // 2. Criar o botão na Barra de Status (Inferior)
    let statusBarButton = vscode.window.createStatusBarItem(vscode.StatusBarAlignment.Left, 100);
    statusBarButton.command = 'engaja.processarMidia';
    statusBarButton.text = "$(mic) Transcrever Mídia";
    statusBarButton.tooltip = "Clique para abrir o processador de áudio e vídeo da Engaja Central";
    statusBarButton.show();

    context.subscriptions.push(statusBarButton);
}

function deactivate() {}

exports.activate = activate;
exports.deactivate = deactivate;
