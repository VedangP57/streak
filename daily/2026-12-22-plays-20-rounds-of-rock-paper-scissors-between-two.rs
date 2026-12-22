/// Plays 20 rounds of rock-paper-scissors between two fixed strategies.
fn main() {
    use std::io::Write;

    const ROCK: usize = 0;
    const PAPER: usize = 1;
    const SCISSORS: usize = 2;

    let mut stdout = std::io::stdout();

    let strategies = vec![
        vec![ROCK, PAPER, SCISSORS], // Always Rock
        vec![SCISSORS, ROCK, PAPER], // Always Scissors
    ];

    for round in 0..20 {
        let player1 = strategies[0][round % strategies[0].len()];
        let player2 = strategies[1][round % strategies[1].len()];
        let result = match (player1, player2) {
            (ROCK, SCISSORS) | (SCISSORS, PAPER) | (PAPER, ROCK) => "Player 1 wins",
            (SCISSORS, ROCK) | (PAPER, SCISSORS) | (ROCK, PAPER) => "Player 2 wins",
            _ => "Draw",
        };
        writeln!(stdout, "Round {}: {}", round + 1, result).unwrap();
    }
}
