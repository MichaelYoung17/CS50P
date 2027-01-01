import pygame
import random
import sys

# Initialize Pygame
pygame.init()
pygame.mixer.init()

# Constants
FPS = 60
BOTTOM_PANEL = 150
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 400 + BOTTOM_PANEL
ACTION_WAIT_TIME = 60
ITEM_EFFECT = 15

# Colors
RED = (255, 0, 0)
GREEN = (0, 255, 0)
WHITE = (255, 255, 255)


def main():
    """Main game loop"""
    # Setup display
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption('The Dunwich Bummer')
    
    # Load assets
    font = pygame.font.SysFont('arial', 20, bold=True)
    background_img = pygame.image.load('img/bg/bg.png').convert_alpha()
    panel_img = pygame.image.load('img/ui/panel.png').convert_alpha()
    item_img = pygame.image.load('img/ui/item.png').convert_alpha()
    reticle_img = pygame.image.load('img/ui/reticle.png').convert_alpha()
    win_img = pygame.image.load('img/ui/win.png').convert_alpha()
    lose_img = pygame.image.load('img/ui/lose.png').convert_alpha()
    reset_img = pygame.image.load('img/ui/reset.png').convert_alpha()
    
    # Load and play music
    pygame.mixer.music.load('bgm/bgm.mp3')
    pygame.mixer.music.play(-1, 0.0)
    
    # Load sound effects
    eat_sfx = pygame.mixer.Sound('sfx/eat.mp3')
    gunfire_sfx = pygame.mixer.Sound('sfx/gunfire.mp3')
    flames_sfx = pygame.mixer.Sound('sfx/flames.mp3')
    
    # Create characters
    howard = Character(610, 330, 'Howard', 20, 5, 4, scale=1)
    cthulhu = Character(200, 150, 'Cthulhu', 50, 5, 0, scale=6)
    
    # Create health bars
    howard.health_bar = HealthBar(420, SCREEN_HEIGHT - BOTTOM_PANEL + 55, howard.hp, howard.max_hp)
    cthulhu.health_bar = HealthBar(60, SCREEN_HEIGHT - BOTTOM_PANEL + 55, cthulhu.hp, cthulhu.max_hp)
    
    # Create sprite group for damage text
    damage_text_group = pygame.sprite.Group()
    
    # Create buttons
    item_button = Button(screen, 610, SCREEN_HEIGHT - BOTTOM_PANEL + 45, item_img, 64, 64)
    reset_button = Button(screen, 555, -30, reset_img, 250, 150)
    
    # Game state variables
    current_character = 1
    total_characters = 2
    action_cooldown = 0
    game_over = 0
    click = False
    
    # Main game loop
    run = True
    while run:
        clock.tick(FPS)
        
        # Draw background and panel
        screen.blit(background_img, (0, 0))
        screen.blit(panel_img, (0, SCREEN_HEIGHT - BOTTOM_PANEL))
        
        # Draw character stats
        draw_text(screen, f'{howard.name} HP: {howard.hp}', font, WHITE, 
                420, SCREEN_HEIGHT - BOTTOM_PANEL + 30)
        draw_text(screen, f'{cthulhu.name} HP: {cthulhu.hp}', font, WHITE, 
                60, SCREEN_HEIGHT - BOTTOM_PANEL + 30)
        
        # Draw health bars
        howard.health_bar.draw(screen, howard.hp)
        cthulhu.health_bar.draw(screen, cthulhu.hp)
        
        # Update and draw characters
        howard.update()
        howard.draw(screen)
        cthulhu.update()
        cthulhu.draw(screen)
        
        # Update and draw damage text
        damage_text_group.update()
        damage_text_group.draw(screen)
        
        # Handle mouse cursor and targeting
        attack = False
        item = False
        target = None
        pos = pygame.mouse.get_pos()
        
        if game_over == 0:
            if cthulhu.hitbox.collidepoint(pos):
                pygame.mouse.set_visible(False)
                screen.blit(reticle_img, pos)
                if click:
                    attack = True
                    target = cthulhu
            else:
                pygame.mouse.set_visible(True)
        else:
            pygame.mouse.set_visible(True)
        
        # Handle item button
        if item_button.draw():
            item = True
        draw_text(screen, str(howard.items), font, WHITE, 
                646, SCREEN_HEIGHT - BOTTOM_PANEL + 80)
        
        # Game logic
        if game_over == 0:
            # Howard's turn
            if howard.alive:
                if current_character == 1:
                    action_cooldown += 1
                    if action_cooldown >= ACTION_WAIT_TIME:
                        if attack and target:
                            damage = calculate_damage(howard.strength)
                            target.hp -= damage
                            target.hurt()
                            if target.hp < 1:
                                target.hp = 0
                                target.alive = False
                                target.death()
                            damage_text = DamageText(target.hitbox.centerx, target.hitbox.top, 
                                                    str(damage), RED, font)
                            damage_text_group.add(damage_text)
                            howard.action = 1
                            howard.frame_index = 0
                            howard.update_time = pygame.time.get_ticks()
                            gunfire_sfx.play()
                            current_character += 1
                            action_cooldown = 0
                        elif item:
                            if howard.items > 0:
                                heal_amount = calculate_heal_amount(howard.hp, howard.max_hp, ITEM_EFFECT)
                                howard.hp += heal_amount
                                howard.items -= 1
                                eat_sfx.play()
                                damage_text = DamageText(howard.rect.centerx, howard.rect.y, 
                                                        str(heal_amount), GREEN, font)
                                damage_text_group.add(damage_text)
                                current_character += 1
                                action_cooldown = 0
            else:
                game_over = -1
            
            # Cthulhu's turn
            if cthulhu.alive:
                if current_character == 2:
                    action_cooldown += 1
                    if action_cooldown >= ACTION_WAIT_TIME:
                        damage = calculate_damage(cthulhu.strength)
                        howard.hp -= damage
                        howard.hurt()
                        if howard.hp < 1:
                            howard.hp = 0
                            howard.alive = False
                            howard.death()
                        damage_text = DamageText(howard.hitbox.centerx, howard.hitbox.top, 
                                                str(damage), RED, font)
                        damage_text_group.add(damage_text)
                        cthulhu.action = 1
                        cthulhu.frame_index = 0
                        cthulhu.update_time = pygame.time.get_ticks()
                        flames_sfx.play()
                        current_character += 1
                        action_cooldown = 0
            else:
                game_over = 1
            
            # Reset turn counter
            if current_character > total_characters:
                current_character = 1
        
        # Handle game over screen
        if game_over != 0:
            if game_over == 1:
                screen.blit(win_img, (140, 35))
            elif game_over == -1:
                screen.blit(lose_img, (140, 35))
            if reset_button.draw():
                howard.reset()
                cthulhu.reset()
                current_character = 1
                action_cooldown = 0
                game_over = 0
        
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                click = True
            if event.type == pygame.MOUSEBUTTONUP:
                click = False
        
        pygame.display.update()


