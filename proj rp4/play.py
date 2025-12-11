"""
================================================================================
FICHIER 4/7 : play.py
================================================================================
Classe Play - Gestion du déroulement de la partie
Copiez ce fichier et enregistrez-le comme "play.py"
================================================================================
"""

from game import Game
from minimax import minimax_alpha_beta_pruning, MAX, MIN, get_best_move

class Play:
    """
    Classe gérant le déroulement d'une partie de Mancala
    Orchestre l'alternance entre joueur humain et ordinateur
    """
    
    def __init__(self, difficulty=6):
        """
        Initialise une nouvelle partie
        
        Args:
            difficulty (int): Profondeur de recherche Minimax (difficulté de l'IA)
                - 3-4: Facile (rapide, moins précis)
                - 5-6: Moyen (équilibré)
                - 7-9: Difficile (lent mais très fort)
        """
        self.game = Game()
        self.current_player = 'player1'  # Le joueur humain commence
        self.difficulty = difficulty
        self.game_over = False
    
    def human_turn(self, pit):
        """
        Exécute le tour du joueur humain
        
        Args:
            pit (str): Indice du puits choisi par l'humain (ex: 'A', 'B', ...)
            
        Returns:
            dict: {
                'success': bool,
                'message': str,
                'game_over': bool,
                'winner': dict ou None
            }
        """
        # Vérifier que c'est bien le tour de l'humain
        if self.current_player != self.game.player_side['HUMAN']:
            return {
                'success': False,
                'message': "Ce n'est pas votre tour !",
                'game_over': False,
                'winner': None
            }
        
        # Vérifier que le coup est valide
        possible_moves = self.game.state.possible_moves(self.current_player)
        
        if pit not in possible_moves:
            return {
                'success': False,
                'message': f"Coup invalide ! Puits '{pit}' vide ou incorrect.",
                'game_over': False,
                'winner': None
            }
        
        # Exécuter le mouvement
        self.game.state.do_move(self.current_player, pit)
        
        # Vérifier si le jeu est terminé
        if self.game.game_over():
            self.game_over = True
            winner_info = self.game.find_winner()
            return {
                'success': True,
                'message': "Partie terminée !",
                'game_over': True,
                'winner': winner_info
            }
        
        # Passer au tour de l'ordinateur
        self.current_player = self.game.player_side['COMPUTER']
        
        return {
            'success': True,
            'message': f"Coup joué : {pit}",
            'game_over': False,
            'winner': None
        }
    
    def computer_turn(self):
        """
        Exécute le tour de l'ordinateur en utilisant l'algorithme Minimax
        
        Returns:
            dict: {
                'success': bool,
                'message': str,
                'pit': str (le puits joué),
                'game_over': bool,
                'winner': dict ou None,
                'evaluation': int (score d'évaluation)
            }
        """
        # Vérifier que c'est bien le tour de l'ordinateur
        if self.current_player != self.game.player_side['COMPUTER']:
            return {
                'success': False,
                'message': "Ce n'est pas le tour de l'ordinateur !",
                'pit': None,
                'game_over': False,
                'winner': None,
                'evaluation': 0
            }
        
        # Utiliser l'algorithme Minimax pour trouver le meilleur coup
        print(f"🤖 L'IA réfléchit (profondeur {self.difficulty})...")
        
        evaluation, best_pit = minimax_alpha_beta_pruning(
            self.game,
            MAX,  # L'ordinateur est le joueur MAX
            self.difficulty,
            float('-inf'),
            float('inf')
        )
        
        if best_pit is None:
            return {
                'success': False,
                'message': "Aucun coup possible pour l'ordinateur !",
                'pit': None,
                'game_over': False,
                'winner': None,
                'evaluation': 0
            }
        
        print(f"✓ Coup choisi : {best_pit} (évaluation : {evaluation})")
        
        # Exécuter le mouvement
        self.game.state.do_move(self.current_player, best_pit)
        
        # Vérifier si le jeu est terminé
        if self.game.game_over():
            self.game_over = True
            winner_info = self.game.find_winner()
            return {
                'success': True,
                'message': f"L'ordinateur joue {best_pit}. Partie terminée !",
                'pit': best_pit,
                'game_over': True,
                'winner': winner_info,
                'evaluation': evaluation
            }
        
        # Passer au tour de l'humain
        self.current_player = self.game.player_side['HUMAN']
        
        return {
            'success': True,
            'message': f"L'ordinateur joue {best_pit}",
            'pit': best_pit,
            'game_over': False,
            'winner': None,
            'evaluation': evaluation
        }
    
    def reset(self):
        """
        Réinitialise la partie
        """
        self.game = Game()
        self.current_player = 'player1'
        self.game_over = False
        print("🔄 Nouvelle partie !")
    
    def get_game_state(self):
        """
        Retourne l'état actuel du jeu
        
        Returns:
            dict: État complet du jeu
        """
        return {
            'board': self.game.state.board.copy(),
            'current_player': self.current_player,
            'possible_moves': self.game.state.possible_moves(self.current_player),
            'game_over': self.game_over,
            'score1': self.game.state.board['1'],
            'score2': self.game.state.board['2']
        }
    
    def print_board(self):
        """
        Affiche le plateau dans la console (pour debug)
        """
        print(self.game)


# ========== VERSION CONSOLE DU JEU ==========
def console_game():
    """
    Version console du jeu (pour tester sans interface graphique)
    """
    print("=" * 50)
    print("🎮 MANCALA - Version Console")
    print("=" * 50)
    
    # Demander le niveau de difficulté
    print("\nChoisissez la difficulté :")
    print("1. Facile (profondeur 3)")
    print("2. Moyen (profondeur 6)")
    print("3. Difficile (profondeur 9)")
    
    choice = input("Votre choix (1-3) : ")
    difficulty_map = {'1': 3, '2': 6, '3': 9}
    difficulty = difficulty_map.get(choice, 6)
    
    # Créer une nouvelle partie
    play = Play(difficulty=difficulty)
    
    while not play.game_over:
        # Afficher le plateau
        play.print_board()
        
        # Tour du joueur humain
        if play.current_player == play.game.player_side['HUMAN']:
            possible = play.game.state.possible_moves(play.current_player)
            print(f"\n👤 Votre tour ! Coups possibles : {possible}")
            
            pit = input("Choisissez un puits : ").upper()
            result = play.human_turn(pit)
            
            print(result['message'])
            
            if result['game_over']:
                break
        
        # Tour de l'ordinateur
        else:
            input("\n🤖 Appuyez sur Entrée pour que l'IA joue...")
            result = play.computer_turn()
            
            print(result['message'])
            
            if result['game_over']:
                break
    
    # Afficher le résultat final
    play.print_board()
    winner_info = play.game.find_winner()
    
    print("\n" + "=" * 50)
    print("🏆 PARTIE TERMINÉE !")
    print("=" * 50)
    print(f"Score Joueur 1 : {winner_info['score1']}")
    print(f"Score Joueur 2 : {winner_info['score2']}")
    
    if winner_info['winner'] == 'player1':
        print("\n🎉 Félicitations ! Vous avez gagné !")
    elif winner_info['winner'] == 'player2':
        print("\n😔 L'ordinateur a gagné. Réessayez !")
    else:
        print("\n🤝 Match nul !")


if __name__ == "__main__":
    console_game()