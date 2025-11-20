"""
DocTamagotchi - A Documentation Health Monitor
Learn documentation best practices through interactive gameplay!

This game teaches technical writers, PMs, and engineers about the importance
of maintaining documentation health through four key metrics.
"""

import pygame
import json
import os
from datetime import datetime
from enum import Enum
from typing import Optional, Tuple
import random

# Constants
WINDOW_WIDTH = 500
WINDOW_HEIGHT = 700
FPS = 60
STAT_DECAY_RATE = 0.001
STAT_MAX = 100
STAT_MIN = 0

class DocState(Enum):
    HEALTHY = 1
    UPDATING = 2  # Updating docs
    REVIEWING = 3  # Reviewing/editing
    ORGANIZING = 4  # Organizing structure
    AUDITING = 5   # Auditing quality
    STALE = 6      # Documentation is outdated
    OBSOLETE = 7   # Documentation is obsolete/dead

class DocTamagotchi:
    """Documentation health monitor"""
    
    def __init__(self):
        # Documentation metrics (0-100 scale)
        self.clarity = 70        # How clear is the documentation?
        self.completeness = 65   # How comprehensive?
        self.currency = 80       # How up-to-date?
        self.consistency = 75    # How consistent in style?
        self.health = 72.5       # Overall documentation health (average)
        
        # Metadata
        self.doc_name = "My Docs"
        self.state = DocState.HEALTHY
        self.state_timer = 0
        self.animation_frame = 0
        self.last_updated = datetime.now()
        self.pages_count = 42
        self.version = "1.0"
        
        # Track performance
        self.total_updates = 0
        self.total_reviews = 0
        self.total_audits = 0
        self.days_active = 0
    
    def update(self, delta_time: float):
        """Update documentation metrics based on time passed"""
        if self.state == DocState.OBSOLETE:
            return
        
        # Natural decay of metrics over time
        # Documentation decays if not actively maintained
        self.clarity = max(STAT_MIN, self.clarity - STAT_DECAY_RATE * delta_time * 8)
        self.completeness = max(STAT_MIN, self.completeness - STAT_DECAY_RATE * delta_time * 12)
        self.currency = max(STAT_MIN, self.currency - STAT_DECAY_RATE * delta_time * 15)  # Decays fastest
        self.consistency = max(STAT_MIN, self.consistency - STAT_DECAY_RATE * delta_time * 10)
        
        # Calculate overall health
        self.health = (self.clarity + self.completeness + self.currency + self.consistency) / 4
        
        # Determine state based on health
        if self.health < 20:
            self.state = DocState.OBSOLETE
        elif self.health < 40:
            self.state = DocState.STALE
        else:
            self.state = DocState.HEALTHY
        
        # Update state timers
        if self.state_timer > 0:
            self.state_timer -= delta_time
        else:
            if self.state in [DocState.UPDATING, DocState.REVIEWING, 
                            DocState.ORGANIZING, DocState.AUDITING]:
                self.state = DocState.HEALTHY
        
        # Animation
        self.animation_frame = (self.animation_frame + 0.1) % 4
    
    def update_docs(self):
        """Update documentation content (increase currency & completeness)"""
        if self.state == DocState.OBSOLETE:
            return False
        
        self.currency = min(STAT_MAX, self.currency + 35)
        self.completeness = min(STAT_MAX, self.completeness + 20)
        self.health = min(STAT_MAX, self.health + 15)
        self.state = DocState.UPDATING
        self.state_timer = 1.2
        self.total_updates += 1
        self.last_updated = datetime.now()
        return True
    
    def review_and_edit(self):
        """Review and edit documentation (increase clarity)"""
        if self.state == DocState.OBSOLETE:
            return False
        
        if self.completeness < 30:  # Can't review incomplete docs
            return False
        
        self.clarity = min(STAT_MAX, self.clarity + 30)
        self.consistency = min(STAT_MAX, self.consistency + 15)
        self.health = min(STAT_MAX, self.health + 12)
        self.state = DocState.REVIEWING
        self.state_timer = 1.5
        self.total_reviews += 1
        return True
    
    def organize_structure(self):
        """Organize documentation structure (increase consistency)"""
        if self.state == DocState.OBSOLETE:
            return False
        
        self.consistency = min(STAT_MAX, self.consistency + 25)
        self.clarity = min(STAT_MAX, self.clarity + 10)
        self.completeness = min(STAT_MAX, self.completeness + 8)
        self.health = min(STAT_MAX, self.health + 10)
        self.state = DocState.ORGANIZING
        self.state_timer = 1.8
        return True
    
    def audit_quality(self):
        """Audit documentation quality (identify gaps & issues)"""
        if self.state == DocState.OBSOLETE:
            return False
        
        # Auditing reveals and fixes small issues
        self.completeness = min(STAT_MAX, self.completeness + 18)
        self.clarity = min(STAT_MAX, self.clarity + 8)
        self.consistency = min(STAT_MAX, self.consistency + 12)
        self.health = min(STAT_MAX, self.health + 10)
        self.state = DocState.AUDITING
        self.state_timer = 1.0
        self.total_audits += 1
        return True
    
    def refresh_documentation(self):
        """Complete refresh (rebirth) - start fresh with new documentation"""
        self.__init__()
    
    def save_state(self, filename: str = "doctamagotchi_save.json"):
        """Save documentation health state"""
        data = {
            "clarity": self.clarity,
            "completeness": self.completeness,
            "currency": self.currency,
            "consistency": self.consistency,
            "health": self.health,
            "doc_name": self.doc_name,
            "state": self.state.name,
            "pages_count": self.pages_count,
            "version": self.version,
            "total_updates": self.total_updates,
            "total_reviews": self.total_reviews,
            "total_audits": self.total_audits,
            "days_active": self.days_active,
            "last_saved": datetime.now().isoformat()
        }
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_state(self, filename: str = "doctamagotchi_save.json"):
        """Load documentation health state"""
        if not os.path.exists(filename):
            return False
        
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            
            self.clarity = data.get("clarity", 70)
            self.completeness = data.get("completeness", 65)
            self.currency = data.get("currency", 80)
            self.consistency = data.get("consistency", 75)
            self.health = data.get("health", 72.5)
            self.doc_name = data.get("doc_name", "My Docs")
            self.pages_count = data.get("pages_count", 42)
            self.version = data.get("version", "1.0")
            self.total_updates = data.get("total_updates", 0)
            self.total_reviews = data.get("total_reviews", 0)
            self.total_audits = data.get("total_audits", 0)
            self.days_active = data.get("days_active", 0)
            return True
        except Exception as e:
            print(f"Error loading save file: {e}")
            return False

