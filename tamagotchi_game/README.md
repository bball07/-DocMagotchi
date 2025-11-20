# 🎮 Pixel Tamagotchi

A charming pixel-art Tamagotchi game that lives on your computer! Care for your digital pet by keeping its stats balanced. Neglect it and it might just perish!

## Features

✨ **Core Gameplay:**
- Keep your pet alive by managing 4 key stats: Hunger, Happiness, Energy, and Health
- Feed your pet when it's hungry
- Play with it to increase happiness (costs energy)
- Put it to sleep to restore energy
- Pet it to boost happiness and health
- Watch it die if neglected... (but you can rebirth it!)

🎨 **Visual Design:**
- Cute pixel-art sprite
- Smooth animations
- Color-coded stat bars
- Real-time status display
- Sleeping Z animation

💾 **Game Features:**
- Auto-save every 30 seconds
- Persistent save/load system
- Keyboard shortcuts for quick actions
- Mouse button controls
- Day/night cycle indicators

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. **Clone or extract the game files**
   ```bash
   cd tamagotchi_game
   ```

2. **Install dependencies** (automatic on first run)
   ```bash
   pip install -r requirements.txt
   ```

   Or manually:
   ```bash
   pip install pygame pillow numpy
   ```

## How to Play

### Start the Game
```bash
python3 run_game.py
```

Or run directly:
```bash
python3 tamagotchi.py
```

### Controls

**Mouse:**
- Click the buttons at the bottom of the screen

**Keyboard Shortcuts:**
- **F** - Feed your pet
- **P** - Play with your pet
- **S** - Put your pet to sleep
- **SPACE** - Pet your pet (affection)
- **R** - Rebirth your pet (when dead)
- **ESC** - Quit the game

## Game Mechanics

### Stats Explained

| Stat | Description |
|------|-------------|
| **Hunger** | Increases over time. Feed your pet when it's high. |
| **Happiness** | Decreases over time. Play with or pet your pet to increase it. |
| **Energy** | Decreases when playing. Sleep to restore it. |
| **Health** | Decreases if any stat gets critical (hunger >90, happiness <20, energy <20). |

### Actions

- **Feed** - Reduces hunger by 30%, costs 1 second
- **Play** - Increases happiness by 25%, costs 20% energy, takes 1.5 seconds
- **Sleep** - Restores 40% energy, takes 2 seconds
- **Pet** - Increases happiness by 15%, costs 1 second

### Death & Rebirth

Your pet will die if its health reaches 0. This happens when:
- Hunger is critically high (>90)
- Happiness is critically low (<20)
- Energy is critically low (<20)

Press **R** when your pet is dead to rebirth it!

## Save Files

The game automatically saves your pet's state to `tamagotchi_save.json` every 30 seconds and when you quit. Your pet will be restored to its last saved state when you restart the game.

### Save File Location
- **macOS/Linux:** `~/tamagotchi_game/tamagotchi_save.json`
- **Windows:** `C:\Users\<YourUsername>\tamagotchi_game\tamagotchi_save.json`

To start fresh, delete the save file.

## File Structure

```
tamagotchi_game/
├── tamagotchi.py           # Main game code
├── run_game.py             # Game launcher
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── tamagotchi_save.json    # Your save file (auto-generated)
└── assets/
    ├── sprites/            # Sprite assets directory
    └── sounds/             # Sound assets directory
```

## Troubleshooting

### "pygame not found" error
Run the installer:
```bash
python3 -m pip install pygame
```

### Game window won't open
Make sure you have:
- Python 3.7+
- Pygame installed
- Enough disk space
- No conflicting window manager issues (especially on Linux)

### Game is slow
- Reduce other applications running
- Make sure your system meets minimum specs (it's very lightweight!)

## Tips for Success

1. **Balance is key** - Don't let any stat get too extreme
2. **Regular care** - Check in on your pet multiple times per day
3. **Learn the patterns** - Each action has different effects
4. **Sleep is important** - Don't let energy get too low
5. **Happiness matters** - A sad pet is more likely to die

## Technical Details

- **Language:** Python 3
- **Framework:** Pygame
- **Rendering:** Simple 2D graphics
- **Save System:** JSON
- **Performance:** 60 FPS target, ~10-15 MB RAM

## Future Ideas

- 🎵 Sound effects and background music
- 🎨 Multiple pet designs and colors
- 🏆 Achievement system
- 📈 Stats history graph
- 🌙 Day/night cycle affecting stats
- 🎁 Items and mini-games
- 🐣 Egg hatching sequence

## Credits

Made with ❤️ using Pygame

Inspired by the classic Tamagotchi virtual pets from the 90s!

## License

Feel free to modify and share! This is open source fun. 🎉

---

**Enjoy your new digital pet! Remember to check on it regularly! 🐾**
