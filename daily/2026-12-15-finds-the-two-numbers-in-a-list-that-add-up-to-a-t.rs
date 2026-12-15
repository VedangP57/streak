// Finds two numbers in a list that add up to a target and prints the result.
fn main() {
    let numbers = vec![2, 7, 11, 15];
    let target = 9;
    for (i, &x) in numbers.iter().enumerate() {
        for (j, &y) in numbers.iter().enumerate() {
            if i != j && x + y == target {
                println!("{} + {} = {}", x, y, target);
                return;
            }
        }
    }
}
