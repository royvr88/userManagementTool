@echo off

set scriptName=backupUserMT.py
set baseFolder=D:\Python scripts USD\4 Productie\userManagementTool
set condaEnv=nop_Productie

For /f "tokens=2-4 delims=- " %%a in ('date /t') do (set mydate=%%c-%%b-%%a)

set HH=%TIME: =0%
set HH=%HH:~0,2%
set MI=%TIME:~3,2%
set SS=%TIME:~6,2%
set FF=%TIME:~9,2%


cd "%baseFolder%"

set rndm=%random%%random%
set log_file="%temp%\%rndm%.txt"

if NOT %condaEnv%=="" (call conda activate %condaEnv% )

python %scriptName% > %log_file% 2>&1

python "D:\Python scripts USD\4 Productie\logToDB.py" %scriptName% %log_file% %ERRORLEVEL% %mydate%_%HH%:%MI%:%SS%
