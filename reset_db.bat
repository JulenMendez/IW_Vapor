@echo off

::Cambiar el nombre del entorno virtual por el tuyo antes de ejecutarlo
call workon vaporEnv

set /p conf="Want to reset the db with the csv data? [yes/no]: "

if not %conf% == yes (
    echo Reset canceled
    goto end
)

del /q db.sqlite3 2>nul
type nul > db.sqlite3

py manage.py makemigrations appVapor
py manage.py migrate >nul 2>&1

py manage.py shell --command="from appVapor import csv_to_db; csv_to_db.main(); quit()" >nul




echo.
echo.
echo Reset completed
echo.

:end
echo.
echo Press any key to exit
pause >nul
