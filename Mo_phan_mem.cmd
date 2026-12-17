@echo off
setlocal
cd /d "%~dp0"
echo ==========================================
echo   PHAN MEM LUAN GIAI VAN TRINH
echo ==========================================
where py >nul 2>nul
if %errorlevel%==0 (set "PY=py -3") else (set "PY=python")
if not exist ".venv\Scripts\python.exe" (
  echo Dang tao moi truong Python...
  %PY% -m venv .venv
  if errorlevel 1 goto :error
)
echo Dang cai dat/kiem tra thu vien...
".venv\Scripts\python.exe" -m pip install --disable-pip-version-check -r "phan_mem\ung_dung\requirements.txt"
if errorlevel 1 goto :error
echo Dang mo phan mem...
start "" http://127.0.0.1:8765
".venv\Scripts\python.exe" "phan_mem\ung_dung\app.py"
goto :end
:error
echo Khong the khoi dong. Hay kiem tra Python 3.10 tro len va ket noi mang cho lan cai dat dau tien.
pause
:end
endlocal
