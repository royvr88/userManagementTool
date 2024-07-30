@echo off

set scriptName=app.py
set baseFolder=D:\Python scripts USD\4 Productie\userManagementTool
set condaEnv=nop_Productie

cd "%baseFolder%"

if NOT %condaEnv%=="" (call conda activate %condaEnv% )

python %scriptName% 
