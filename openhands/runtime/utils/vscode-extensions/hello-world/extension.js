const vscode = require('vscode');

function activate(context) {
    let disposable = vscode.commands.registerCommand('vibengineering-hello-world.helloWorld', function () {
        vscode.window.showInformationMessage('Hello from Vibengineering!');
    });

    context.subscriptions.push(disposable);
}

function deactivate() {}

module.exports = {
    activate,
    deactivate
}
