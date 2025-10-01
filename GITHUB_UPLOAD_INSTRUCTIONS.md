# Instructions to Upload Your MAITRI Project to GitHub

## Step 1: Install Git
1. Go to https://git-scm.com/download/win
2. Download the Git installer for Windows
3. Run the installer and follow the installation steps (use default settings)

## Step 2: Upload Your Project
After installing Git, open a new terminal/command prompt in your project directory and run these commands:

```bash
# Initialize Git repository
git init

# Add all files to Git
git add .

# Commit your files
git commit -m "Initial commit: Upload all MAITRI project files"

# Rename the default branch to main
git branch -M main

# Add the remote origin
git remote add origin https://github.com/15saumya12/MAITRI-.git

# Push your files to GitHub
git push -u origin main
```

## What This Will Upload
- Your complete backend folder with FastAPI code
- Your complete frontend folder with React/TypeScript code
- Your README.md file with project documentation
- Your docker-compose.yml file
- Your package.json file

## Troubleshooting
If you encounter permission issues when pushing to the repository:
1. Create a Personal Access Token on GitHub (Settings > Developer settings > Personal access tokens)
2. Use it as your password when prompted

If the repository already contains files and you get an error:
```bash
git push -u origin main --force
```
(WARNING: This will overwrite existing content in the remote repository)