import pygame
import json
import os
from datetime import datetime
from enum import Enum
from typing import Optional, Tuple
import random

# Constants
WINDOW_WIDTH = 400
WINDOW_HEIGHT = 600
FPS = 60
STAT_DECAY_RATE = 0.001  # How fast stats decay per frame
STAT_MAX = 100
STAT_MIN = 0

class State(Enum):
    NORMAL = 1
    SLEEPING = 2
    EATING = 3
    PLAYING = 4
    DEAD = 5

class Tamagotchi:
    """Main Tamagotchi character class"""
    
    def __init__(self):
        self.hunger = 50
        self.happiness = 75
        self.energy = 80
        self.health = 80
        self.state = State.NORMAL
        self.age = 0  # days
        self.name = "Pixel Buddy"
        self.state_timer = 0
        self.animation_frame = 0
        
    def update(self, delta_time: float):
        """Update tamagotchi stats based on time passed"""
        if self.state == State.DEAD:
            return
            
        # Decay stats when not being cared for
        self.hunger = min(STAT_MAX, self.hunger + STAT_DECAY_RATE * delta_time * 30)
        self.happiness = max(STAT_MIN, self.happiness - STAT_DECAY_RATE * delta_time * 10)
        self.energy = max(STAT_MIN, self.energy - STAT_DECAY_RATE * delta_time * 5)
        
        # Health decreases if stats are critical
        if self.hunger > 90 or self.happiness < 20 or self.energy < 20:
            self.health = max(STAT_MIN, self.health - STAT_DECAY_RATE * delta_time * 10)
        
        # Check if dead
        if self.health <= 0:
            self.state = State.DEAD
        
        # Update state timers
        if self.state_timer > 0:
            self.state_timer -= delta_time
        else:
            if self.state == State.SLEEPING:
                self.state = State.NORMAL
            elif self.state == State.EATING:
                self.state = State.NORMAL
            elif self.state == State.PLAYING:
                self.state = State.NORMAL
        
        # Animation
        self.animation_frame = (self.animation_frame + 0.1) % 4
    
    def feed(self):
        """Feed the tamagotchi"""
        if self.state == State.DEAD:
            return False
        self.hunger = max(STAT_MIN, self.hunger - 30)
        self.happiness = min(STAT_MAX, self.happiness + 10)
        self.state = State.EATING
        self.state_timer = 1.0
        return True
    
    def play(self):
        """Play with the tamagotchi"""
        if self.state == State.DEAD or self.energy < 20:
            return False
        self.happiness = min(STAT_MAX, self.happiness + 25)
        self.energy = max(STAT_MIN, self.energy - 20)
        self.hunger = min(STAT_MAX, self.hunger + 15)
        self.state = State.PLAYING
        self.state_timer = 1.5
        return True
    
    def sleep(self):
        """Put tamagotchi to sleep"""
        if self.state == State.DEAD:
            return False
        self.energy = min(STAT_MAX, self.energy + 40)
        self.hunger = min(STAT_MAX, self.hunger + 20)
        self.state = State.SLEEPING
        self.state_timer = 2.0
        return True
    
    def pet(self):
        """Pet the tamagotchi"""
        if self.state == State.DEAD:
            return False
        self.happiness = min(STAT_MAX, self.happiness + 15)
        self.health = min(STAT_MAX, self.health + 5)
        return True
    
    def rebirth(self):
        """Reset tamagotchi to newborn state"""
        self.__init__()
    
    def save_state(self, filename: str = "tamagotchi_save.json"):
        """Save game state to file"""
        data = {
            "hunger": self.hunger,
            "happiness": self.happiness,
            "energy": self.energy,
            "health": self.health,
            "age": self.age,
            "name": self.name,
            "state": self.state.name,
            "last_saved": datetime.now().isoformat()
        }
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_state(self, filename: str = "tamagotchi_save.json"):
        """Load game state from file"""
        if not os.path.exists(filename):
            return False
        
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            
            self.hunger = data.get("hunger", 50)
            self.happiness = data.get("happiness", 75)
            self.energy = data.get("energy", 80)
            self.health = data.get("health", 80)
            self.age = data.get("age", 0)
            self.name = data.get("name", "Pixel Buddy")
            self.state = State[data.get("state", "NORMAL")]
            return True
        except Exception as e:
            print(f"Error loading save file: {e}")
            return False