class EducationTip:
    """Educational content about documentation best practices"""
    
    TIPS = {
        "clarity": [
            "Clear docs reduce support tickets by 40%",
            "Use simple language and short sentences",
            "Include examples for complex concepts",
            "Regular technical reviews improve clarity",
            "Clarity = users can understand without help"
        ],
        "completeness": [
            "Incomplete docs frustrate users most",
            "Document edge cases and error scenarios",
            "Include troubleshooting sections",
            "Completeness = all user scenarios covered",
            "Missing features are discovered by users first"
        ],
        "currency": [
            "Outdated docs are worse than no docs",
            "Update docs with every product release",
            "Currency = up-to-date with latest version",
            "Stale docs create tech support burden",
            "Version tracking prevents confusion"
        ],
        "consistency": [
            "Inconsistent docs confuse users",
            "Use style guides for all documentation",
            "Maintain consistent terminology",
            "Consistency = predictable navigation",
            "One source of truth is essential"
        ],
        "health": [
            "Documentation is a living system",
            "Plan doc maintenance as ongoing work",
            "Health = sum of all doc metrics",
            "Prevention > remediation",
            "Good docs save time and money"
        ]
    }
    
    @staticmethod
    def get_random_tip(metric: str = None) -> str:
        """Get a random educational tip"""
        if metric and metric in EducationTip.TIPS:
            return random.choice(EducationTip.TIPS[metric])
        else:
            all_tips = []
            for tips in EducationTip.TIPS.values():
                all_tips.extend(tips)
            return random.choice(all_tips)

