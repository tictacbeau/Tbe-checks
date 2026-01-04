Set objShell = CreateObject("WScript.Shell")
Set objFSO = CreateObject("Scripting.FileSystemObject")

' Get the directory where this script is located
strScriptPath = objFSO.GetParentFolderName(WScript.ScriptFullName)

' Change to the script directory
objShell.CurrentDirectory = strScriptPath

' Check if virtual environment exists
strVenvPath = strScriptPath & "\venv\Scripts\python.exe"
strLauncherPath = strScriptPath & "\launcher.py"

If objFSO.FileExists(strVenvPath) Then
    ' Use virtual environment Python
    objShell.Run """" & strVenvPath & """ """ & strLauncherPath & """", 0, False
ElseIf objFSO.FileExists(strLauncherPath) Then
    ' Use system Python
    objShell.Run "python """ & strLauncherPath & """", 0, False
Else
    MsgBox "Error: launcher.py not found!" & vbCrLf & "Path: " & strLauncherPath, vbCritical, "Check Parser Error"
End If