class PixelAssets:
    """Generate simple pixel art assets"""
    
    @staticmethod
    def create_tamagotchi_sprite(size: int = 64) -> pygame.Surface:
        """Create a simple pixel tamagotchi sprite"""
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        
        # Body - rounded rectangle
        pygame.draw.circle(surface, (255, 200, 100), (size // 2, size // 2 + 5), 20)
        
        # Head
        pygame.draw.circle(surface, (255, 200, 100), (size // 2, size // 2 - 15), 18)
        
        # Eyes
        pygame.draw.circle(surface, (0, 0, 0), (size // 2 - 8, size // 2 - 18), 3)
        pygame.draw.circle(surface, (0, 0, 0), (size // 2 + 8, size // 2 - 18), 3)
        
        # Mouth
        pygame.draw.circle(surface, (0, 0, 0), (size // 2, size // 2 - 5), 2)
        
        # Ears
        pygame.draw.circle(surface, (255, 200, 100), (size // 2 - 15, size // 2 - 28), 5)
        pygame.draw.circle(surface, (255, 200, 100), (size // 2 + 15, size // 2 - 28), 5)
        
        # Feet
        pygame.draw.rect(surface, (255, 150, 80), (size // 2 - 15, size // 2 + 28, 8, 8))
        pygame.draw.rect(surface, (255, 150, 80), (size // 2 + 7, size // 2 + 28, 8, 8))
        
        return surface
    
    @staticmethod
    def create_sleeping_sprite(size: int = 64) -> pygame.Surface:
        """Create a sleeping tamagotchi sprite with Z's"""
        surface = PixelAssets.create_tamagotchi_sprite(size)
        
        # Draw Z's
        font = pygame.font.Font(None, 24)
        z_text = font.render("Z", True, (100, 100, 100))
        surface.blit(z_text, (size - 30, size - 40))
        surface.blit(z_text, (size - 40, size - 50))
        
        return surface
    
    @staticmethod
    def create_stat_bar(label: str, value: float, max_value: float = STAT_MAX, 
                        width: int = 150, height: int = 20, color: Tuple[int, int, int] = (100, 200, 100)) -> pygame.Surface:
        """Create a stat bar display"""
        surface = pygame.Surface((width + 100, height + 10))
        surface.fill((240, 240, 240))
        
        # Draw label
        font = pygame.font.Font(None, 16)
        label_text = font.render(label, True, (0, 0, 0))
        surface.blit(label_text, (5, 2))
        
        # Draw bar background
        pygame.draw.rect(surface, (200, 200, 200), (70, 2, width, height))
        
        # Draw bar fill
        fill_width = (value / max_value) * width
        pygame.draw.rect(surface, color, (70, 2, fill_width, height))
        
        # Draw border
        pygame.draw.rect(surface, (0, 0, 0), (70, 2, width, height), 2)
        
        # Draw value text
        value_text = font.render(f"{int(value)}", True, (0, 0, 0))
        surface.blit(value_text, (width + 75, 2))
        
        return surface
    
    @staticmethod
    def create_button(text: str, width: int = 100, height: int = 40) -> pygame.Surface:
        """Create a simple button"""
        surface = pygame.Surface((width, height))
        surface.fill((100, 150, 200))
        pygame.draw.rect(surface, (50, 100, 150), (0, 0, width, height), 3)
        
        font = pygame.font.Font(None, 16)
        text_surface = font.render(text, True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=(width // 2, height // 2))
        surface.blit(text_surface, text_rect)
        
        return surface

class Button:
    """Interactive button class"""
    
    def __init__(self, x: int, y: int, width: int, height: int, text: str, callback):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.callback = callback
        self.hovered = False
        self.surface = PixelAssets.create_button(text, width, height)
        self.hovered_surface = self._create_hovered()
    
    def _create_hovered(self) -> pygame.Surface:
        """Create hovered version of button"""
        surface = pygame.Surface((self.rect.width, self.rect.height))
        surface.fill((120, 170, 220))
        pygame.draw.rect(surface, (70, 120, 170), (0, 0, self.rect.width, self.rect.height), 3)
        
        font = pygame.font.Font(None, 16)
        text_surface = font.render(self.text, True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=(self.rect.width // 2, self.rect.height // 2))
        surface.blit(text_surface, text_rect)
        
        return surface
    
    def draw(self, screen: pygame.Surface):
        """Draw button to screen"""
        surface = self.hovered_surface if self.hovered else self.surface
        screen.blit(surface, self.rect)
    
    def handle_event(self, event: pygame.event.EventType) -> bool:
        """Handle mouse events"""
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.hovered and self.rect.collidepoint(event.pos):
                self.callback()
                return True
        return False

class Game:
    """Main game class"""
    
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Pixel Tamagotchi")
        self.clock = pygame.time.Clock()
        self.running = True
        self.font_large = pygame.font.Font(None, 32)
        self.font_medium = pygame.font.Font(None, 24)
        self.font_small = pygame.font.Font(None, 16)
        
        # Game state
        self.tamagotchi = Tamagotchi()
        self.tamagotchi.load_state()
        
        # Create buttons
        button_y = WINDOW_HEIGHT - 120
        self.buttons = [
            Button(20, button_y, 80, 40, "Feed", self.tamagotchi.feed),
            Button(110, button_y, 80, 40, "Play", self.tamagotchi.play),
            Button(200, button_y, 80, 40, "Sleep", self.tamagotchi.sleep),
            Button(290, button_y, 80, 40, "Pet", self.tamagotchi.pet),
        ]
        
        # Save timer
        self.save_timer = 0
        self.last_update_time = pygame.time.get_ticks()
    
    def handle_events(self):
        """Handle input events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            # Handle button clicks
            for button in self.buttons:
                button.handle_event(event)
            
            # Keyboard shortcuts
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_f:
                    self.tamagotchi.feed()
                elif event.key == pygame.K_p:
                    self.tamagotchi.play()
                elif event.key == pygame.K_s:
                    self.tamagotchi.sleep()
                elif event.key == pygame.K_SPACE:
                    self.tamagotchi.pet()
                elif event.key == pygame.K_r and self.tamagotchi.state == State.DEAD:
                    self.tamagotchi.rebirth()
    
    def update(self):
        """Update game state"""
        current_time = pygame.time.get_ticks()
        delta_time = (current_time - self.last_update_time) / 1000.0
        self.last_update_time = current_time
        
        self.tamagotchi.update(delta_time * 60)  # Convert to frame-based
        
        # Save periodically
        self.save_timer += delta_time
        if self.save_timer > 30:  # Save every 30 seconds
            self.tamagotchi.save_state()
            self.save_timer = 0
    
    def draw(self):
        """Draw game to screen"""
        # Background
        self.screen.fill((220, 240, 255))
        
        # Draw decorative border
        pygame.draw.rect(self.screen, (100, 150, 200), (0, 0, WINDOW_WIDTH, WINDOW_HEIGHT), 5)
        
        # Draw title
        title = self.font_large.render(self.tamagotchi.name, True, (50, 50, 50))
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 20))
        self.screen.blit(title, title_rect)
        
        # Draw tamagotchi sprite
        sprite = PixelAssets.create_tamagotchi_sprite(80)
        if self.tamagotchi.state == State.SLEEPING:
            sprite = PixelAssets.create_sleeping_sprite(80)
        
        sprite_rect = sprite.get_rect(center=(WINDOW_WIDTH // 2, 150))
        self.screen.blit(sprite, sprite_rect)
        
        # Draw state indicator
        state_text = self.font_small.render(f"Status: {self.tamagotchi.state.name}", True, (100, 100, 100))
        self.screen.blit(state_text, (20, 120))
        
        # Draw health indicator
        health_color = (100, 200, 100) if self.tamagotchi.health > 50 else (200, 100, 100)
        if self.tamagotchi.health < 30:
            health_color = (200, 50, 50)
        
        # Draw stat bars
        stats_y = 250
        hunger_bar = PixelAssets.create_stat_bar("Hunger", self.tamagotchi.hunger, STAT_MAX, color=(255, 150, 100))
        happiness_bar = PixelAssets.create_stat_bar("Happiness", self.tamagotchi.happiness, STAT_MAX, color=(255, 200, 100))
        energy_bar = PixelAssets.create_stat_bar("Energy", self.tamagotchi.energy, STAT_MAX, color=(100, 200, 255))
        health_bar = PixelAssets.create_stat_bar("Health", self.tamagotchi.health, STAT_MAX, color=health_color)
        
        self.screen.blit(hunger_bar, (30, stats_y))
        self.screen.blit(happiness_bar, (30, stats_y + 35))
        self.screen.blit(energy_bar, (30, stats_y + 70))
        self.screen.blit(health_bar, (30, stats_y + 105))
        
        # Draw buttons
        for button in self.buttons:
            button.draw(self.screen)
        
        # Draw controls info
        controls_text = self.font_small.render("Keyboard: F=Feed, P=Play, S=Sleep, SPACE=Pet, ESC=Quit", True, (100, 100, 100))
        self.screen.blit(controls_text, (10, WINDOW_HEIGHT - 25))
        
        # Draw dead message
        if self.tamagotchi.state == State.DEAD:
            dead_text = self.font_large.render("RIP :(", True, (150, 50, 50))
            dead_rect = dead_text.get_rect(center=(WINDOW_WIDTH // 2, 200))
            self.screen.blit(dead_text, dead_rect)
            
            rebirth_text = self.font_small.render("Press R to rebirth", True, (150, 50, 50))
            rebirth_rect = rebirth_text.get_rect(center=(WINDOW_WIDTH // 2, 230))
            self.screen.blit(rebirth_text, rebirth_rect)
        
        pygame.display.flip()
    
    def run(self):
        """Main game loop"""
        try:
            while self.running:
                self.handle_events()
                self.update()
                self.draw()
                self.clock.tick(FPS)
        finally:
            self.tamagotchi.save_state()
            pygame.quit()

if __name__ == "__main__":
    game = Game()
    game.run()
