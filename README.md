# Clicker

Auto-clicker that clicks until you press Ctrl+C.

## Quick Install

```bash

curl -fsSL https://raw.githubusercontent.com/ljh-wd/learning-project/main/install.sh | bash

```

## Manual Install

```bash
git clone https://github.com/ljh-wd/learning-project.git ~/Projects/clicker
cd ~/Projects/clicker
python3 -m venv venv
source venv/bin/activate
pip install pyautogui
mkdir -p ~/bin
ln -sf ~/Projects/clicker/clicker.py ~/bin/clicker
echo 'export PATH="$HOME/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

## Usage

```bash
clicker
clicker --interval 0.5
clicker -i 0.05
```

Press **Ctrl+C** to stop. Move mouse to top-left corner as emergency stop.
