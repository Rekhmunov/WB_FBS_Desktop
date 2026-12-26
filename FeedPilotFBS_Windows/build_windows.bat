@echo off
chcp 65001 >nul 2>&1
cd /d "%~dp0"
title FeedPilot FBS — сборка папки для Windows

where python >nul 2>&1
if errorlevel 1 (
  echo Нужен Python 3.8.10 x64 только на компьютере, где собирается программа.
  echo На компьютере, где потом запускают FeedPilot FBS.exe, Python не нужен.
  pause
  exit /b 1
)

python -c "import sys; raise SystemExit(0 if sys.version_info[:2]==(3,8) else 1)"
if errorlevel 1 (
  echo Для Windows 7 собирайте на Python 3.8.x.
  python -c "import sys; print(sys.version)"
  pause
  exit /b 1
)

echo Установка пакетов сборки...
python -m pip install --disable-pip-version-check -r "%~dp0requirements-build.txt"
if errorlevel 1 (
  echo Не удалось установить пакеты сборки.
  pause
  exit /b 1
)

if exist "%~dp0dist" rmdir /s /q "%~dp0dist"
if exist "%~dp0build" rmdir /s /q "%~dp0build"
if exist "%~dp0_build_src" rmdir /s /q "%~dp0_build_src"

echo Копия исходников только для сборки. Папка desktop_wb_fbs не меняется.
mkdir "%~dp0_build_src"
xcopy /e /i /y "%~dp0..\desktop_wb_fbs\*" "%~dp0_build_src\" >nul
xcopy /e /i /y "%~dp0runtime-src\*" "%~dp0_build_src\" >nul

echo Сборка...
set "FEEDPILOT_BUILD_ROOT=%~dp0_build_src"
python -m PyInstaller --noconfirm --distpath "%~dp0dist" --workpath "%~dp0build" "%~dp0FeedPilotFBS.spec"
if errorlevel 1 (
  echo Сборка не удалась.
  pause
  exit /b 1
)

if exist "%~dp0FeedPilot FBS" rmdir /s /q "%~dp0FeedPilot FBS"
mkdir "%~dp0FeedPilot FBS"
xcopy /e /i /y "%~dp0dist\FeedPilot FBS\*" "%~dp0FeedPilot FBS\" >nul
copy /y "%~dp0КАК ЗАПУСТИТЬ.txt" "%~dp0FeedPilot FBS\КАК ЗАПУСТИТЬ.txt" >nul

echo.
echo Готово. Папка программы:
echo   %~dp0FeedPilot FBS
echo Запуск: FeedPilot FBS.exe
echo Python на рабочем компьютере не нужен.
pause
