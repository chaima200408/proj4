"""
================================================================================
FICHIER 2/7 : game.py
================================================================================
Classe Game - Nœud dans l'arbre de recherche Minimax
Copiez ce fichier et enregistrez-le comme "game.py"
================================================================================
"""

from mancala_board import MancalaBoard

class Game:
    """
    Classe représentant un état du jeu (nœud dans l'arbre Minimax)
    Contient l'état du plateau et les fonctions d'évaluation
    """
    
    def __init__(self, board=None, player_side=None):
        """
        Initialise une instance de jeu
        
        Args:
            board (MancalaBoard): État du plateau (None = nouveau jeu)
            player_side (dict): Dictionnaire assignant HUMAN/COMPUTER aux joueurs
        """
        # État du plateau de jeu
        self.state = board if board else MancalaBoard()
        
        # Attribution des côtés aux joueurs
        # Par défaut : HUMAN joue player1, COMPUTER joue player2
        self.player_side = player_side if player_side else {
            'COMPUTER': 'player2',
            'HUMAN': 'player1'
        }
    
    def game_over(self):
        """
        Vérifie si la partie est terminée
        Une partie se termine quand tous les puits d'un joueur sont vides
        
        Returns:
            bool: True si le jeu est terminé, False sinon
        """
        # Vérifier si tous les puits du joueur 1 sont vides
        player1_empty = all(
            self.state.board[pit] == 0 
            for pit in self.state.player1_pits
        )
        
        # Vérifier si tous les puits du joueur 2 sont vides
        player2_empty = all(
            self.state.board[pit] == 0 
            for pit in self.state.player2_pits
        )
        
        # Si un joueur n'a plus de graines, la partie est terminée
        if player1_empty or player2_empty:
            # RÈGLE DE FIN : Collecter toutes les graines restantes
            if player1_empty:
                # Le joueur 2 récupère toutes ses graines restantes
                for pit in self.state.player2_pits:
                    self.state.board['2'] += self.state.board[pit]
                    self.state.board[pit] = 0
            else:
                # Le joueur 1 récupère toutes ses graines restantes
                for pit in self.state.player1_pits:
                    self.state.board['1'] += self.state.board[pit]
                    self.state.board[pit] = 0
            
            return True
        
        return False
    
    def find_winner(self):
        """
        Détermine le gagnant de la partie
        
        Returns:
            dict: {
                'winner': 'player1', 'player2', ou 'draw',
                'score1': score du joueur 1,
                'score2': score du joueur 2
            }
        """
        score1 = self.state.board['1']
        score2 = self.state.board['2']
        
        if score1 > score2:
            winner = 'player1'
        elif score2 > score1:
            winner = 'player2'
        else:
            winner = 'draw'
        
        return {
            'winner': winner,
            'score1': score1,
            'score2': score2
        }
    
    def evaluate(self):
        """
        FONCTION HEURISTIQUE : Évalue la qualité d'un état du jeu
        
        Cette fonction est CRUCIALE pour l'algorithme Minimax.
        Elle calcule un score qui représente l'avantage de l'ordinateur.
        
        Formule : value(n) = graines_COMPUTER - graines_HUMAN
        
        - Valeur positive : l'ordinateur est en avantage
        - Valeur négative : l'humain est en avantage
        - Valeur nulle : égalité
        
        Returns:
            int: Score d'évaluation
        """
        # Récupérer le nombre de graines dans le store de l'ordinateur
        computer_store = '1' if self.player_side['COMPUTER'] == 'player1' else '2'
        computer_seeds = self.state.board[computer_store]
        
        # Récupérer le nombre de graines dans le store de l'humain
        human_store = '1' if self.player_side['HUMAN'] == 'player1' else '2'
        human_seeds = self.state.board[human_store]
        
        # Calcul de l'évaluation selon l'équation (1) du projet
        return computer_seeds - human_seeds
    
    def copy(self):
        """
        Crée une copie profonde du jeu (pour la simulation dans Minimax)
        
        Returns:
            Game: Nouvelle instance identique
        """
        new_game = Game(
            board=self.state.copy(),
            player_side=self.player_side.copy()
        )
        return new_game
    
    def __str__(self):
        """
        Représentation textuelle du jeu
        """
        result = "\n=== État du Jeu ===\n"
        result += str(self.state)
        result += f"\nScores - Joueur 1: {self.state.board['1']}, "
        result += f"Joueur 2: {self.state.board['2']}\n"
        return result