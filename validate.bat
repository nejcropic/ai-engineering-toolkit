@echo off
setlocal
pushd "%~dp0" || (
    >&2 echo ERROR: Could not open the toolkit directory.
    exit /b 1
)

where uv >nul 2>&1
if errorlevel 1 (
    >&2 echo ERROR: uv is not installed or not on PATH.
    set "EXIT_CODE=1"
    goto :finish
)

echo [1/5] Synchronizing development environment...
uv sync --locked --group dev
set "EXIT_CODE=%ERRORLEVEL%"
if not "%EXIT_CODE%"=="0" goto :finish

rmdir /s /q .pytest-tmp

echo.
echo [2/5] Checking native adapters...
uv run --no-sync python -B scripts/render_integrations.py --check
set "EXIT_CODE=%ERRORLEVEL%"
if not "%EXIT_CODE%"=="0" goto :finish

echo.
echo [3/5] Checking native plugins...
uv run --no-sync python -B scripts/build_plugins.py --check
set "EXIT_CODE=%ERRORLEVEL%"
if not "%EXIT_CODE%"=="0" goto :finish

echo.
echo [4/5] Validating toolkit...
uv run --no-sync python -B scripts/validate.py
set "EXIT_CODE=%ERRORLEVEL%"
if not "%EXIT_CODE%"=="0" goto :finish

echo.
echo [5/5] Running tests...
uv run --no-sync python -B -m pytest tests -v
set "EXIT_CODE=%ERRORLEVEL%"

:finish
echo.
if "%EXIT_CODE%"=="0" (
    echo SUCCESS: Validation and tests passed.
) else (
    >&2 echo ERROR: Validation workflow failed with exit code %EXIT_CODE%.
)
popd
endlocal & exit /b %EXIT_CODE%
