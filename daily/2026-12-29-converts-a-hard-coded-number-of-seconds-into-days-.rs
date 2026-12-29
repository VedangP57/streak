// Converts a hard-coded number of seconds into days, hours, minutes, and seconds.

fn main() {
    let total_seconds = 123456;
    let days = total_seconds / (24 * 3600);
    let hours = (total_seconds % (24 * 3600)) / 3600;
    let minutes = (total_seconds % 3600) / 60;
    let seconds = total_seconds % 60;

    println!("{} days, {} hours, {} minutes, {} seconds", days, hours, minutes, seconds);
}
