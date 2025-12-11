"""
================================================================================
FICHIER 5/7 : main.py
================================================================================
Interface Graphique Pygame - Design Premium
Copiez ce fichier et enregistrez-le comme "main.py"
LANCEZ CE FICHIER POUR JOUER : python main.py
================================================================================
"""

import pygame
import math
import random
from play import Play

# ==================== INITIALISATION PYGAME ====================
pygame.init()
pygame.mixer.init()

# ==================== CONSTANTES ====================
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 800
FPS = 60
ANIMATION_SPEED = 0.15

# Couleurs (palette moderne et élégante)
COLOR_BG = (25, 20, 45)
COLOR_BG_GRADIENT = (45, 35, 75)
COLOR_BOARD = (139, 90, 43)
COLOR_BOARD_DARK = (101, 67, 33)
COLOR_PIT = (160, 110, 70)
COLOR_PIT_HOVER = (200, 140, 90)
COLOR_PIT_VALID = (255, 200, 100)
COLOR_STORE_P1 = (255, 150, 50)
COLOR_STORE_P2 = (100, 150, 255)
COLOR_SEED = (255, 220, 180)
COLOR_SEED_SHADOW = (100, 80, 60)
COLOR_TEXT = (255, 255, 255)
COLOR_TEXT_DARK = (50, 50, 50)
COLOR_GOLD = (255, 215, 0)
COLOR_SILVER = (192, 192, 192)
COLOR_SUCCESS = (50, 205, 50)
COLOR_ERROR = (255, 69, 58)


# ==================== CLASSE PARTICLE ====================
class Particle:
    """Particule pour effets visuels"""
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(-8, -3)
        self.life = 60
        self.color = color
        self.size = random.randint(3, 8)
    
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.3  # Gravité
        self.life -= 1
        self.size = max(1, self.size - 0.1)
    
    def draw(self, screen):
        if self.life > 0:
            alpha = int((self.life / 60) * 255)
            surf = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
            color_alpha = (*self.color[:3], alpha)
            pygame.draw.circle(surf, color_alpha, (self.size, self.size), self.size)
            screen.blit(surf, (int(self.x - self.size), int(self.y - self.size)))


