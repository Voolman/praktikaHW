@echo off
setlocal
set "PYTHONPATH=%~dp0src;%PYTHONPATH%"
py "%~dp0src\main.py" %*
