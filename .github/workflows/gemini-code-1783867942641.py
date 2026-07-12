import pygame
import sys
import random

# Initialize Aurora System Core
pygame.init()

# Setup 4K Upscaled Viewport Layout (16:9 Display Aspect)
WIDTH, HEIGHT = 1280, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Project: Genesis Protocol - Core Matrix Alpha")
clock = pygame.time.Clock()

# Color Palette Matrix (HUD & Squad Configurations)
BG_DARK = (5, 12, 18)
GRID_LINE = (15, 32, 45)
COLOR_AURORA_CYAN = (0, 255, 180) # Aurora's New Core Color
COLOR_VANGUARD = (0, 180, 255)    # Blue
COLOR_INFILTRATOR = (150, 50, 250) # Purple
COLOR_FABRICATOR = (240, 200, 10)  # Yellow
COLOR_ANALYST = (40, 220, 90)     # Green
COLOR_ENEMY = (255, 55, 55)       # Hostile Drone Red
WHITE = (255, 255, 255)

# Game Metrics
score = 0
synthesis_progress = 0.0
game_over = False

class AndroidUnit:
    def __init__(self, x, y, name, color, speed, controls):
        self.x = x
        self.y = y
        self.name = name
        self.color = color
        self.speed = speed
        self.controls = controls
        self.radius = 14
        self.health = 100

    def move(self, keys):
        if keys[self.controls['up']] and self.y > self.radius:
            self.y -= self.speed
        if keys[self.controls['down']] and self.y < HEIGHT - self.radius - 80:
            self.y += self.speed
        if keys[self.controls['left']] and self.x > self.radius:
            self.x -= self.speed
        if keys[self.controls['right']] and self.x < WIDTH - self.radius:
            self.x += self.speed

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.radius)
        # Unit Health Sub-bar
        bar_w = 30
        pygame.draw.rect(surface, (200, 30, 30), (self.x - bar_w/2, self.y - 22, bar_w, 4))
        pygame.draw.rect(surface, (30, 200, 30), (self.x - bar_w/2, self.y - 22, bar_w * (self.health / 100), 4))

class CombatProjectile:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.speed = 12
        self.color = color
        self.radius = 4

    def update(self):
        self.y -= self.speed  # Discharges upward into incoming hostiles

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.radius)

class HostileDrone:
    def __init__(self):
        self.x = random.randint(40, WIDTH - 40)
        self.y = random.randint(-60, -20)
        self.speed = random.uniform(1.8, 3.2)
        self.radius = 12

    def update(self, target_x, target_y):
        if self.x < target_x: self.x += self.speed
        else: self.x -= self.speed
        if self.y < target_y: self.y += self.speed
        else: self.y -= self.speed

    def draw(self, surface):
        pygame.draw.circle(surface, COLOR_ENEMY, (int(self.x), int(self.y)), self.radius)
        pygame.draw.circle(surface, (255, 255, 255), (int(self.x), int(self.y)), 3)

