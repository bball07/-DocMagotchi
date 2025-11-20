#!/usr/bin/env python3
"""
Test script to verify Pixel Tamagotchi installation and functionality
Run this to check if everything is working properly
"""

import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    print("🔍 Testing imports...")
    
    try:
        import pygame
        print(f"  ✅ pygame {pygame.__version__}")
    except ImportError:
        print("  ❌ pygame not found - run: python3 -m pip install pygame")
        return False
    
    try:
        import PIL
        print(f"  ✅ pillow (PIL) installed")
    except ImportError:
        print("  ❌ pillow not found - run: python3 -m pip install pillow")
        return False
    
    try:
        import numpy
        print(f"  ✅ numpy installed")
    except ImportError:
        print("  ❌ numpy not found - run: python3 -m pip install numpy")
        return False
    
    return True

def test_file_structure():
    """Test if all required files exist"""
    print("\n📁 Checking file structure...")
    
    required_files = [
        "tamagotchi.py",
        "tamagotchi_enhanced.py",
        "pixel_art_gen.py",
        "run_game.py",
        "config.json",
        "requirements.txt",
        "README.md",
        "QUICK_START.md",
        "DEVELOPMENT.md",
        "INDEX.md",
    ]
    
    all_exist = True
    for filename in required_files:
        filepath = os.path.join(os.path.dirname(__file__), filename)
        if os.path.exists(filepath):
            size = os.path.getsize(filepath)
            print(f"  ✅ {filename} ({size} bytes)")
        else:
            print(f"  ❌ {filename} - MISSING!")
            all_exist = False
    
    return all_exist

def test_game_classes():
    """Test if game classes can be instantiated"""
    print("\n🎮 Testing game classes...")
    
    try:
        from tamagotchi import Tamagotchi, State
        print("  ✅ Tamagotchi class imported")
        
        # Create instance
        pet = Tamagotchi()
        print(f"  ✅ Tamagotchi instance created: {pet.name}")
        
        # Test methods
        pet.feed()
        print("  ✅ feed() works")
        
        pet.play()
        print("  ✅ play() works")
        
        pet.sleep()
        print("  ✅ sleep() works")
        
        pet.pet()
        print("  ✅ pet() works")
        
        pet.update(1.0)
        print("  ✅ update() works")
        
        return True
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return False

def test_pixel_art():
    """Test if pixel art generation works"""
    print("\n🎨 Testing pixel art generation...")
    
    try:
        import pygame
        pygame.init()
        
        from pixel_art_gen import PixelArtGenerator
        print("  ✅ PixelArtGenerator imported")
        
        # Generate sprites
        sprite1 = PixelArtGenerator.create_detailed_tamagotchi(80, "happy")
        print("  ✅ Happy sprite generated")
        
        sprite2 = PixelArtGenerator.create_detailed_tamagotchi(80, "sad")
        print("  ✅ Sad sprite generated")
        
        sprite3 = PixelArtGenerator.create_sleeping_zzz(80)
        print("  ✅ Sleeping sprite generated")
        
        pygame.quit()
        return True
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return False

def test_save_system():
    """Test if save/load system works"""
    print("\n💾 Testing save/load system...")
    
    try:
        from tamagotchi import Tamagotchi
        import json
        import os
        
        pet = Tamagotchi()
        pet.name = "Test Pet"
        pet.hunger = 42
        pet.happiness = 88
        
        # Save
        test_save_file = "test_save.json"
        pet.save_state(test_save_file)
        print(f"  ✅ Save file created ({os.path.getsize(test_save_file)} bytes)")
        
        # Verify JSON
        with open(test_save_file, 'r') as f:
            data = json.load(f)
        print("  ✅ Save file is valid JSON")
        
        # Load
        pet2 = Tamagotchi()
        pet2.load_state(test_save_file)
        
        if pet2.name == "Test Pet" and pet2.hunger == 42:
            print("  ✅ Load file works correctly")
        else:
            print("  ❌ Load file data mismatch")
            return False
        
        # Cleanup
        os.remove(test_save_file)
        print("  ✅ Cleanup successful")
        
        return True
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return False

def test_config():
    """Test if config file is valid"""
    print("\n⚙️  Testing configuration...")
    
    try:
        import json
        
        with open("config.json", 'r') as f:
            config = json.load(f)
        
        print("  ✅ config.json is valid JSON")
        
        # Check sections
        required_sections = ["game", "tamagotchi", "mechanics", "actions", "graphics", "colors", "features"]
        for section in required_sections:
            if section in config:
                print(f"  ✅ Section '{section}' found")
            else:
                print(f"  ⚠️  Section '{section}' missing")
        
        return True
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return False

def run_all_tests():
    """Run all tests"""
    print("=" * 50)
    print("🧪 PIXEL TAMAGOTCHI - DIAGNOSTIC TEST")
    print("=" * 50)
    
    tests = [
        ("Imports", test_imports),
        ("File Structure", test_file_structure),
        ("Configuration", test_config),
        ("Game Classes", test_game_classes),
        ("Save System", test_save_system),
        ("Pixel Art", test_pixel_art),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n❌ Test '{test_name}' crashed: {e}")
            import traceback
            traceback.print_exc()
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 TEST SUMMARY")
    print("=" * 50)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status:10} - {test_name}")
    
    print(f"\n{passed}/{total} tests passed")
    
    if passed == total:
        print("\n✨ All tests passed! You're ready to play!")
        print("Run: python3 run_game.py")
        return True
    else:
        print("\n⚠️  Some tests failed. Check output above.")
        return False

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
