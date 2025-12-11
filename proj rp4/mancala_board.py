"""
================================================================================
FICHIER 1/7 : mancala_board.py
================================================================================
Classe MancalaBoard - Représentation de l'état du plateau de jeu
Copiez ce fichier et enregistrez-le comme "mancala_board.py"
================================================================================
"""

class MancalaBoard:
    """
    Classe représentant le plateau de Mancala
    Gère l'état des 12 puits et 2 stores, ainsi que les mouvements
    """
    
    def __init__(self):
        """
        Initialise le plateau avec 4 graines dans chaque puits
        Les stores commencent vides
        """
        # Le plateau de jeu : dictionnaire avec clés = positions, valeurs = nb de graines
        self.board = {
            # Puits du joueur 1 (en bas du plateau)
            'A': 4, 'B': 4, 'C': 4, 'D': 4, 'E': 4, 'F': 4,
            '1': 0,  # Store du joueur 1 (à droite)
            
            # Puits du joueur 2 (en haut du plateau)
            'G': 4, 'H': 4, 'I': 4, 'J': 4, 'K': 4, 'L': 4,
            '2': 0   # Store du joueur 2 (à gauche)
        }
        
        # Tuples contenant les indices des puits de chaque joueur
        self.player1_pits = ('A', 'B', 'C', 'D', 'E', 'F')
        self.player2_pits = ('G', 'H', 'I', 'J', 'K', 'L')
        
        # Dictionnaire des puits opposés (pour la règle de capture)
        # Si la dernière graine tombe dans un puits vide, on capture l'opposé
        self.opposite_pit = {
            'A': 'L', 'B': 'K', 'C': 'J', 'D': 'I', 'E': 'H', 'F': 'G',
            'G': 'F', 'H': 'E', 'I': 'D', 'J': 'C', 'K': 'B', 'L': 'A'
        }
        
        # Dictionnaire du prochain puits (sens antihoraire)
        # Définit l'ordre de distribution des graines
        self.next_pit = {
            'A': 'B', 'B': 'C', 'C': 'D', 'D': 'E', 'E': 'F', 'F': '1',
            '1': 'G',  # Du store 1 vers les puits du joueur 2
            'G': 'H', 'H': 'I', 'I': 'J', 'J': 'K', 'K': 'L', 'L': '2',
            '2': 'A'   # Du store 2 vers les puits du joueur 1
        }
    
    def possible_moves(self, player):
        """
        Retourne la liste des coups possibles pour un joueur
        
        Args:
            player (str): 'player1' ou 'player2'
            
        Returns:
            list: Liste des indices de puits contenant des graines
        """
        # Sélectionne les puits du joueur concerné
        if player == 'player1':
            pits = self.player1_pits
        else:
            pits = self.player2_pits
        
        # Retourne uniquement les puits qui contiennent au moins 1 graine
        return [pit for pit in pits if self.board[pit] > 0]
    
    def do_move(self, player, pit):
        """
        Exécute un mouvement : prend les graines d'un puits et les distribue
        
        Args:
            player (str): 'player1' ou 'player2'
            pit (str): L'indice du puits sélectionné (ex: 'A', 'B', etc.)
            
        Returns:
            bool: True si le mouvement est valide, False sinon
        """
        # Vérifier que le puits contient des graines
        if self.board[pit] == 0:
            return False
        
        # Identifier le store adverse (on ne peut pas y placer de graines)
        opponent_store = '2' if player == 'player1' else '1'
        player_store = '1' if player == 'player1' else '2'
        player_pits = self.player1_pits if player == 'player1' else self.player2_pits
        
        # Prendre toutes les graines du puits sélectionné
        seeds = self.board[pit]
        self.board[pit] = 0
        current_pit = pit
        
        # Distribuer les graines une par une dans le sens antihoraire
        while seeds > 0:
            # Passer au puits suivant
            current_pit = self.next_pit[current_pit]
            
            # Sauter le store de l'adversaire (règle du jeu)
            if current_pit == opponent_store:
                current_pit = self.next_pit[current_pit]
            
            # Déposer une graine
            self.board[current_pit] += 1
            seeds -= 1
        
        # RÈGLE DE CAPTURE :
        # Si la dernière graine tombe dans un puits VIDE du joueur,
        # on capture cette graine + toutes les graines du puits opposé
        if current_pit in player_pits and self.board[current_pit] == 1:
            opposite = self.opposite_pit[current_pit]
            if self.board[opposite] > 0:
                # Capturer les graines
                captured = self.board[current_pit] + self.board[opposite]
                self.board[player_store] += captured
                self.board[current_pit] = 0
                self.board[opposite] = 0
        
        return True
    
    def copy(self):
        """
        Crée une copie profonde du plateau (pour la simulation dans Minimax)
        
        Returns:
            MancalaBoard: Nouvelle instance identique
        """
        new_board = MancalaBoard()
        new_board.board = self.board.copy()
        return new_board
    
    def __str__(self):
        """
        Représentation textuelle du plateau (pour debug)
        """
        result = "\n"
        result += "   L   K   J   I   H   G\n"
        result += f"  {self.board['L']:2} {self.board['K']:2} {self.board['J']:2} "
        result += f"{self.board['I']:2} {self.board['H']:2} {self.board['G']:2}\n"
        result += f"{self.board['2']:2}                     {self.board['1']:2}\n"
        result += f"  {self.board['A']:2} {self.board['B']:2} {self.board['C']:2} "
        result += f"{self.board['D']:2} {self.board['E']:2} {self.board['F']:2}\n"
        result += "   A   B   C   D   E   F\n"
        return result