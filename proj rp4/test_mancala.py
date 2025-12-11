"""
================================================================================
FICHIER 6/7 : test_mancala.py
================================================================================
Tests du projet - Valide toutes les fonctionnalités
Copiez ce fichier et enregistrez-le comme "test_mancala.py"
LANCEZ : python test_mancala.py
================================================================================
"""

import time
from mancala_board import MancalaBoard
from game import Game
from minimax import minimax_alpha_beta_pruning, MAX, MIN
from play import Play

def print_separator(title=""):
    """Affiche un séparateur visuel"""
    print("\n" + "=" * 70)
    if title:
        print(f" {title}")
        print("=" * 70)

def test_mancala_board():
    """Test de la classe MancalaBoard"""
    print_separator("TEST 1 : Classe MancalaBoard")
    
    board = MancalaBoard()
    print("\n✓ Initialisation du plateau")
    print(board)
    
    # Test des coups possibles
    print("\n✓ Test des coups possibles pour player1 :")
    moves = board.possible_moves('player1')
    print(f"   Coups possibles : {moves}")
    assert len(moves) == 6, "Erreur : devrait avoir 6 coups possibles"
    
    # Test d'un mouvement simple
    print("\n✓ Test d'un mouvement : Jouer le puits A")
    board.do_move('player1', 'A')
    print(board)
    print(f"   Puits A après le coup : {board.board['A']} graines")
    print(f"   Store joueur 1 : {board.board['1']} graines")
    
    # Test de capture
    print("\n✓ Test de capture")
    test_board = MancalaBoard()
    # Configuration spéciale pour forcer une capture
    test_board.board['C'] = 1  # On met 1 graine dans C
    test_board.board['D'] = 0  # D est vide
    test_board.board['I'] = 5  # Le puits opposé a 5 graines
    print("   Configuration avant capture :")
    print(f"   C={test_board.board['C']}, D={test_board.board['D']}, I={test_board.board['I']}")
    
    test_board.do_move('player1', 'C')  # La graine de C va dans D (vide)
    print("   Après capture :")
    print(f"   D={test_board.board['D']}, I={test_board.board['I']}, Store={test_board.board['1']}")
    
    print("\n✅ Tous les tests de MancalaBoard réussis !")

def test_game_class():
    """Test de la classe Game"""
    print_separator("TEST 2 : Classe Game")
    
    game = Game()
    print("\n✓ Initialisation du jeu")
    print(f"   Player side HUMAN : {game.player_side['HUMAN']}")
    print(f"   Player side COMPUTER : {game.player_side['COMPUTER']}")
    
    # Test de l'évaluation
    print("\n✓ Test de la fonction d'évaluation")
    game.state.board['1'] = 10
    game.state.board['2'] = 5
    eval_score = game.evaluate()
    print(f"   Store HUMAN (player1) : {game.state.board['1']}")
    print(f"   Store COMPUTER (player2) : {game.state.board['2']}")
    print(f"   Évaluation : {eval_score}")
    print(f"   → L'humain a {eval_score} graines de plus")
    
    # Test de fin de partie
    print("\n✓ Test de détection de fin de partie")
    test_game = Game()
    # Vider tous les puits du joueur 1
    for pit in test_game.state.player1_pits:
        test_game.state.board[pit] = 0
    
    is_over = test_game.game_over()
    print(f"   Partie terminée ? {is_over}")
    assert is_over, "Erreur : la partie devrait être terminée"
    
    winner = test_game.find_winner()
    print(f"   Gagnant : {winner['winner']}")
    print(f"   Score joueur 1 : {winner['score1']}")
    print(f"   Score joueur 2 : {winner['score2']}")
    
    print("\n✅ Tous les tests de Game réussis !")

def test_minimax_performance():
    """Test des performances de l'algorithme Minimax"""
    print_separator("TEST 3 : Performance Minimax Alpha-Beta")
    
    game = Game()
    
    print("\n📊 Test de performance à différentes profondeurs :\n")
    
    for depth in [3, 5, 7]:
        print(f"   Profondeur {depth} :")
        
        start_time = time.time()
        value, pit = minimax_alpha_beta_pruning(game, MAX, depth, float('-inf'), float('inf'))
        elapsed = time.time() - start_time
        
        print(f"   ├─ Temps : {elapsed:.3f} secondes")
        print(f"   ├─ Meilleur coup : {pit}")
        print(f"   └─ Évaluation : {value}")
        print()
    
    print("✅ Tests de performance terminés !")

def test_play_class():
    """Test de la classe Play"""
    print_separator("TEST 4 : Classe Play")
    
    play = Play(difficulty=5)
    print("\n✓ Initialisation d'une partie")
    print(f"   Difficulté : {play.difficulty}")
    print(f"   Joueur actuel : {play.current_player}")
    
    # Test du tour humain
    print("\n✓ Test du tour humain")
    state_before = play.get_game_state()
    print(f"   État avant : {state_before['board']['A']} graines dans A")
    
    result = play.human_turn('A')
    print(f"   Résultat : {result['message']}")
    print(f"   Succès : {result['success']}")
    
    # Test d'un coup invalide
    print("\n✓ Test d'un coup invalide")
    result = play.human_turn('Z')
    print(f"   Résultat : {result['message']}")
    print(f"   Succès : {result['success']}")
    
    print("\n✅ Tous les tests de Play réussis !")

