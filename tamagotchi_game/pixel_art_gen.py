"""
Advanced pixel art generator for Tamagotchi sprites
"""

import pygame
import numpy as np
from typing import Tuple

class PixelArtGenerator:
    """Generate detailed pixel art sprites"""
    
    @staticmethod
    def draw_pixel_block(surface: pygame.Surface, x: int, y: int, 
                         size: int, color: Tuple[int, int, int], alpha: int = 255):
        """Draw a single pixel block with optional transparency"""
        rect = pygame.Rect(x, y, size, size)
        s = pygame.Surface((size, size))
        s.set_alpha(alpha)
        s.fill(color)
        surface.blit(s, rect)
    
    @staticmethod
    def create_happy_expression(surface: pygame.Surface, cx: int, cy: int, size: int, color: Tuple[int, int, int]):
        """Draw happy face expression"""
        # Eyes (big and sparkly)
        pygame.draw.circle(surface, (0, 0, 0), (cx - 8, cy - 3), 4)
        pygame.draw.circle(surface, (0, 0, 0), (cx + 8, cy - 3), 4)
        pygame.draw.circle(surface, (255, 255, 255), (cx - 6, cy - 4), 2)  # Shine
        pygame.draw.circle(surface, (255, 255, 255), (cx + 10, cy - 4), 2)
        
        # Happy mouth
        pygame.draw.arc(surface, (0, 0, 0), pygame.Rect(cx - 10, cy + 2, 20, 10), 0, 3.14, 3)
    
    @staticmethod
    def create_sad_expression(surface: pygame.Surface, cx: int, cy: int, size: int, color: Tuple[int, int, int]):
        """Draw sad face expression"""
        # Eyes (droopy)
        pygame.draw.circle(surface, (0, 0, 0), (cx - 8, cy - 2), 4)
        pygame.draw.circle(surface, (0, 0, 0), (cx + 8, cy - 2), 4)
        
        # Sad mouth
        pygame.draw.arc(surface, (0, 0, 0), pygame.Rect(cx - 10, cy + 5, 20, 8), 3.14, 6.28, 3)
    
    @staticmethod
    def create_neutral_expression(surface: pygame.Surface, cx: int, cy: int, size: int, color: Tuple[int, int, int]):
        """Draw neutral face expression"""
        # Eyes
        pygame.draw.circle(surface, (0, 0, 0), (cx - 8, cy - 3), 4)
        pygame.draw.circle(surface, (0, 0, 0), (cx + 8, cy - 3), 4)
        
        # Line mouth
        pygame.draw.line(surface, (0, 0, 0), (cx - 8, cy + 3), (cx + 8, cy + 3), 2)
    
    @staticmethod
    def create_detailed_tamagotchi(size: int = 80, emotion: str = "neutral") -> pygame.Surface:
        """Create a more detailed tamagotchi sprite"""
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        surface.fill((0, 0, 0, 0))
        
        # Main body color
        body_color = (255, 200, 80)
        darker_body = (240, 180, 60)
        
        # Draw body (rounded bottom)
        pygame.draw.ellipse(surface, body_color, (size // 2 - 18, size // 2, 36, 28))
        pygame.draw.rect(surface, body_color, (size // 2 - 18, size // 2 + 5, 36, 15))
        
        # Body outline
        pygame.draw.ellipse(surface, (150, 120, 40), (size // 2 - 18, size // 2, 36, 28), 2)
        
        # Draw head
        pygame.draw.circle(surface, body_color, (size // 2, size // 2 - 12), 16)
        pygame.draw.circle(surface, (150, 120, 40), (size // 2, size // 2 - 12), 16, 2)
        
        # Draw ears
        pygame.draw.circle(surface, body_color, (size // 2 - 16, size // 2 - 22), 6)
        pygame.draw.circle(surface, (150, 120, 40), (size // 2 - 16, size // 2 - 22), 6, 1)
        
        pygame.draw.circle(surface, body_color, (size // 2 + 16, size // 2 - 22), 6)
        pygame.draw.circle(surface, (150, 120, 40), (size // 2 + 16, size // 2 - 22), 6, 1)
        
        # Draw face based on emotion
        if emotion == "happy":
            PixelArtGenerator.create_happy_expression(surface, size // 2, size // 2 - 12, size, body_color)
        elif emotion == "sad":
            PixelArtGenerator.create_sad_expression(surface, size // 2, size // 2 - 12, size, body_color)
        else:
            PixelArtGenerator.create_neutral_expression(surface, size // 2, size // 2 - 12, size, body_color)
        
        # Draw feet
        foot_y = size // 2 + 28
        pygame.draw.rect(surface, darker_body, (size // 2 - 14, foot_y, 8, 10))
        pygame.draw.rect(surface, darker_body, (size // 2 + 6, foot_y, 8, 10))
        pygame.draw.rect(surface, (150, 120, 40), (size // 2 - 14, foot_y, 8, 10), 1)
        pygame.draw.rect(surface, (150, 120, 40), (size // 2 + 6, foot_y, 8, 10), 1)
        
        # Draw belly spot
        pygame.draw.circle(surface, (255, 220, 120), (size // 2, size // 2 + 5), 8)
        
        return surface
    
    @staticmethod
    def create_pixelated_background(width: int, height: int, pixel_size: int = 4) -> pygame.Surface:
        """Create a pixelated checkered background"""
        surface = pygame.Surface((width, height))
        
        # Create checkerboard pattern
        colors = [(220, 240, 255), (200, 230, 255)]
        color_index = 0
        
        for y in range(0, height, pixel_size):
            for x in range(0, width, pixel_size):
                color = colors[color_index % 2]
                pygame.draw.rect(surface, color, (x, y, pixel_size, pixel_size))
                color_index += 1
            color_index += 1
        
        return surface
    
    @staticmethod
    def create_animated_heart(size: int = 24) -> pygame.Surface:
        """Create a heart sprite for love/happiness"""
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        
        # Simple heart shape
        heart_points = [
            (size // 2, size // 2 + 5),
            (size // 4, size // 4),
            (size // 4 - 3, size // 4 - 3),
            (size // 2, size // 4 - 2),
            (size * 3 // 4 + 3, size // 4 - 3),
            (size * 3 // 4, size // 4),
            (size // 2, size // 2 + 5),
        ]
        
        pygame.draw.polygon(surface, (255, 100, 100), heart_points)
        pygame.draw.polygon(surface, (200, 50, 50), heart_points, 2)
        
        return surface
    
    @staticmethod
    def create_food_sprite(size: int = 24) -> pygame.Surface:
        """Create a food/fruit sprite"""
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        
        # Apple
        pygame.draw.circle(surface, (200, 50, 50), (size // 2, size // 2), size // 3)
        pygame.draw.circle(surface, (150, 30, 30), (size // 2, size // 2), size // 3, 2)
        
        # Stem
        pygame.draw.line(surface, (100, 150, 50), (size // 2, size // 2 - size // 3), 
                        (size // 2, size // 2 - size // 2), 2)
        
        return surface
    
    @staticmethod
    def create_sleeping_zzz(size: int = 64) -> pygame.Surface:
        """Create a sleeping sprite with Z's"""
        surface = PixelArtGenerator.create_detailed_tamagotchi(size, emotion="neutral")
        
        # Add Z's at different positions
        font = pygame.font.Font(None, 18)
        
        # Z1
        z1 = font.render("Z", True, (100, 100, 100))
        surface.blit(z1, (size - 25, size - 45))
        
        # Z2 (faded)
        z2 = font.render("Z", True, (150, 150, 150))
        surface.blit(z2, (size - 35, size - 55))
        
        # Z3 (more faded)
        z3 = font.render("Z", True, (200, 200, 200))
        surface.blit(z3, (size - 45, size - 65))
        
        return surface

if __name__ == "__main__":
    # Test the pixel art generator
    pygame.init()
    
    # Create a test window
    screen = pygame.display.set_mode((400, 300))
    pygame.display.set_caption("Pixel Art Test")
    
    # Generate sprites
    happy_sprite = PixelArtGenerator.create_detailed_tamagotchi(80, "happy")
    sad_sprite = PixelArtGenerator.create_detailed_tamagotchi(80, "sad")
    neutral_sprite = PixelArtGenerator.create_detailed_tamagotchi(80, "neutral")
    sleeping_sprite = PixelArtGenerator.create_sleeping_zzz(80)
    
    clock = pygame.time.Clock()
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        screen.fill((240, 240, 240))
        
        # Draw sprites
        screen.blit(happy_sprite, (20, 20))
        screen.blit(sad_sprite, (120, 20))
        screen.blit(neutral_sprite, (220, 20))
        screen.blit(sleeping_sprite, (110, 130))
        
        # Labels
        font = pygame.font.Font(None, 16)
        screen.blit(font.render("Happy", True, (0, 0, 0)), (40, 110))
        screen.blit(font.render("Sad", True, (0, 0, 0)), (140, 110))
        screen.blit(font.render("Neutral", True, (0, 0, 0)), (230, 110))
        screen.blit(font.render("Sleeping", True, (0, 0, 0)), (130, 220))
        
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
