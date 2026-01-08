#!/bin/bash
set -e

echo "Installing clicker..."

# Clone or update repo
if [ -d "$HOME/Projects/clicker" ]; then
    cd "$HOME/Projects/clicker"
    git pull
else
    mkdir -p "$HOME/Projects"
    git clone https://github.com/ljh-wd/learning-project.git "$HOME/Projects/clicker"
    cd "$HOME/Projects/clicker"
fi

# Set up venv and install dependencies
python3 -m venv venv
source venv/bin/activate
pip install pyautogui --quiet

# Add to PATH
mkdir -p "$HOME/bin"
ln -sf "$HOME/Projects/clicker/clicker.py" "$HOME/bin/clicker"

if ! grep -q 'export PATH="\$HOME/bin:\$PATH"' ~/.zshrc 2>/dev/null; then
    echo 'export PATH="$HOME/bin:$PATH"' >> ~/.zshrc
fi

echo ""
echo "Installed! Run 'source ~/.zshrc' then 'clicker' to start."
