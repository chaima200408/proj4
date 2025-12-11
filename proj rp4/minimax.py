"""
================================================================================
FICHIER 3/7 : minimax.py
================================================================================
Algorithme Minimax avec élagage Alpha-Beta
Copiez ce fichier et enregistrez-le comme "minimax.py"
================================================================================
"""

# Constantes pour représenter les joueurs
MAX = 1      # Ordinateur (cherche à maximiser)
MIN = -1     # Humain (cherche à minimiser)

def minimax_alpha_beta_pruning(game, player, depth, alpha, beta):
    """
    Algorithme Minimax avec élagage Alpha-Beta
    
    PRINCIPE :
    - MAX (ordinateur) cherche à MAXIMISER son score
    - MIN (humain) cherche à MINIMISER le score de MAX
    - Alpha-Beta coupe les branches inutiles
    
    COMPLEXITÉ :
    - Sans élagage : O(b^d) où b = facteur de branchement, d = profondeur
    - Avec élagage : O(b^(d/2)) dans le meilleur cas
    
    Args:
        game (Game): Instance du jeu actuel
        player (int): MAX (1) ou MIN (-1)
        depth (int): Profondeur restante à explorer
        alpha (float): Meilleure valeur garantie pour MAX
        beta (float): Meilleure valeur garantie pour MIN
        
    Returns:
        tuple: (best_value, best_pit)
            - best_value: Valeur d'évaluation du meilleur coup
            - best_pit: Indice du meilleur puits à jouer
    
    FONCTIONNEMENT DÉTAILLÉ :
    
    1. CAS DE BASE (feuille de l'arbre) :
       - Si le jeu est terminé OU profondeur = 0
       - Retourner l'évaluation heuristique
    
    2. CAS RÉCURSIF - MAX (ordinateur) :
       - Initialiser best_value = -∞
       - Pour chaque coup possible :
           * Simuler le coup
           * Appeler récursivement Minimax pour MIN
           * Mettre à jour best_value et best_pit si meilleur
           * ÉLAGAGE BETA : si best_value >= beta, couper la branche
           * Mettre à jour alpha
    
    3. CAS RÉCURSIF - MIN (humain) :
       - Initialiser best_value = +∞
       - Pour chaque coup possible :
           * Simuler le coup
           * Appeler récursivement Minimax pour MAX
           * Mettre à jour best_value et best_pit si meilleur
           * ÉLAGAGE ALPHA : si best_value <= alpha, couper la branche
           * Mettre à jour beta
    """
    
    # ========== CAS DE BASE ==========
    # Si le jeu est terminé ou profondeur maximale atteinte
    if game.game_over() or depth == 0:
        # Évaluer l'état actuel avec la fonction heuristique
        best_value = game.evaluate()
        return best_value, None
    
    # Déterminer quel joueur joue
    current_player_key = 'COMPUTER' if player == MAX else 'HUMAN'
    current_player = game.player_side[current_player_key]
    
    # Obtenir tous les coups possibles
    possible_moves = game.state.possible_moves(current_player)
    
    # Si aucun coup possible, évaluer l'état
    if not possible_moves:
        return game.evaluate(), None
    
    best_pit = possible_moves[0]  # Initialiser avec le premier coup
    
    # ========== CAS RÉCURSIF - MAX (ORDINATEUR) ==========
    if player == MAX:
        best_value = float('-inf')  # Initialiser à -∞
        
        # Explorer chaque coup possible
        for pit in possible_moves:
            # Créer une copie du jeu pour simuler le coup
            child_game = game.copy()
            child_game.state.do_move(current_player, pit)
            
            # Appel récursif pour MIN (l'humain joue ensuite)
            value, _ = minimax_alpha_beta_pruning(
                child_game, 
                -player,      # Changer de joueur (MAX → MIN)
                depth - 1,    # Réduire la profondeur
                alpha, 
                beta
            )
            
            # Mettre à jour le meilleur coup si cette valeur est meilleure
            if value > best_value:
                best_value = value
                best_pit = pit
            
            # ===== ÉLAGAGE BETA =====
            # Si best_value >= beta, MIN ne choisira jamais cette branche
            # Car MIN a déjà une meilleure option ailleurs
            if best_value >= beta:
                break  # Couper cette branche !
            
            # Mettre à jour alpha (meilleure valeur garantie pour MAX)
            if best_value > alpha:
                alpha = best_value
    
    # ========== CAS RÉCURSIF - MIN (HUMAIN) ==========
    else:
        best_value = float('inf')  # Initialiser à +∞
        
        # Explorer chaque coup possible
        for pit in possible_moves:
            # Créer une copie du jeu pour simuler le coup
            child_game = game.copy()
            child_game.state.do_move(current_player, pit)
            
            # Appel récursif pour MAX (l'ordinateur joue ensuite)
            value, _ = minimax_alpha_beta_pruning(
                child_game,
                -player,      # Changer de joueur (MIN → MAX)
                depth - 1,    # Réduire la profondeur
                alpha,
                beta
            )
            
            # Mettre à jour le meilleur coup si cette valeur est meilleure
            if value < best_value:
                best_value = value
                best_pit = pit
            
            # ===== ÉLAGAGE ALPHA =====
            # Si best_value <= alpha, MAX ne choisira jamais cette branche
            # Car MAX a déjà une meilleure option ailleurs
            if best_value <= alpha:
                break  # Couper cette branche !
            
            # Mettre à jour beta (meilleure valeur garantie pour MIN)
            if best_value < beta:
                beta = best_value
    
    return best_value, best_pit


def get_best_move(game, depth=6):
    """
    Interface simplifiée pour obtenir le meilleur coup pour l'ordinateur
    
    Args:
        game (Game): État actuel du jeu
        depth (int): Profondeur de recherche (par défaut 6)
        
    Returns:
        str: Indice du meilleur puits à jouer
    """
    value, pit = minimax_alpha_beta_pruning(
        game, 
        MAX,              # L'ordinateur est MAX
        depth, 
        float('-inf'),    # Alpha initial
        float('inf')      # Beta initial
    )
    return pit


"""
================================================================================
EXEMPLE D'UTILISATION ET EXPLICATION DE L'ÉLAGAGE ALPHA-BETA
================================================================================

Considérons cet arbre de jeu simplifié (profondeur 2) :

                    MAX (α=-∞, β=+∞)
                   /     |     \
                  /      |      \
              MIN(3)  MIN(?)  MIN(?)
              /  \
             /    \
           3      5

Étape par étape :

1. MAX commence à explorer la première branche MIN
2. MIN trouve 3, puis 5 → MIN choisira 3 (minimum)
3. MAX met à jour : α = 3 (meilleure valeur garantie pour MAX)

4. MAX explore la deuxième branche MIN
5. MIN trouve 2
6. ÉLAGAGE ! Puisque 2 < α=3, cette branche donnera au maximum 2
   Mais MAX a déjà 3 ailleurs, donc il ne choisira jamais cette branche
   → On coupe ! Pas besoin d'explorer le reste

Résultat : On évite d'explorer des branches inutiles, ce qui accélère 
considérablement la recherche !

RÈGLES D'ÉLAGAGE :
- Pour MAX : si valeur >= β, couper (Beta cutoff)
- Pour MIN : si valeur <= α, couper (Alpha cutoff)

GAIN DE PERFORMANCE :
- Profondeur 3 : ~60% de nœuds en moins
- Profondeur 6 : ~92% de nœuds en moins
- Profondeur 9 : ~99% de nœuds en moins

================================================================================
"""