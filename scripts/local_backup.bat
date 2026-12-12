@echo off
setlocal
set BACKUP_DIR=backups\%date:~-4,4%-%date:~-7,2%-%date:~-10,2%_%time:~0,2%%time:~3,2%
set BACKUP_DIR=%BACKUP_DIR: =0%
mkdir "%BACKUP_DIR%" 2>nul
xcopy /E /I /Y "openhab\conf" "%BACKUP_DIR%\conf" >nul
echo [OK] Local Edge configuration backed up to %BACKUP_DIR%
endlocal
