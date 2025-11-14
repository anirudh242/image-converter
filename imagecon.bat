@echo off
REM Usage: convert-heic.bat input.heic [output.jpg] [quality]
REM For example: convert-heic.bat IMG_1234.heic result.jpg 40

set "SCRIPT_DIR=C:\Users\Anirudh\Desktop\Coding Projects\heic-jpg"

REM Forward all arguments to the Python script
python "%SCRIPT_DIR%\main.py" %*