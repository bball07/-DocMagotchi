#!/usr/bin/env python3
"""
Launcher script for Pixel Tamagotchi
Run this to start the game!
"""

import sys
import subprocess
import os

def check_dependencies():
    """Check and install if pygame is installed"""
    try:
        import pygame
        import pillow
        import numpy
        return True
    except ImportError:
        print("📦 Installing required dependencies...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", 
                                 "pygame", "pillow", "numpy"])
            print("✅ Dependencies installed!")
            return True
        except Exception as e:
            print(f"❌ Error installing dependencies: {e}")
            print("   Please install manually: python3 -m pip install pygame pillow numpy")
            return False

def select_version():
    """Let user choose which version to play"""
    print("\n" + "="*50)
    print("🐾 PIXEL TAMAGOTCHI - Version Selector")
    print("="*50)
    print("\n1. 🎨 Enhanced Version (with better pixel art)")
    print("2. 🎮 Classic Version (simple pixel art)")
    print("3. ❌ Exit\n")
    
    choice = input("Select version (1-3): ").strip()
    
    if choice == "1":
        return "tamagotchi_enhanced.py"
    elif choice == "2":
        return "tamagotchi.py"
    elif choice == "3":
        return None
    else:
        print("❌ Invalid choice!")
        return select_version()

if __name__ == "__main__":
    print("\n🎮 Welcome to Pixel Tamagotchi!\n")
    
    if not check_dependencies():
        sys.exit(1)
    
    version = select_version()
    
    if version is None:
        print("\n👋 Thanks for playing!\n")
        sys.exit(0)
    
    print("\n" + "="*50)
    print("📋 CONTROLS:")
    print("="*50)
    print("   🍎 F       - Feed your pet")
    print("   🎮 P       - Play with your pet")
    print("   😴 S       - Put to sleep")
    print("   🖐️  SPACE   - Pet (show affection)")
    print("   💀 R       - Rebirth (when dead)")
    print("   🚪 ESC     - Quit game")
    print("\n   Or use mouse to click buttons!")
    print("="*50)
    print("\n📊 Stats to manage:")
    print("   • Hunger - Feed when too high")
    print("   • Happiness - Play and pet to increase")
    print("   • Energy - Gets used when playing, restore with sleep")
    print("   • Health - Decreases when stats are critical")
    print("\n💡 Pro Tips:")
    print("   ✓ Balance all stats for a healthy pet")
    print("   ✓ Check in regularly (game saves every 30s)")
    print("   ✓ Your pet might get sick if neglected - care for it!")
    print("   ✓ Game saves automatically when you quit")
    print("\n🚀 Starting game...\n")
    
    try:
        # Import and run the selected version
        if version == "tamagotchi_enhanced.py":
            from tamagotchi_enhanced import Game
        else:
            from tamagotchi import Game
        
        game = Game()
        game.run()
    except ImportError as e:
        print(f"❌ Error importing game: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Game error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    
    print("\n👋 Thanks for playing Pixel Tamagotchi!")
    print("💾 Your pet's data has been saved!\n")
