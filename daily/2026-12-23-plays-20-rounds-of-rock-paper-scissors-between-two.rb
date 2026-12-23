# This program plays 20 rounds of rock-paper-scissors between two fixed strategies and prints the results.

# Define the fixed strategies for both players
PLAYER_1_STRATEGY = :rock
PLAYER_2_STRATEGY = :scissors

# Define the possible moves
MOVES = [:rock, :paper, :scissors]

# Function to determine the winner of a round
def determine_winner(player1_move, player2_move)
  if player1_move == player2_move
    "tie"
  elsif (player1_move == :rock && player2_move == :scissors) ||
        (player1_move == :scissors && player2_move == :paper) ||
        (player1_move == :paper && player2_move == :rock)
    "Player 1 wins"
  else
    "Player 2 wins"
  end
end

# Play 20 rounds of rock-paper-scissors
20.times do |round|
  player1_move = PLAYER_1_STRATEGY
  player2_move = PLAYER_2_STRATEGY
  result = determine_winner(player1_move, player2_move)
  puts "Round #{round + 1}: #{player1_move} vs #{player2_move} - #{result}"
end
