@echo off
rem Runs the integration tests (real bot stack, system DNS, about two minutes).
cd /d "%~dp0.."
where uv >nul 2>nul
if errorlevel 1 (
    echo ERROR: uv is not installed or not in PATH
    exit /b 1
)
set TASK_SCHEDULER_INTEGRATION=1
uv run pytest tests/integration -v -s
set TESTRESULT=%ERRORLEVEL%
exit /b %TESTRESULT%