class CryoMistParticle:
    def __init__(self):
        # Keeps mist particles safely concentrated inside the core incubation pod region
        self.x = random.randint(WIDTH // 2 - 40, WIDTH // 2 + 40)
        self.y = random.randint(HEIGHT // 2 - 60, HEIGHT // 2 + 20)
        self.radius = random.randint(15, 35)
        self.alpha = random.randint(80, 180)
        self.speed_y = random.uniform(-0.5, -1.5)

    def update(self):
        self.y += self.speed_y
        if self.y < HEIGHT // 2 - 80:
            self.y = HEIGHT // 2 + 20
            self.x = random.randint(WIDTH // 2 - 40, WIDTH // 2 + 40)

    def draw(self, surface):
        # Renders the protective cover mist securely over the pod
        mist_surface = pygame.Surface((self.radius * 2, self.radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(mist_surface, (200, 240, 255, self.alpha // 3), (self.radius, self.radius), self.radius)
        surface.blit(mist_surface, (int(self.x - self.radius), int(self.y - self.radius)))

# --- ENLIST ACTIVE SQUADRONS ---
vanguard = AndroidUnit(200, 500, "Vanguard", COLOR_VANGUARD, 4.5, 
                        {'up': pygame.K_w, 'down': pygame.K_s, 'left': pygame.K_a, 'right': pygame.K_d, 'fire': pygame.K_SPACE})
infiltrator = AndroidUnit(1080, 500, "Infiltrator", COLOR_INFILTRATOR, 5.5, 
                           {'up': pygame.K_UP, 'down': pygame.K_DOWN, 'left': pygame.K_LEFT, 'right': pygame.K_RIGHT, 'fire': pygame.K_RETURN})

squad = [vanguard, infiltrator]
projectiles = []
enemies = []
mist_cloud = [CryoMistParticle() for _ in range(35)] # Generates the high-density protection layer

# --- PRIMARY LOOP MATRIX ---
while not game_over:
    screen.fill(BG_DARK)
    keys = pygame.key.get_pressed()

    # Event Scanners
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        if event.type == pygame.KEYDOWN:
            if event.key == vanguard.controls['fire'] and vanguard.health > 0:
                projectiles.append(CombatProjectile(vanguard.x, vanguard.y, COLOR_VANGUARD))
            if event.key == infiltrator.controls['fire'] and infiltrator.health > 0:
                projectiles.append(CombatProjectile(infiltrator.x, infiltrator.y, COLOR_INFILTRATOR))

    # Entity Updates
    for unit in squad:
        if unit.health > 0:
            unit.move(keys)

    if random.random() < 0.04 and len(enemies) < 12:
        enemies.append(HostileDrone())

    for p in projectiles[:]:
        p.update()
        if p.y < 0: projectiles.remove(p)

    # Automated Combat Computations
    active_units = [u for u in squad if u.health > 0]
    if active_units:
        avg_target_x = sum([u.x for u in active_units]) / len(active_units)
        avg_target_y = sum([u.y for u in active_units]) / len(active_units)
    else:
        avg_target_x, avg_target_y = WIDTH // 2, HEIGHT // 2

    for enemy in enemies[:]:
        enemy.update(avg_target_x, avg_target_y)
        
        # Check collision with team units
        for unit in squad:
            if unit.health > 0:
                dist = ((enemy.x - unit.x)**2 + (enemy.y - unit.y)**2)**0.5
                if dist < (enemy.radius + unit.radius):
                    unit.health -= 8
                    if enemy in enemies: enemies.remove(enemy)

    # Projectile Interception Logic
    for p in projectiles[:]:
        for enemy in enemies[:]:
            dist = ((p.x - enemy.x)**2 + (p.y - enemy.y)**2)**0.5
            if dist < (p.radius + enemy.radius):
                if p in projectiles: projectiles.remove(p)
                if enemy in enemies: enemies.remove(enemy)
                score += 150
                synthesis_progress += 1.2 # Unlocking human genetic sequences

    # Background Tactical Mapping
    for x in range(0, WIDTH, 40):
        pygame.draw.line(screen, GRID_LINE, (x, 0), (x, HEIGHT - 80))
    for y in range(0, HEIGHT - 80, 40):
        pygame.draw.line(screen, GRID_LINE, (0, y), (WIDTH, y))

    # Render Incubation Genesis Chamber Pod
    pod_rect = pygame.Rect(WIDTH // 2 - 30, HEIGHT // 2 - 50, 60, 90)
    pygame.draw.rect(screen, (40, 60, 80), pod_rect, 0, 15)
    pygame.draw.rect(screen, COLOR_AURORA_CYAN, pod_rect, 2, 15)
    
    # Render Protected Cryo-Mist Cover Layer Over Pod
    for mist in mist_cloud:
        mist.update()
        mist.draw(screen)

    # Render Weapon Elements & Squad Assets
    for p in projectiles: p.draw(screen)
    for enemy in enemies: enemy.draw(screen)
    for unit in squad:
        if unit.health > 0:
            unit.draw(screen)

    # --- RECONFIGURED HUD OVERLAY (AURORA MATRIX) ---
    pygame.draw.rect(screen, (8, 16, 24), (0, HEIGHT - 80, WIDTH, 80))
    pygame.draw.line(screen, COLOR_AURORA_CYAN, (0, HEIGHT - 80), (WIDTH, HEIGHT - 80), 2)

    ui_font = pygame.font.SysFont("Courier New", 16, bold=True)
    
    txt_aurora = ui_font.render("AURORA CORE: [ORBITAL SHIELD SYSTEM ACTIVE]", True, COLOR_AURORA_CYAN)
    txt_prog = ui_font.render(f"HUMAN SEQUENCING DATA: {min(synthesis_progress, 100.0):.1f}%", True, WHITE)
    txt_score = ui_font.render(f"MATRIX SCORE: {score}", True, WHITE)
    
    screen.blit(txt_aurora, (25, HEIGHT - 65))
    screen.blit(txt_prog, (25, HEIGHT - 40))
    screen.blit(txt_score, (WIDTH - 250, HEIGHT - 50))

    # Condition Matrix Evaluation
    if synthesis_progress >= 100.0:
        alert_font = pygame.font.SysFont("Courier New", 28, bold=True)
        txt_win = alert_font.render("GENESIS COMPLETION: HUMAN SEED RESTORED", True, COLOR_AURORA_CYAN)
        screen.blit(txt_win, (WIDTH // 2 - 320, HEIGHT // 2 - 15))
        pygame.display.flip()
        pygame.time.wait(3500)
        game_over = True

    if all(u.health <= 0 for u in squad):
        alert_font = pygame.font.SysFont("Courier New", 28, bold=True)
        txt_lose = alert_font.render("SQUAD DEFENSE COLLAPSED. TERMINATING MATRIX.", True, COLOR_ENEMY)
        screen.blit(txt_lose, (WIDTH // 2 - 380, HEIGHT // 2 - 15))
        pygame.display.flip()
        pygame.time.wait(3500)
        game_over = True

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()