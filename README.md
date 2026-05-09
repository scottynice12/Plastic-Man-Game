🧬 Plastic Man: Pixel Brawler – Terminal Edition
A retro‑inspired, turn‑based fighting game built in pure Python (no external libraries). Choose your fighter, stretch across the screen, and battle an AI opponent – all in your terminal.
💻 Running from the terminal (step‑by‑step)
Open a terminal

Windows: Press Win + R, type cmd, press Enter

Mac: Press Cmd + Space, type Terminal, press Enter

Linux: Press Ctrl + Alt + T

Navigate to the game folder

bash
cd path/to/plastic-man-brawler
(Replace path/to/plastic-man-brawler with the actual folder where you saved the game)

Run the game

bash
python plastic_man_terminal.py
⚠️ If you get python: command not found, try python3 instead.



https://via.placeholder.com/800x400?text=ASCII+Fighting+Action

🎮 Features
5 unique fighters – each with different abilities

Stretch mechanic – Plastic Man & Elongated Man can punch from across the screen

Turn‑based combat – you attack, then the AI reacts

Positioning system – move closer or farther to land hits

Blocking & stun – reduce damage and recover

Simple ASCII/emoji visuals – works on any Windows / Linux / macOS terminal

🕹️ Controls
Action	Key
Punch	P
Kick	K
Block	B
Stretch Punch	S (only Plastic Man / Elongated Man)
Move closer	M
Move away	N
Keys are case‑insensitive. Press P, p, or punch – all work.

👥 Roster
Character	Stretch Ability
Plastic Man	✅ Yes
Batman	❌ No
Elongated Man	✅ Yes
The Question	❌ No
Booster Gold	❌ No
🚀 Getting Started
Prerequisites
Python 3.7+ (works with 3.14 as well – no extra libraries needed)

Installation
Clone the repository

bash
git clone https://github.com/yourusername/plastic-man-brawler.git
cd plastic-man-brawler
Run the game

bash
python plastic_man_terminal.py
✅ No pip install required – uses only Python’s standard library.

🧠 How to Play
Select your fighter (1–5)

Select the AI opponent (1–5)

On your turn, choose an action (P, K, B, S, M, N)

The AI will automatically take its turn

Reduce the opponent’s HP to 0 to win!

🖼️ Example Battle Screen
text
======================================================================
Player 1 - Plastic Man  HP: 85/100   |   CPU - Batman  HP: 62/100
======================================================================
     👤               ~ ~ ~ ~ ~ ~ ~ ~ ~              👾
----------------------------------------------------------------------
Plastic Man STRETCHES for 18 damage!
Commands: [P]unch  [K]ick  [B]lock  [S]tretch  [M]move closer  [N]move away
🛠️ Customisation
You can easily modify the game:

Change HP – edit self.health = 100 in the Fighter class

Adjust damage – modify random.randint() values in punch(), kick(), stretch_punch()

Add new characters – append to the rosters list inside choose_fighter()

🐛 Known Issues
On Windows Command Prompt, emojis (👤, 👾) may not display correctly if using an old terminal version.
➡️ Use Windows Terminal or PowerShell for full emoji support.
Linux / macOS terminals work perfectly.

📄 License
This project is open source under the MIT License – feel free to fork, modify, and share.

======================================================================
Player 1 - Plastic Man  HP: 85/100   |   CPU - Batman  HP: 62/100
======================================================================
     👤               ~ ~ ~ ~ ~ ~ ~ ~ ~              👾
----------------------------------------------------------------------
Plastic Man STRETCHES for 18 damage!
Commands: [P]unch  [K]ick  [B]lock  [S]tretch  [M]move closer  [N]move away

🙌 Acknowledgements
Inspired by MUGEN, Street Fighter II, and the elastic heroes of DC Comics.

Enjoy stretching your way to victory! 🧬💥

You can paste this directly into a file named README.md in your repository root. GitHub will display it automatically.

