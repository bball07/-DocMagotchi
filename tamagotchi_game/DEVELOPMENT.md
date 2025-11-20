# 🛠️ Pixel Tamagotchi - Development Guide

This document explains the architecture and how to modify/extend the game.

## Project Structure

```
tamagotchi_game/
├── tamagotchi.py              # Classic version (simple sprites)
├── tamagotchi_enhanced.py     # Enhanced version (detailed sprites)
├── pixel_art_gen.py           # Sprite generation system
├── run_game.py                # Game launcher with menu
├── config.json                # Game configuration
├── Tamagotchi.command         # macOS launcher
├── setup.sh                   # Setup script
├── requirements.txt           # Python dependencies
├── README.md                  # User documentation
├── QUICK_START.md            # Quick start guide
├── DEVELOPMENT.md            # This file
└── assets/
    ├── sprites/              # Sprite assets (optional)
    └── sounds/               # Sound assets (optional)
```

## Core Classes

### Tamagotchi Class
Represents the virtual pet with all game logic.

**Key Attributes:**
```python
hunger: float        # 0-100, how hungry the pet is
happiness: float     # 0-100, how happy the pet is
energy: float        # 0-100, how much energy left
health: float        # 0-100, overall health
state: State         # Current state (NORMAL, SLEEPING, etc.)
age: int             # Days alive
name: str            # Pet's name
emotion: str         # For animation: "happy", "neutral", "sad"
```

**Key Methods:**
- `update(delta_time)` - Called every frame to update stats
- `feed()` - Feed action
- `play()` - Play action
- `sleep()` - Sleep action
- `pet()` - Pet action
- `save_state()` - Save to JSON
- `load_state()` - Load from JSON
- `rebirth()` - Reset to newborn

### Button Class
Interactive UI button.

**Methods:**
- `draw(screen)` - Render button
- `handle_event(event)` - Process input

### Game Class
Main game controller that ties everything together.

**Key Methods:**
- `handle_events()` - Process input
- `update()` - Update game state
- `draw()` - Render to screen
- `run()` - Main game loop

### PixelArtGenerator (Enhanced Version)
Generates pixel art sprites dynamically.

**Key Methods:**
- `create_detailed_tamagotchi(size, emotion)` - Generate pet sprite
- `create_sleeping_zzz(size)` - Generate sleeping animation
- `create_food_sprite(size)` - Generate food sprite
- `create_pixelated_background()` - Generate background

## Game States

```
NORMAL   -> Regular gameplay
SLEEPING -> Pet is sleeping (animation state)
EATING   -> Pet is eating (animation state)
PLAYING  -> Pet is playing (animation state)
SICK     -> Health critical (added in enhanced version)
DEAD     -> Pet died (can press R to rebirth)
```

## Stat System

### Stat Decay
Stats automatically decrease based on `STAT_DECAY_RATE`:

```
Hunger:     +0.03 per frame (grows, must feed)
Happiness:  -0.01 per frame (decays, needs attention)
Energy:     -0.005 per frame (slowly decreases)
Health:     -0.01 per frame (if stats critical)
```

### Critical Thresholds
- **Hunger > 90**: Health decreases (pet too hungry)
- **Happiness < 20**: Health decreases (pet depressed)
- **Energy < 20**: Health decreases (pet exhausted)

When health reaches 0, pet dies.

## Customization

### 1. Change Pet Name
Edit `tamagotchi.py` or `tamagotchi_enhanced.py`:
```python
self.name = "Your Pet's Name"
```

### 2. Adjust Game Difficulty
Modify decay rates in the code:
```python
STAT_DECAY_RATE = 0.001  # Lower = easier (stats decay slower)
```

Or modify action effects:
```python
def feed(self):
    self.hunger = max(STAT_MIN, self.hunger - 30)  # Change 30
```

### 3. Change Colors
In `tamagotchi_enhanced.py`, modify the Game class:
```python
self.screen.fill((220, 240, 255))  # Background color
```

### 4. Modify Sprite Appearance
In `pixel_art_gen.py`, edit the drawing methods:
```python
body_color = (255, 200, 80)  # Change this color
pygame.draw.circle(surface, body_color, (x, y), radius)
```

### 5. Adjust Action Effects
Edit the action methods in Tamagotchi class:
```python
def play(self):
    self.happiness = min(STAT_MAX, self.happiness + 25)  # Change effects
    self.energy = max(STAT_MIN, self.energy - 20)
```

## Adding New Features

### Add a New Action
1. Create the method in Tamagotchi class:
```python
def meditate(self):
    """New action: meditate"""
    if self.state == State.DEAD:
        return False
    self.happiness = min(STAT_MAX, self.happiness + 10)
    self.energy = min(STAT_MAX, self.energy + 15)
    self.state = State.MEDITATING  # Would need new state
    self.state_timer = 1.0
    return True
```

2. Add button in Game class:
```python
Button(380, button_y, 80, 40, "Meditate", self.tamagotchi.meditate)
```

3. Add keyboard shortcut:
```python
elif event.key == pygame.K_m:
    self.tamagotchi.meditate()
```

### Add Sound Effects
1. Install: `pip install pygame-mixer`
2. Add to Game.__init__():
```python
self.feed_sound = pygame.mixer.Sound("assets/sounds/feed.wav")
```

