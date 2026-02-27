@echo off
set "SCRIPT_DIR=%~dp0"
echo Refreshing bookmarks...
python "%SCRIPT_DIR%scripts\extract_bookmarks.py"
echo Done!
timeout /t 3
