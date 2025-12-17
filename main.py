import random
def get_ai_move():
    moves = ["🪨","📄","✂️"]
    return random.choice(moves)
def get_player_move():
    move = input("Enter your move ( 🪨, 📄, ✂️): ").lower()
    while move not in ["🪨","📄","✂️"]:
        print("Invalid choice. Try again.")
        move = input("Enter your move ( 🪨, 📄, ✂️): ").lower()
    return move
def determine_winner(player,ai):
    if player == ai:
        return "tie"
    elif (player == "🪨" and ai =="✂️") or \
    (player == "✂️" and ai == "📄") or \
    (player == "📄" and ai == "🪨"):
        return "player"
def play_game(rounds=5):
    print("Welcome to Rock-Paper-Scissors!")
    player_score = 0
    ai_score = 0
    ties = 0
    for round_num in range(1, rounds +1):
        print(f"\nRound {round_num}:")
        player_move = get_player_move()
        ai_move = get_ai_move()
        print(f"AI chose:{ai_move}")
    result = determine_winner(player_move, ai_move)
    if result == "player":
        print("You win this round!")
        player_score += 1
    elif result == "ai":
        print("AI wins this round!")
        ai_score += 1
    else:
        print("It's a tie this round!")
        ties += 1 
        print(f"Score → You: {player_score}, AI: {ai_score}, Ties: {ties}")
    print("\nFinal Results:")
    print(f"You: {player_score}, AI: {ai_score}, Ties: {ties}")
    if player_score > ai_score:
        print("🎉 Congratulations, you win the game!")
    elif ai_score > player_score:
        print("🤖 AI wins the game!")
    else:
        print("It's a draw overall!")
        result = determine_winner(player_move, ai_move)
        if result == "player":
            print("You win this round!")
            player_score += 1
        elif result == "ai":
            print("AI wins this round!")
            ai_score += 1
        else:
            print("It's a tie this round!")
            ties += 1

        print(f"Score → You: {player_score}, AI: {ai_score}, Ties: {ties}")
    print("\nFinal Results:")
    print(f"You: {player_score}, AI: {ai_score}, Ties: {ties}")
    if player_score > ai_score:
        print("🎉 Congratulations, you win the game!")
    elif ai_score > player_score:
        print("🤖 AI wins the game!")
    else:
        print("It's a draw overall!")
if __name__ == "__main__":
    while True:
        play_game(rounds=5)  # You can change number of rounds here
        replay = input("\nDo you want to play again? (yes/no): ").lower()
        if replay != "yes":
            print("Thanks for playing! Goodbye 👋")
            break