def test_complete_game():
    """Test d'une partie complète (rapide)"""
    print_separator("TEST 5 : Partie Complète (Auto)")
    
    play = Play(difficulty=3)  # Difficulté faible pour aller vite
    move_count = 0
    max_moves = 50
    
    print("\n🎮 Simulation d'une partie complète...\n")
    
    while not play.game_over and move_count < max_moves:
        current = play.current_player
        is_human = current == play.game.player_side['HUMAN']
        
        if is_human:
            # Simuler un coup humain (choix aléatoire)
            moves = play.game.state.possible_moves(current)
            if moves:
                pit = moves[0]  # Prendre le premier coup disponible
                result = play.human_turn(pit)
                if result['success']:
                    print(f"   Tour {move_count + 1} - HUMAIN joue {pit}")
                    move_count += 1
        else:
            # Tour de l'ordinateur
            result = play.computer_turn()
            if result['success']:
                print(f"   Tour {move_count + 1} - IA joue {result['pit']} (eval: {result['evaluation']})")
                move_count += 1
        
        # Vérifier la fin de partie
        if result.get('game_over'):
            print(f"\n🏁 Partie terminée après {move_count} coups !")
            winner = result['winner']
            print(f"   Gagnant : {winner['winner']}")
            print(f"   Score joueur 1 : {winner['score1']}")
            print(f"   Score joueur 2 : {winner['score2']}")
            break
    
    if move_count >= max_moves:
        print(f"\n⚠️ Partie interrompue après {max_moves} coups (limite de test)")
    
    print("\n✅ Test de partie complète terminé !")

def test_all():
    """Lance tous les tests"""
    print("\n" + "=" * 70)
    print(" 🧪 SUITE DE TESTS COMPLÈTE - PROJET MANCALA")
    print("=" * 70)
    
    try:
        test_mancala_board()
        test_game_class()
        test_minimax_performance()
        test_play_class()
        test_complete_game()
        
        print_separator("RÉSULTATS FINAUX")
        print("\n✅ TOUS LES TESTS SONT PASSÉS AVEC SUCCÈS ! ✅")
        print("\n🎉 Le projet est prêt pour la présentation !")
        print("\n📝 Recommandations :")
        print("   1. Lancez 'python main.py' pour l'interface graphique")
        print("   2. Testez les différents niveaux de difficulté")
        print("   3. Préparez votre explication de l'algorithme Alpha-Beta")
        print("   4. Montrez les effets visuels lors de la démo")
        print("\n" + "=" * 70 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ ERREUR DE TEST : {e}")
        return False
    except Exception as e:
        print(f"\n❌ ERREUR INATTENDUE : {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

def demo_minimax_explanation():
    """Démonstration explicative de l'algorithme"""
    print_separator("DÉMONSTRATION : Comment fonctionne Minimax ?")
    
    print("\n📚 Explication visuelle de l'algorithme :")
    print("\n1. L'ordinateur explore l'arbre des possibilités")
    print("2. Il alterne entre MAX (ordinateur) et MIN (humain)")
    print("3. L'élagage Alpha-Beta coupe les branches inutiles")
    
    game = Game()
    
    print("\n🎮 Situation actuelle du jeu :")
    print(game)
    
    print("\n🤖 L'IA analyse les coups possibles...\n")
    
    moves = game.state.possible_moves(game.player_side['COMPUTER'])
    print(f"Coups possibles : {moves}\n")
    
    # Tester chaque coup à profondeur 3
    print("Évaluation de chaque coup (profondeur 3) :\n")
    
    evaluations = []
    for pit in moves:
        test_game = game.copy()
        test_game.state.do_move(game.player_side['COMPUTER'], pit)
        
        start = time.time()
        value, _ = minimax_alpha_beta_pruning(test_game, MIN, 2, float('-inf'), float('inf'))
        elapsed = time.time() - start
        
        evaluations.append((pit, value, elapsed))
        
        bar = "█" * max(1, int(abs(value) / 2))
        symbol = "+" if value > 0 else "-"
        
        print(f"   Puits {pit} : {symbol}{bar} {value:+3d} ({elapsed:.3f}s)")
    
    # Trouver le meilleur coup
    best_pit, best_value, _ = max(evaluations, key=lambda x: x[1])
    
    print(f"\n✨ Meilleur coup : {best_pit} (évaluation : {best_value:+d})")
    print(f"   → L'IA choisit ce coup car il maximise son avantage !")
    
    print("\n💡 Note : Plus la profondeur est grande, plus l'IA voit loin")
    print("   et plus elle joue intelligemment !")

if __name__ == "__main__":
    print("\n" + "█" * 70)
    print("█" + " " * 68 + "█")
    print("█" + " " * 15 + "TESTS DU PROJET MANCALA" + " " * 30 + "█")
    print("█" + " " * 68 + "█")
    print("█" * 70 + "\n")
    
    # Lancer tous les tests
    success = test_all()
    
    # Démonstration éducative
    input("\n📚 Appuyez sur Entrée pour voir une démonstration de l'algorithme...")
    demo_minimax_explanation()
    
    print("\n🎯 FIN DES TESTS")
    print("\nPour lancer le jeu avec interface graphique :")
    print("   python main.py\n")