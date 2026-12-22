@echo off
rem Lo usa el launcher para abrir el juego. / Used by the launcher to open the game.
setlocal DisableDelayedExpansion
set "L=%~dp0"
type nul > "%L%inicio.marca"
if /i "%ORD_TIPO%"==".ps1" goto ps1
if /i "%ORD_TIPO%"==".exe" goto exe
"%ComSpec%" /d /c call ".\%ORD_NOMBRE%" %ORD_OPC% > "%L%arranque.log" 2>&1
goto fin
:ps1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%ORD_RUTA%" %ORD_OPC% > "%L%arranque.log" 2>&1
goto fin
:exe
"%ORD_RUTA%" %ORD_OPC% > "%L%arranque.log" 2>&1
:fin
set "R=%errorlevel%"
rem Si el archivo solo lanza el juego y termina, se espera a que el juego se cierre.
if /i not "%ORD_TIPO%"==".exe" "%SystemRoot%\System32\ping.exe" -n 4 127.0.0.1 >nul
rem procesos.txt: los programas del juego, que apunta el launcher. / The game programs, listed by the launcher.
pushd "%L%."
if not exist procesos.txt > procesos.txt echo "larp.exe"
:espera
"%SystemRoot%\System32\tasklist.exe" /fo csv /nh 2>nul | "%SystemRoot%\System32\findstr.exe" /i /l /g:procesos.txt >nul
if errorlevel 1 goto acabo
"%SystemRoot%\System32\ping.exe" -n 3 127.0.0.1 >nul
goto espera
:acabo
popd
>> "%L%arranque.log" echo exit %R%
type nul > "%L%fin.marca"
if exist "%L%ORDASIN VI.exe" start "" /D "%L%." "%L%ORDASIN VI.exe" --vuelta
exit /b %R%