# ==================== CLASSE PRINCIPALE ====================
class MancalaGUI:
    """Interface graphique principale du jeu"""
    
    def __init__(self):
        """Initialise l'interface graphique"""
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("🎮 MANCALA - IA Minimax Alpha-Beta Pruning")
        
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Charger les polices
        self.load_fonts()
        
        # Initialiser le jeu
        self.play = Play(difficulty=6)
        self.difficulty = 6
        
        # Variables d'interface
        self.hovered_pit = None
        self.message = "Votre tour ! Choisissez un puits."
        self.message_color = COLOR_TEXT
        self.particles = []
        self.ai_thinking = False
        
        # Positions
        self.pit_positions = {}
        self.store_positions = {}
        self.calculate_positions()
        
        # Boutons
        self.buttons = {
            'reset': pygame.Rect(WINDOW_WIDTH - 200, 20, 180, 50),
            'easy': pygame.Rect(50, WINDOW_HEIGHT - 100, 120, 40),
            'medium': pygame.Rect(190, WINDOW_HEIGHT - 100, 120, 40),
            'hard': pygame.Rect(330, WINDOW_HEIGHT - 100, 120, 40),
        }
    
    def load_fonts(self):
        """Charge les polices"""
        try:
            self.font_title = pygame.font.Font(None, 72)
            self.font_large = pygame.font.Font(None, 48)
            self.font_medium = pygame.font.Font(None, 36)
            self.font_small = pygame.font.Font(None, 24)
        except:
            self.font_title = pygame.font.SysFont('Arial', 72, bold=True)
            self.font_large = pygame.font.SysFont('Arial', 48, bold=True)
            self.font_medium = pygame.font.SysFont('Arial', 36)
            self.font_small = pygame.font.SysFont('Arial', 24)
    
    def calculate_positions(self):
        """Calcule les positions des éléments"""
        board_x = WINDOW_WIDTH // 2
        board_y = WINDOW_HEIGHT // 2
        pit_radius = 45
        store_width = 100
        store_height = 300
        spacing_x = 130
        spacing_y = 180
        
        # Puits joueur 1 (bas)
        for i, pit in enumerate(['A', 'B', 'C', 'D', 'E', 'F']):
            x = board_x - 325 + i * spacing_x
            y = board_y + spacing_y // 2
            self.pit_positions[pit] = (x, y, pit_radius)
        
        # Puits joueur 2 (haut)
        for i, pit in enumerate(['L', 'K', 'J', 'I', 'H', 'G']):
            x = board_x - 325 + i * spacing_x
            y = board_y - spacing_y // 2
            self.pit_positions[pit] = (x, y, pit_radius)
        
        # Stores
        self.store_positions['1'] = pygame.Rect(
            board_x + 400, board_y - store_height // 2, store_width, store_height
        )
        self.store_positions['2'] = pygame.Rect(
            board_x - 500, board_y - store_height // 2, store_width, store_height
        )
    
    def draw_gradient_background(self):
        """Dessine un fond avec dégradé"""
        for y in range(WINDOW_HEIGHT):
            progress = y / WINDOW_HEIGHT
            r = int(COLOR_BG[0] + (COLOR_BG_GRADIENT[0] - COLOR_BG[0]) * progress)
            g = int(COLOR_BG[1] + (COLOR_BG_GRADIENT[1] - COLOR_BG[1]) * progress)
            b = int(COLOR_BG[2] + (COLOR_BG_GRADIENT[2] - COLOR_BG[2]) * progress)
            pygame.draw.line(self.screen, (r, g, b), (0, y), (WINDOW_WIDTH, y))
    
    def draw_board(self):
        """Dessine le plateau"""
        board_rect = pygame.Rect(150, 200, WINDOW_WIDTH - 300, 400)
        pygame.draw.rect(self.screen, (0, 0, 0), board_rect.inflate(20, 20), border_radius=30)
        pygame.draw.rect(self.screen, COLOR_BOARD_DARK, board_rect, border_radius=30)
        pygame.draw.rect(self.screen, COLOR_BOARD, board_rect.inflate(-20, -20), border_radius=25)
    
    def draw_pit(self, pit, x, y, radius):
        """Dessine un puits"""
        seeds = self.play.game.state.board[pit]
        possible_moves = self.play.game.state.possible_moves(self.play.current_player)
        
        is_human_turn = self.play.current_player == self.play.game.player_side['HUMAN']
        is_valid = pit in possible_moves and is_human_turn and not self.ai_thinking
        is_hovered = pit == self.hovered_pit and is_valid
        
        if is_hovered:
            color = COLOR_PIT_HOVER
            radius_draw = radius + 5
        elif is_valid:
            color = COLOR_PIT_VALID
            radius_draw = radius
        else:
            color = COLOR_PIT
            radius_draw = radius
        
        # Ombre
        pygame.draw.circle(self.screen, (0, 0, 0), (x + 5, y + 5), radius_draw)
        
        # Cercle
        pygame.draw.circle(self.screen, COLOR_BOARD_DARK, (x, y), radius_draw)
        pygame.draw.circle(self.screen, color, (x, y), radius_draw - 5)
        
        # Indicateur de coup valide
        if is_valid and not is_hovered:
            for i in range(3):
                alpha = int(128 + 127 * math.sin(pygame.time.get_ticks() / 200 + i))
                s = pygame.Surface((radius_draw * 2, radius_draw * 2), pygame.SRCALPHA)
                pygame.draw.circle(s, (*COLOR_GOLD, alpha), 
                                 (radius_draw, radius_draw), radius_draw - 10 - i * 3, 3)
                self.screen.blit(s, (x - radius_draw, y - radius_draw))
        
        # Label
        label = self.font_small.render(pit, True, COLOR_TEXT_DARK)
        self.screen.blit(label, label.get_rect(center=(x, y - radius + 15)))
        
        # Graines
        if seeds > 0:
            self.draw_seeds(x, y, radius - 10, seeds)
    
    def draw_seeds(self, x, y, radius, count):
        """Dessine les graines dans un puits"""
        if count <= 0:
            return
        
        display_count = min(count, 12)
        
        if display_count == 1:
            positions = [(x, y)]
        else:
            positions = []
            angle_step = 2 * math.pi / display_count
            for i in range(display_count):
                angle = i * angle_step
                seed_radius = radius * 0.6
                sx = x + seed_radius * math.cos(angle)
                sy = y + seed_radius * math.sin(angle)
                positions.append((sx, sy))
        
        for sx, sy in positions:
            pygame.draw.circle(self.screen, COLOR_SEED_SHADOW, (int(sx + 1), int(sy + 1)), 6)
            pygame.draw.circle(self.screen, COLOR_SEED, (int(sx), int(sy)), 6)
            pygame.draw.circle(self.screen, (255, 255, 255), (int(sx - 1), int(sy - 1)), 2)
        
        count_text = self.font_medium.render(str(count), True, COLOR_TEXT)
        self.screen.blit(count_text, count_text.get_rect(center=(x, y)))
    
    def draw_store(self, store_key, rect, label):
        """Dessine un store"""
        seeds = self.play.game.state.board[store_key]
        color = COLOR_STORE_P1 if store_key == '1' else COLOR_STORE_P2
        
        pygame.draw.rect(self.screen, (0, 0, 0), rect.inflate(10, 10), border_radius=30)
        pygame.draw.rect(self.screen, COLOR_BOARD_DARK, rect, border_radius=30)
        pygame.draw.rect(self.screen, color, rect.inflate(-10, -10), border_radius=25)
        
        label_text = self.font_medium.render(label, True, COLOR_TEXT)
        self.screen.blit(label_text, label_text.get_rect(center=(rect.centerx, rect.top - 30)))
        
        score_text = self.font_large.render(str(seeds), True, COLOR_TEXT)
        self.screen.blit(score_text, score_text.get_rect(center=(rect.centerx, rect.centery)))
        
        sub_text = self.font_small.render("graines", True, COLOR_TEXT)
        self.screen.blit(sub_text, sub_text.get_rect(center=(rect.centerx, rect.centery + 40)))
        
        is_current = self.play.current_player == ('player1' if store_key == '1' else 'player2')
        if is_current and not self.play.game_over:
            indicator = pygame.Rect(rect.centerx - 30, rect.bottom + 10, 60, 8)
            pygame.draw.rect(self.screen, COLOR_GOLD, indicator, border_radius=4)
    
    def draw_ui(self):
        """Dessine l'interface utilisateur"""
        # Titre
        title = self.font_title.render("MANCALA", True, COLOR_GOLD)
        shadow = self.font_title.render("MANCALA", True, (0, 0, 0))
        self.screen.blit(shadow, shadow.get_rect(center=(WINDOW_WIDTH // 2 + 4, 54)))
        self.screen.blit(title, title.get_rect(center=(WINDOW_WIDTH // 2, 50)))
        
        # Sous-titre
        subtitle = self.font_small.render("Intelligence Artificielle - Minimax Alpha-Beta", True, COLOR_SILVER)
        self.screen.blit(subtitle, subtitle.get_rect(center=(WINDOW_WIDTH // 2, 100)))
        
        # Message
        msg_bg = pygame.Rect(WINDOW_WIDTH // 2 - 400, 140, 800, 50)
        pygame.draw.rect(self.screen, (0, 0, 0), msg_bg, border_radius=25)
        
        if self.ai_thinking:
            dots = "." * ((pygame.time.get_ticks() // 300) % 4)
            msg = f"🤖 L'IA réfléchit{dots}"
        else:
            msg = self.message
        
        msg_text = self.font_medium.render(msg, True, self.message_color)
        self.screen.blit(msg_text, msg_text.get_rect(center=(WINDOW_WIDTH // 2, 165)))
        
        # Bouton Nouvelle Partie
        self.draw_button(self.buttons['reset'], "🔄 NOUVELLE", COLOR_SUCCESS)
        
        # Boutons de difficulté
        diff_label = self.font_small.render("Difficulté :", True, COLOR_TEXT)
        self.screen.blit(diff_label, (50, WINDOW_HEIGHT - 140))
        
        self.draw_diff_button('easy', "FACILE", 3)
        self.draw_diff_button('medium', "MOYEN", 6)
        self.draw_diff_button('hard', "DIFFICILE", 9)
    
    def draw_button(self, rect, text, color):
        """Dessine un bouton"""
        mouse_pos = pygame.mouse.get_pos()
        if rect.collidepoint(mouse_pos):
            pygame.draw.rect(self.screen, (255, 255, 255), rect.inflate(6, 6), border_radius=15)
        
        pygame.draw.rect(self.screen, color, rect, border_radius=15)
        btn_text = self.font_small.render(text, True, COLOR_TEXT)
        self.screen.blit(btn_text, btn_text.get_rect(center=rect.center))
    
    def draw_diff_button(self, key, text, diff):
        """Dessine bouton de difficulté"""
        is_active = self.difficulty == diff
        color = COLOR_GOLD if is_active else (100, 100, 150)
        self.draw_button(self.buttons[key], text, color)
    
    def handle_click(self, pos):
        """Gère les clics de souris"""
        if self.buttons['reset'].collidepoint(pos):
            self.reset_game()
            return
        
        if not self.play.game_over:
            for key, diff in [('easy', 3), ('medium', 6), ('hard', 9)]:
                if self.buttons[key].collidepoint(pos):
                    self.difficulty = diff
                    self.play.difficulty = diff
                    self.message = f"Difficulté : {key.upper()}"
                    self.message_color = COLOR_SUCCESS
                    return
        
        if (self.play.current_player == self.play.game.player_side['HUMAN'] 
            and not self.ai_thinking and not self.play.game_over):
            
            for pit, (x, y, radius) in self.pit_positions.items():
                dist = math.sqrt((pos[0] - x)**2 + (pos[1] - y)**2)
                if dist <= radius:
                    self.handle_human_move(pit)
                    return
    
    def handle_human_move(self, pit):
        """Gère le coup humain"""
        result = self.play.human_turn(pit)
        
        if result['success']:
            self.message = result['message']
            self.message_color = COLOR_SUCCESS
            
            x, y, _ = self.pit_positions[pit]
            for _ in range(20):
                self.particles.append(Particle(x, y, COLOR_GOLD))
            
            if result['game_over']:
                self.show_winner(result['winner'])
        else:
            self.message = result['message']
            self.message_color = COLOR_ERROR
    
    def update(self):
        """Met à jour la logique du jeu"""
        for particle in self.particles[:]:
            particle.update()
            if particle.life <= 0:
                self.particles.remove(particle)
        
        if (self.play.current_player == self.play.game.player_side['COMPUTER'] 
            and not self.ai_thinking and not self.play.game_over):
            
            self.ai_thinking = True
            pygame.time.set_timer(pygame.USEREVENT + 1, 1000, 1)
    
    def handle_computer_turn(self):
        """Tour de l'ordinateur"""
        result = self.play.computer_turn()
        self.ai_thinking = False
        
        if result['success']:
            self.message = result['message']
            self.message_color = COLOR_SUCCESS
            
            if result['pit']:
                x, y, _ = self.pit_positions[result['pit']]
                for _ in range(30):
                    self.particles.append(Particle(x, y, COLOR_STORE_P2))
            
            if result['game_over']:
                self.show_winner(result['winner'])
    
    def show_winner(self, winner_info):
        """Affiche le gagnant"""
        if winner_info['winner'] == 'player1':
            self.message = f"🎉 VICTOIRE ! Score: {winner_info['score1']}"
            self.message_color = COLOR_SUCCESS
        elif winner_info['winner'] == 'player2':
            self.message = f"😔 DÉFAITE ! Score IA: {winner_info['score2']}"
            self.message_color = COLOR_ERROR
        else:
            self.message = f"🤝 ÉGALITÉ ! Score: {winner_info['score1']}"
            self.message_color = COLOR_GOLD
        
        for _ in range(100):
            x = random.randint(0, WINDOW_WIDTH)
            y = random.randint(0, WINDOW_HEIGHT // 2)
            self.particles.append(Particle(x, y, COLOR_GOLD))
    
    def reset_game(self):
        """Réinitialise le jeu"""
        self.play.reset()
        self.message = "Nouvelle partie ! Votre tour."
        self.message_color = COLOR_TEXT
        self.particles.clear()
        self.ai_thinking = False
    
    def run(self):
        """Boucle principale du jeu"""
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        self.handle_click(event.pos)
                
                elif event.type == pygame.MOUSEMOTION:
                    self.hovered_pit = None
                    if not self.ai_thinking:
                        for pit, (x, y, radius) in self.pit_positions.items():
                            dist = math.sqrt((event.pos[0] - x)**2 + (event.pos[1] - y)**2)
                            if dist <= radius:
                                self.hovered_pit = pit
                                break
                
                elif event.type == pygame.USEREVENT + 1:
                    self.handle_computer_turn()
            
            self.update()
            
            self.draw_gradient_background()
            self.draw_board()
            
            for pit, (x, y, radius) in self.pit_positions.items():
                self.draw_pit(pit, x, y, radius)
            
            self.draw_store('1', self.store_positions['1'], "👤 VOUS")
            self.draw_store('2', self.store_positions['2'], "🤖 IA")
            
            self.draw_ui()
            
            for particle in self.particles:
                particle.draw(self.screen)
            
            pygame.display.flip()
            self.clock.tick(FPS)
        
        pygame.quit()


# ==================== POINT D'ENTRÉE ====================
if __name__ == "__main__":
    print("=" * 70)
    print("🎮 MANCALA - Projet Intelligence Artificielle")
    print("=" * 70)
    print("📚 Algorithme : Minimax avec élagage Alpha-Beta")
    print("🎨 Interface : Pygame Premium Design")
    print("=" * 70)
    print("\n✨ Lancement de l'interface graphique...\n")
    
    game = MancalaGUI()
    game.run()