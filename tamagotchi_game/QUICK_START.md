# 🚀 Quick Start Guide - Pixel Tamagotchi

## ⚡ Get Playing in 2 Minutes

### Option 1: macOS (Easiest)
Simply **double-click** `Tamagotchi.command` and the game will launch!

### Option 2: Terminal/Command Line
```bash
cd ~/tamagotchi_game
python3 run_game.py
```

### Option 3: Direct Launch
```bash
python3 ~/tamagotchi_game/tamagotchi_enhanced.py
```

---

## 🎮 Basic Gameplay

Your tamagotchi has **4 stats** to manage:

| Stat | What it Means | How to Fix |
|------|---------------|-----------|
| **Hunger** ➡️ Too high = pet gets sick | Press **F** to feed |
| **Happiness** ➡️ Too low = pet dies | Press **P** to play |
| **Energy** ➡️ Too low = pet dies | Press **S** to sleep |
| **Health** ➡️ Drops if other stats bad | Keep other stats balanced |

---

## ⌨️ Controls at a Glance

| Key | Action |
|-----|--------|
| **F** | 🍎 Feed |
| **P** | 🎮 Play |
| **S** | 😴 Sleep |
| **SPACE** | 🖐️ Pet (affection) |
| **R** | 💀 Rebirth (when dead) |
| **ESC** | 🚪 Exit |

Or just **click the buttons** with your mouse!

---

## 🎯 Tips to Keep Your Pet Alive

✅ **DO:**
- Check on your pet regularly (every 10-15 minutes)
- Keep stats in the 30-70 range for best health
- Pet your pet often (builds affection!)
- Feed it before hunger gets above 80
- Let it sleep when energy is low

❌ **DON'T:**
- Ignore your pet for too long
- Let any stat go above 90 or below 20
- Play too much (uses energy quickly)
- Forget to save (auto-saves every 30 seconds, but quit properly!)

---

## 😊 Your Pet's Emotions

Your tamagotchi changes appearance based on its mood:

- 😄 **Happy** - Hunger < 60, Happiness > 70
- 😐 **Neutral** - Balanced stats
- 😢 **Sad** - Happiness < 40
- 😴 **Sleeping** - When you use Sleep action
- 😷 **Sick** - When health drops below 50 (feed and care for it!)
- 💀 **Dead** - Health reaches 0 (press R to rebirth)

---

## 📊 Action Effects

### Feed 🍎
- Reduces hunger by 30
- Increases happiness by 10
- Takes 1 second

### Play 🎮
- Increases happiness by 25 ⭐ (most effective!)
- Decreases energy by 20
- Increases hunger by 15
- Takes 1.5 seconds
- **Requires energy > 20**

### Sleep 😴
- Restores energy by 40 ⭐ (most effective!)
- Increases hunger by 20
- Takes 2 seconds

### Pet 🖐️
- Increases happiness by 15
- Increases health by 5
- Fast action (instant)

---

## 💾 Save System

- **Auto-save**: Every 30 seconds (you won't lose progress!)
- **Auto-save on quit**: Saves when you close the game
- **Location**: `tamagotchi_save.json` in the game folder
- **Load**: Automatically loads your pet on startup

**To start fresh:** Delete `tamagotchi_save.json` and restart

---

## 🎨 Game Versions

### Enhanced Version (default)
```bash
python3 tamagotchi_enhanced.py
```
- Better pixel art with emotions
- More detailed sprites
- Sickness system

### Classic Version
```bash
python3 tamagotchi.py
```
- Simple round sprites
- Core mechanics only
- Lighter resource usage

---

## 🔧 Troubleshooting

### "pygame not found"
```bash
python3 -m pip install pygame
```

### Game window won't appear
- Check for multiple windows (might be behind other apps)
- Try restarting your computer
- Make sure nothing else is using the display

### Game is laggy
- Close other applications
- Both versions should run smoothly on any modern computer

### Save file corrupted?
- Delete `tamagotchi_save.json`
- Restart the game
- A fresh pet will be created

---

## 🧬 Advanced Tips

### Stat Decay Rates
- **Hunger**: Increases ~5-10 per minute (need to feed regularly)
- **Happiness**: Decreases ~5 per minute (needs attention)
- **Energy**: Decreases ~3 per minute slowly
- **Health**: Only decreases if other stats are critical

### Optimal Schedule
If you check every 15 minutes and do this, your pet will thrive:
1. Check current stats
2. Feed if hunger > 60
3. Play if happiness < 50 (if energy > 30)
4. Let it sleep if energy < 40
5. Pet it to boost mood

### Recovery from Sickness
If your pet gets sick (health < 50):
- Feed it to reduce hunger stress
- Let it rest (sleep) to recover
- Pet it for love and health
- Avoid playing until health > 60

---

## 📝 Your Pet's Story

You can customize your pet's name in the code:

Edit `tamagotchi.py` or `tamagotchi_enhanced.py` and change:
```python
self.name = "Pixel Buddy"  # Change this!
```

Then restart the game to see your custom name!

---

## 🎓 Understanding Your Pet's Needs

### Hunger
- Natural need that grows slowly
- If too high (>90), pet gets stressed
- Feeding satisfies but increases energy cost temporarily

### Happiness
- Needs regular interaction
- Drops when neglected
- Boosted by playing and petting
- Critical if below 20

### Energy
- Used when playing
- Restored by sleeping
- Needed to play (can't play if <20)
- Gradually decreases naturally

### Health
- Overall well-being
- Drops when other stats critical
- Improves with petting and care
- Can recover if stats are balanced

---

## 🌟 Fun Challenges

Try these for extra fun:

1. **Perfect Balance** - Keep all stats within 40-60 for 10 minutes
2. **Marathon** - Keep your pet alive for 24 hours of real time
3. **Speed Run** - See how long you can last without checking (don't skip!)
4. **Emotion Hunt** - Get your pet to display each emotion
5. **Speedster** - Get maximum happiness as fast as possible

---

## 📞 Need Help?

Check these resources:
- **README.md** - Full documentation
- **tamagotchi.py** - Source code with comments
- **pixel_art_gen.py** - Sprite generation code

---

**Now go adopt your pixel pet! 🐾**

💡 *Remember: The more you care for your pet, the happier it will be!*