def draw_text(surface, text, font, color, x, y):
    """
    Draw text on the screen.
    
    Args:
        surface: Pygame surface to draw on
        text: Text string to display
        font: Pygame font object
        color: RGB color tuple
        x: X coordinate
        y: Y coordinate
    """
    img = font.render(text, True, color)
    surface.blit(img, (x, y))


def calculate_damage(strength):
    """
    Calculate damage with random variance.
    
    Args:
        strength: Base strength value
    
    Returns:
        Total damage as integer
    """
    rand = random.randint(-5, 5)
    damage = strength + rand
    return max(0, damage)  # Ensure damage is never negative


def calculate_heal_amount(current_hp, max_hp, item_effect):
    """
    Calculate healing amount without exceeding max HP.
    
    Args:
        current_hp: Current hit points
        max_hp: Maximum hit points
        item_effect: Healing power of the item
    
    Returns:
        Actual heal amount as integer
    """
    missing_hp = max_hp - current_hp
    if missing_hp > item_effect:
        return item_effect
    else:
        return missing_hp


def is_game_over(player_alive, enemy_alive):
    """
    Check game over condition.
    
    Args:
        player_alive: Boolean if player is alive
        enemy_alive: Boolean if enemy is alive
    
    Returns:
        1 if player wins, -1 if player loses, 0 if game continues
    """
    if not player_alive:
        return -1
    elif not enemy_alive:
        return 1
    else:
        return 0