3. Play on action:
```python
def feed(self):
    success = self.tamagotchi.feed()
    if success:
        self.feed_sound.play()
    return success
```

### Add Animation System
Create animation frame handler:
```python
def animate_sprite(self, base_sprite, frame_number):
    """Apply animation based on frame"""
    if self.tamagotchi.state == State.PLAYING:
        # Shift sprite up/down based on frame
        offset = int(5 * math.sin(frame_number * 0.3))
        # Blit sprite at offset
    return animated_sprite
```

### Add Multiple Pet Species
1. Create species enum:
```python
class Species(Enum):
    ROUND = 1
    SQUARE = 2
    TRIANGLE = 3
```

2. Add to Tamagotchi:
```python
def __init__(self, species=Species.ROUND):
    self.species = species
```

3. Generate sprite based on species:
```python
if self.species == Species.ROUND:
    sprite = generate_round_pet()
elif self.species == Species.SQUARE:
    sprite = generate_square_pet()
```

## Performance Tips

### Optimization
- **Cache sprites**: Pre-generate and store sprites instead of creating each frame
- **Reduce updates**: Only update what changed
- **Limit animations**: Cap animation frames per second
- **Profile code**: Use `cProfile` to find bottlenecks

Example caching (already done in enhanced version):
```python
self.sprite_cache = {
    "happy": PixelArtGenerator.create_detailed_tamagotchi(80, "happy"),
    "sad": PixelArtGenerator.create_detailed_tamagotchi(80, "sad"),
}
# Then reuse: sprite = self.sprite_cache["happy"]
```

### Memory Usage
- Typical game: ~15-20 MB RAM
- All assets generated at runtime (no large files)
- Sprites cached in memory (very small, pixel art is tiny)

## Testing

### Manual Testing Checklist
- [ ] All buttons respond to clicks
- [ ] All keyboard shortcuts work
- [ ] Stats update correctly
- [ ] Pet dies when health reaches 0
- [ ] Save/load works properly
- [ ] Rebirth works
- [ ] No crashes on rapid clicking
- [ ] Emotions change correctly
- [ ] Sickness triggers at health < 50

### Debug Mode
Add to Game.run():
```python
if debug_mode:
    print(f"Hunger: {self.tamagotchi.hunger:.1f}")
    print(f"Happiness: {self.tamagotchi.happiness:.1f}")
    print(f"Energy: {self.tamagotchi.energy:.1f}")
    print(f"Health: {self.tamagotchi.health:.1f}")
```

## Common Modifications

### Make Game Easier
```python
# Slower stat decay
STAT_DECAY_RATE = 0.0005  # Half the default

# More generous actions
def feed(self):
    self.hunger = max(STAT_MIN, self.hunger - 50)  # Was 30
```

### Make Game Harder
```python
# Faster stat decay
STAT_DECAY_RATE = 0.002  # Double the default

# Less effective actions
def play(self):
    self.happiness = min(STAT_MAX, self.happiness + 10)  # Was 25
```

### Change Window Size
```python
WINDOW_WIDTH = 600   # Was 400
WINDOW_HEIGHT = 800  # Was 600
```

Then adjust button positions proportionally.

### Auto-restart on Death
In Game.update():
```python
# Auto rebirth after 5 seconds when dead
if self.tamagotchi.state == State.DEAD:
    if self.dead_timer < 0:
        self.tamagotchi.rebirth()
    else:
        self.dead_timer -= 1
```

## Dependencies

- **pygame** - Game engine and graphics
- **pillow** - Image processing
- **numpy** - Numerical operations
- **json** - Built-in, for save files

## File Formats

### Save File (tamagotchi_save.json)
```json
{
  "hunger": 50.5,
  "happiness": 75.2,
  "energy": 80.1,
  "health": 80.0,
  "age": 0,
  "name": "Pixel Buddy",
  "state": "NORMAL",
  "emotion": "happy",
  "last_saved": "2025-11-20T15:16:14.123456"
}
```

## Troubleshooting Development

### Game Won't Start
```bash
python3 -c "import pygame; print(pygame.__version__)"
```

### Sprite Not Displaying
- Check coordinates are within window bounds
- Verify surface has content (not blank)
- Check z-ordering (draw order matters)

### Stats Not Changing
- Check `update()` is being called in main loop
- Verify `delta_time` is being calculated correctly
- Check stat clamping (min/max) isn't interfering

### Save Not Loading
- Check file exists: `ls -la tamagotchi_save.json`
- Verify JSON is valid: `python3 -m json.tool tamagotchi_save.json`
- Check file permissions

## Future Ideas for Enhancement

1. **Day/Night Cycle** - Stats change with time of day
2. **Multiple Pets** - Manage several pets
3. **Items/Toys** - Temporary happiness boosters
4. **Achievements** - Goals to complete
5. **Multiplayer** - Network pet interactions
6. **Pets Breeding** - Create new pets
7. **Weather System** - Affects pet mood
8. **Mini Games** - Earn rewards
9. **Pet Aging** - Different life stages
10. **Persistent World** - Pets interact with environment

## Contributing

To contribute improvements:
1. Test thoroughly
2. Document changes
3. Keep backward compatibility with save files
4. Follow existing code style
5. Update README with new features

---

**Happy developing! 🐾**
