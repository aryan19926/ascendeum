import random

class SnakeLadderGame:
    def __init__(self, board_size):
        self.board_size = board_size
        self.board = board_size * board_size
        self.player_positions = [0] * 4 
        self.player_pos_history = [[] for _ in range(4)] 
        self.dice_history = [[] for _ in range(4)] 
        self.current_player = 0

    def roll_dice(self):
        return random.randint(1, 6)

    def play_game(self):
        while True:
            input(f"Player {self.current_player + 1}'s turn, Press Enter to roll the dice.")
            roll = self.roll_dice()
            print(f"Player {self.current_player + 1} rolled {roll}")

            new_pos = self.player_positions[self.current_player] + roll

            if new_pos > self.board:
                print(f"Player {self.current_player + 1} cannot move; they remain at position {self.player_positions[self.current_player]}.")
                self.dice_history[self.current_player].append(roll)
            else:
                self.player_positions[self.current_player] = new_pos
                print(f"Player {self.current_player + 1} moved to {self.player_positions[self.current_player]}")

                # Record the dice roll
                self.dice_history[self.current_player].append(roll)

                # Check for a win condition
                if self.player_positions[self.current_player] == self.board:
                    print(f"Player {self.current_player + 1} wins!")
                    break

            self.current_player = (self.current_player + 1) % 4  # Move to the next player

        self.show_history()  # Show history only once when the game ends

    def show_history(self):
        print("\n--- Game History ---")
        for i in range(4):
            print(f"Player {i + 1} Position History: {self.player_positions[i]}")
            print(f"Player {i + 1} Dice History: {self.dice_history[i]}")

if __name__ == "__main__":
    size = int(input("Enter board size: "))
    game = SnakeLadderGame(size)
    game.play_game()