class Character:
    """Represents a game character (player or enemy)."""
    def __init__(self, x, y, name, max_hp, strength, items, scale=1):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp
        self.strength = strength
        self.start_items = items
        self.items = items
        self.alive = True
        self.animation_list = []
        self.frame_index = 0
        self.action = 0  # 0=idle, 1=attack, 2=hurt, 3=death
        self.update_time = pygame.time.get_ticks()
        
        # Load all animations
        self._load_animations(name, scale)
        
        # Setup rect and hitbox
        self.image = self.animation_list[self.action][self.frame_index]
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        
        # Create smaller hitbox for targeting
        self.hitbox_width = int(self.rect.width * 0.25)
        self.hitbox_height = int(self.rect.height * 0.3)
        self.hitbox = pygame.Rect(0, 0, self.hitbox_width, self.hitbox_height)
        self.hitbox.center = self.rect.center
    
    def _load_animations(self, name, scale):
        """Load all animation frames for the character."""
        animation_types = [
            ('idle', 17),
            ('attack', 8),
            ('hurt', 5),
            ('death', 11)
        ]
        
        for anim_type, frame_count in animation_types:
            temp_list = []
            for i in range(frame_count):
                image = pygame.image.load(f'img/{name}/{anim_type}/{i}.png').convert_alpha()
                w, h = image.get_size()
                scaled_image = pygame.transform.scale(image, (int(w * scale), int(h * scale)))
                temp_list.append(scaled_image)
            self.animation_list.append(temp_list)
    
    def update(self):
        """Update character animation."""
        animation_cooldown = 100
        self.image = self.animation_list[self.action][self.frame_index]
        
        if pygame.time.get_ticks() - self.update_time > animation_cooldown:
            self.update_time = pygame.time.get_ticks()
            self.frame_index += 1
        
        if self.frame_index >= len(self.animation_list[self.action]):
            if self.action == 3:  # Death animation stays on last frame
                self.frame_index = len(self.animation_list[self.action]) - 1
            else:
                self.idle()
        
        # Update hitbox position
        self.hitbox.center = self.rect.center
    
    def idle(self):
        """Set character to idle animation."""
        self.action = 0
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()
    
    def hurt(self):
        """Set character to hurt animation."""
        self.action = 2
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()
    
    def death(self):
        """Set character to death animation."""
        self.action = 3
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()
    
    def reset(self):
        """Reset character to starting state."""
        self.alive = True
        self.items = self.start_items
        self.hp = self.max_hp
        self.frame_index = 0
        self.action = 0
        self.update_time = pygame.time.get_ticks()
    
    def draw(self, surface):
        """Draw character on screen."""
        surface.blit(self.image, self.rect)


class HealthBar:
    """Visual health bar display."""
    def __init__(self, x, y, hp, max_hp):
        self.x = x
        self.y = y
        self.hp = hp
        self.max_hp = max_hp
    
    def draw(self, surface, hp):
        """Draw health bar."""
        self.hp = hp
        ratio = self.hp / self.max_hp
        pygame.draw.rect(surface, RED, (self.x, self.y, 150, 20))
        pygame.draw.rect(surface, WHITE, (self.x, self.y, 150 * ratio, 20))


class DamageText(pygame.sprite.Sprite):
    """Floating damage/heal numbers."""
    def __init__(self, x, y, damage, color, font):
        pygame.sprite.Sprite.__init__(self)
        self.image = font.render(damage, True, color)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.counter = 0
    
    def update(self):
        """Move text upward and remove after delay"""
        self.rect.y -= 1
        self.counter += 1
        if self.counter > 20:
            self.kill()


class Button:
    """Clickable button UI element."""
    def __init__(self, surface, x, y, image, size_x, size_y):
        self.image = pygame.transform.scale(image, (size_x, size_y))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.clicked = False
        self.surface = surface
    
    def draw(self):
        """Draw button and handle click detection."""
        action = False
        pos = pygame.mouse.get_pos()
        
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and not self.clicked:
                action = True
                self.clicked = True
        
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False
        
        self.surface.blit(self.image, (self.rect.x, self.rect.y))
        return action


if __name__ == "__main__":
    main()
