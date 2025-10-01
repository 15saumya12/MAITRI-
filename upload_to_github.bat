@echo off
echo MAITRI Project GitHub Upload Script
echo ==================================

echo Checking if Git is installed...
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Git is not installed or not in PATH
    echo.
    echo Please install Git from https://git-scm.com/download/win
    echo After installation, run this script again
    pause
    exit /b 1
)

echo Git is installed. Proceeding with upload...
echo.

echo Initializing Git repository...
git init
if %errorlevel% neq 0 (
    echo Error initializing Git repository
    pause
    exit /b 1
)

echo Adding all files to Git...
git add .
if %errorlevel% neq 0 (
    echo Error adding files to Git
    pause
    exit /b 1
)

echo Committing files...
git commit -m "Initial commit: Upload all MAITRI project files"
if %errorlevel% neq 0 (
    echo Error committing files
    pause
    exit /b 1
)

echo Setting main branch...
git branch -M main
if %errorlevel% neq 0 (
    echo Error setting main branch
    pause
    exit /b 1
)

echo Adding remote origin...
git remote add origin https://github.com/15saumya12/MAITRI-.git
if %errorlevel% neq 0 (
    echo Error adding remote origin
    pause
    exit /b 1
)

echo Pushing to GitHub...
echo You may be prompted for your GitHub username and password
echo (Use a Personal Access Token as password if you have 2FA enabled)
git push -u origin main
if %errorlevel% neq 0 (
    echo Error pushing to GitHub
    echo If the remote repository already contains files, try:
    echo git push -u origin main --force
    pause
    exit /b 1
)

echo.
echo SUCCESS! Your project has been uploaded to GitHub.
echo Visit https://github.com/15saumya12/MAITRI- to view your files.
pause