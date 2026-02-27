@echo off
setlocal
set "SCRIPT_DIR=%~dp0"
set "INDEX_PATH=%SCRIPT_DIR%dashboard\index.html"

echo Setting up Bookmark Dashboard...

:: Create Shortcut on Desktop using PowerShell
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
    "$WshShell = New-Object -ComObject WScript.Shell; ^
     $Desktop = [Environment]::GetFolderPath('Desktop'); ^
     $Shortcut = $WshShell.CreateShortcut(Join-Path $Desktop 'Bookmarks Dashboard.lnk'); ^
     $Shortcut.TargetPath = '%INDEX_PATH%'; ^
     $Shortcut.Description = 'Unified Browser Bookmarks Dashboard'; ^
     $Shortcut.Save()"

echo.
echo SUCCESS: Shortcut "Bookmarks Dashboard" created on your Desktop!
echo.
echo Now extracting your bookmarks...
python "%SCRIPT_DIR%scripts\extract_bookmarks.py"

echo.
echo All set! Double-click the link on your Desktop to open the dashboard.
pause