class Button:
    """Interactive button class"""
    
    def __init__(self, x: int, y: int, width: int, height: int, text: str, 
                 description: str, callback):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.description = description
        self.callback = callback
        self.hovered = False
    
    def draw(self, screen: pygame.Surface, font_small: pygame.font.Font):
        """Draw button to screen"""
        color = (120, 170, 220) if self.hovered else (100, 150, 200)
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, (50, 100, 150), self.rect, 3)
        
        text_surface = font_small.render(self.text, True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
    
    def handle_event(self, event: pygame.event.EventType) -> bool:
        """Handle mouse events"""
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.hovered and self.rect.collidepoint(event.pos):
                self.callback()
                return True
        return False

class DocGame:
    """Main game class for DocTamagotchi"""
    
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("📚 DocTamagotchi - Documentation Health Monitor")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Fonts
        self.font_large = pygame.font.Font(None, 36)
        self.font_medium = pygame.font.Font(None, 24)
        self.font_small = pygame.font.Font(None, 16)
        self.font_tiny = pygame.font.Font(None, 12)
        
        # Game state
        self.docs = DocTamagotchi()
        self.docs.load_state()
        
        # Create buttons
        button_y = WINDOW_HEIGHT - 160
        self.buttons = [
            Button(30, button_y, 100, 50, "Update", 
                  "Refresh content", self.docs.update_docs),
            Button(145, button_y, 100, 50, "Review",
                  "Improve clarity", self.docs.review_and_edit),
            Button(260, button_y, 100, 50, "Organize",
                  "Organize structure", self.docs.organize_structure),
            Button(375, button_y, 100, 50, "Audit",
                  "Check quality", self.docs.audit_quality),
        ]
        
        # Display state
        self.current_tip = EducationTip.get_random_tip()
        self.tip_timer = 10.0  # Show tip for 10 seconds
        self.save_timer = 0
        self.last_update_time = pygame.time.get_ticks()
    
    def handle_events(self):
        """Handle input events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            # Handle buttons
            for button in self.buttons:
                button.handle_event(event)
            
            # Keyboard shortcuts
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_u:
                    self.docs.update_docs()
                elif event.key == pygame.K_r:
                    self.docs.review_and_edit()
                elif event.key == pygame.K_o:
                    self.docs.organize_structure()
                elif event.key == pygame.K_a:
                    self.docs.audit_quality()
                elif event.key == pygame.K_SPACE:
                    self.docs.refresh_documentation()
    
    def update(self):
        """Update game state"""
        current_time = pygame.time.get_ticks()
        delta_time = (current_time - self.last_update_time) / 1000.0
        self.last_update_time = current_time
        
        self.docs.update(delta_time * 60)
        
        # Save periodically
        self.save_timer += delta_time
        if self.save_timer > 30:
            self.docs.save_state()
            self.save_timer = 0
        
        # Update tip
        self.tip_timer -= delta_time
        if self.tip_timer < 0:
            self.current_tip = EducationTip.get_random_tip()
            self.tip_timer = 8.0
    
    def draw_stat_bar(self, label: str, value: float, x: int, y: int, 
                     color: Tuple[int, int, int], width: int = 120):
        """Draw a stat bar"""
        # Label
        label_text = self.font_small.render(label, True, (50, 50, 50))
        self.screen.blit(label_text, (x, y))
        
        # Bar background
        pygame.draw.rect(self.screen, (200, 200, 200), (x, y + 20, width, 18))
        
        # Bar fill
        fill_width = (value / STAT_MAX) * width
        pygame.draw.rect(self.screen, color, (x, y + 20, fill_width, 18))
        
        # Border
        pygame.draw.rect(self.screen, (0, 0, 0), (x, y + 20, width, 18), 2)
        
        # Value text
        value_text = self.font_tiny.render(f"{int(value)}%", True, (0, 0, 0))
        self.screen.blit(value_text, (x + width + 5, y + 20))
    
    def draw(self):
        """Draw game to screen"""
        # Background
        self.screen.fill((240, 248, 255))
        
        # Header
        pygame.draw.rect(self.screen, (70, 130, 180), (0, 0, WINDOW_WIDTH, 50))
        title = self.font_large.render("📚 DocTamagotchi", True, (255, 255, 255))
        self.screen.blit(title, (WINDOW_WIDTH // 2 - title.get_width() // 2, 10))
        
        # Document name
        doc_info = self.font_small.render(
            f"{self.docs.doc_name} v{self.docs.version}", 
            True, (50, 50, 50)
        )
        self.screen.blit(doc_info, (20, 65))
        
        # Status indicator
        if self.docs.state == DocState.OBSOLETE:
            status_text = "🔴 OBSOLETE"
            status_color = (200, 50, 50)
        elif self.docs.state == DocState.STALE:
            status_text = "🟡 STALE"
            status_color = (255, 200, 0)
        else:
            status_text = "🟢 HEALTHY"
            status_color = (50, 150, 50)
        
        status = self.font_small.render(status_text, True, status_color)
        self.screen.blit(status, (WINDOW_WIDTH - status.get_width() - 20, 65))
        
        # Documentation metrics
        metrics_y = 100
        self.draw_stat_bar("Clarity", self.docs.clarity, 30, metrics_y, (100, 200, 255))
        self.draw_stat_bar("Completeness", self.docs.completeness, 30, metrics_y + 50, (100, 255, 100))
        self.draw_stat_bar("Currency", self.docs.currency, 30, metrics_y + 100, (255, 200, 100))
        self.draw_stat_bar("Consistency", self.docs.consistency, 30, metrics_y + 150, (255, 150, 200))
        
        # Overall health
        pygame.draw.rect(self.screen, (230, 230, 250), (30, metrics_y + 210, 440, 40))
        pygame.draw.rect(self.screen, (70, 130, 180), (30, metrics_y + 210, 440, 40), 3)
        
        health_label = self.font_medium.render("Overall Documentation Health", True, (50, 50, 50))
        self.screen.blit(health_label, (50, metrics_y + 215))
        
        health_value = self.font_large.render(f"{self.docs.health:.1f}%", True, (70, 130, 180))
        self.screen.blit(health_value, (WINDOW_WIDTH - 80, metrics_y + 215))
        
        # Educational tip
        pygame.draw.rect(self.screen, (255, 250, 205), (20, 350, WINDOW_WIDTH - 40, 60))
        pygame.draw.rect(self.screen, (184, 134, 11), (20, 350, WINDOW_WIDTH - 40, 60), 2)
        
        tip_label = self.font_small.render("💡 Tip:", True, (184, 134, 11))
        self.screen.blit(tip_label, (30, 360))
        
        # Wrap tip text
        tip_words = self.current_tip.split()
        tip_line1 = " ".join(tip_words[:7])
        tip_line2 = " ".join(tip_words[7:])
        
        tip_text1 = self.font_tiny.render(tip_line1, True, (0, 0, 0))
        tip_text2 = self.font_tiny.render(tip_line2, True, (0, 0, 0))
        
        self.screen.blit(tip_text1, (60, 360))
        self.screen.blit(tip_text2, (60, 375))
        
        # Action buttons
        for button in self.buttons:
            button.draw(self.screen, self.font_small)
        
        # Instructions
        instr_y = WINDOW_HEIGHT - 65
        instr = self.font_tiny.render(
            "U=Update  R=Review  O=Organize  A=Audit  SPACE=Refresh  ESC=Quit",
            True, (100, 100, 100)
        )
        self.screen.blit(instr, (20, instr_y))
        
        # Stats
        stats_text = self.font_tiny.render(
            f"Updates: {self.docs.total_updates}  Reviews: {self.docs.total_reviews}  "
            f"Audits: {self.docs.total_audits}",
            True, (100, 100, 100)
        )
        self.screen.blit(stats_text, (20, instr_y + 15))
        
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
            self.docs.save_state()
            pygame.quit()

if __name__ == "__main__":
    game = DocGame()
    game.run()
