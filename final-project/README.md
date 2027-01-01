<img width="1536" height="1024" alt="the_dunwich_bummer_title_screen" src="https://github.com/user-attachments/assets/15a4eac4-37c1-4e1f-9a7c-1a95a0d3431f" />

#### Video Demo: <https://youtu.be/Rwdcr8VfrCU>

#### Description: 

**The Dunwich Bummer** features turn-based combat with a Lovecraftian horror theme where you play as a Tommygun-toting gangster (aptly named Howard) facing off against Cthulhu himself. Built using Pygame, this project combines classic RPG battle mechanics with dark atmospheric visuals and (cheesy) sound design while eschewing the explanation of a mere mortal being able to harm a Great Old One with some lead.

## Overview

This program was written as my final project for CS50's Introduction to Programming with Python (CS50P). It demonstrates object-oriented programming and unit testing.

Unlike a traditional RPG where the player explores dungeons and levels up, The Dunwich Bummer focuses entirely on a single boss battle. You must strategically attack and use a healing item to defeat Cthulhu before he overwhelms you.

## Game Mechanics

The game follows classic turn-based RPG combat:

1. **Player Turn**: Click on Cthulhu (when the reticle appears) to attack, or click the chocolate bar button to heal
2. **Enemy Turn**: Cthulhu automatically attacks after your action
3. **Combat Stats**: 
   - Howard starts with 20 HP and 5 strength
   - Cthulhu has 50 HP and 5 strength
   - Each attack has random variance (±5 damage)
   - Chocolate bars restore 15 HP (you start with 4)
4. **Win Condition**: Reduce Cthulhu's HP to 0
5. **Lose Condition**: Your HP drops to 0

## Controls
- **Mouse Click**: Attack Cthulhu (when reticle appears)
- **Chocolate Bar Button**: Uses healing item to restore 15 HP
- **Reset Button**: Restart game (appears on win/loss condition)

## Files in This Project

### project.py
The main game file containing all game logic, classes, and the main game loop.

**Key Functions:**
- `main()`: The primary game loop that initializes Pygame, loads assets, manages game state, handles events, and orchestrates the battle sequence.

- `draw_text(surface, text, font, color, x, y)`: A utility function for rendering text on screen. This separated function makes text rendering reusable throughout the game.

- `calculate_damage(strength)`: Computes attack damage by adding random variance (±5 damage) to the base strength value but ensures a non-negative integer. This function is testable because it has no Pygame dependencies and performs pure math logic.

- `calculate_heal_amount(current_hp, max_hp, item_effect)`: Determines how much HP to restore when using a healing item, ensuring the player never exceeds their maximum HP. This prevents a bug where healing at something like 15/20 HP would put the player at 30/20.

- `is_game_over(player_alive, enemy_alive)`: Checks win/loss conditions and returns 1 (win), -1 (loss), or 0 (continue).

**Classes:**
- `Character`: Represents both the player and enemy, handling sprite animation (idle, attack, hurt, death), hit points, strength, items, and hitbox management. The class loads and manages 41 animation frames total per character.

- `HealthBar`: Visual HP bar display that shows current health as a ratio of max health using white and red colored rectangles. The more HP lost, the greater proportion of red the rectangle's color becomes.

- `DamageText`: Floating damage/heal numbers that appear above characters and rise upward before disappearing.

- `Button`: Clickable UI button with hover detection and click handling for the potion button and reset button.

### test_project.py
Contains unit tests for all testable functions using pytest.

### requirements.txt
Lists the single dependency for this project: pygame 2.6.1

### Asset Files
The project includes a few asset folders:
- `bgm/` - Background music
- `img/bg/` - Background image
- `img/Cthulhu/` - Enemy sprite animations
- `img/Howard/` - Player sprite animations
- `img/ui/` - UI elements
- `sfx/` - Sound effects

## Design Decisions

### Why Pygame?
I chose Pygame for this project because it provides a nice balance between control and complexity for the CS50P final project. It handles graphics, sound, and input without being overly complex like Unity, Unreal Engine, or even RPG Maker. This allowed me to focus on Python programming concepts while still being able to create something to amuse myself.

### Class Structure
The `Character` class is designed to handle both the player and enemies using the same code base. This demonstrates object-oriented programming rather than writing separate `Player` and `Enemy` classes with duplicate code. One flexible class handles both! The character is initialized with parameters (position, name, stats, scale) that differentiate Howard from Cthulhu.

The scale parameter is particularly important: Cthulhu uses `scale=6` to appear massive and intimidating compared to Howard's `scale=1`. It just wouldn't be interesting if Cthulhu appeared human-sized, but this created a challenge with hitbox detection (the collision rectangle was way too large), which I solved by creating a separate `hitbox` attribute that's 25-30% the size of the visual sprite.

### Animation System
Each character loads 41 animation frames across 4 animation types (idle, attack, hurt, death). The `Character` class manages frame timing, automatically transitioning between animations based on game events. Death animations hold on the final frame while other animations loop back to idle. Ensuring smooth transitions between idle, attack, hurt, and death animations required careful frame index management and timing. Death animations needed special handling to hold on the final frame rather than looping back to idle.

### Turn-Based Combat
I implemented a simple turn counter system (`current_character`) that alternates between 1 and 2. When it's the player's turn (1), the game waits for player input. When it's the enemy's turn (2), Cthulhu automatically attacks after a cooldown period.

Coordinating turn order, action cooldowns, damage application, animation triggers, sound effects, and UI updates all in the right sequence required careful organization of the game loop. Using clear game states (0=playing, 1=win, -1=lose) helped manage this complexity.

### Sound Design
The game includes background music and three sound effects (gunfire for Howard's attacks, flames for Cthulhu's attacks, eating for healing). Sound effects play synchronously with animations, providing audio feedback for player actions.

### UI Design
The bottom panel houses all combat information (HP display, health bars, chocolate bar button and how many chocolate bars available). This keeps the main viewing area clean and focused on the character sprites. The custom reticle that appears when hovering over Cthulhu provides targeting feedback (though clicking anywhere will deal the same amount of random damage).

## Acknowledgements

- Inspiration for project: Coding with Russ, Pygame - RPG Battle: <https://www.youtube.com/playlist?list=PLjcN1EyupaQnvpv61iriF8Ax9dKra-MhZ>
- Cthulhu sprite pack courtesy of CHiERiT: <https://chierit.itch.io/free-cthulu>
- Gangster Pixel Character pack courtesy of Free Game Assets: <https://free-game-assets.itch.io/free-gangster-pixel-character-sprite-sheets-pack>
- Flame Spell Impact sound effect courtesy of DRAGON-STUDIO: <https://pixabay.com/sound-effects/flame-spell-impact-393919/>
- Machine Gun sound effect courtesy of DennisH18: <https://pixabay.com/sound-effects/machine-gun-129929/>
- Heavy Swallow sound effect courtesy of freesound_community: <https://pixabay.com/sound-effects/heavy-swallowwav-14682/>
- Background image generated with Sora: <https://sora.chatgpt.com/g/gen_01kapxy59fe0wt0kf4zx5z2e6m> 
- Background music generated with Suno: <https://suno.com/s/rqnj9D3WULxldyLJ>
- UI elements created with Pixlr Editor
