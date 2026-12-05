//! Prints total logged days and the longest run of consecutive days in README.md.
use std::{env, fs, process};

/// Days since 1970-01-01 for a `YYYY-MM-DD` date (civil-from-days inverse).
fn day_number(s: &str) -> Option<i64> {
    let mut parts = s.split('-');
    let y: i64 = parts.next()?.parse().ok()?;
    let m: i64 = parts.next()?.parse().ok()?;
    let d: i64 = parts.next()?.parse().ok()?;
    if parts.next().is_some() || !(1..=12).contains(&m) || !(1..=31).contains(&d) {
        return None;
    }
    let y = if m <= 2 { y - 1 } else { y };
    let era = y.div_euclid(400);
    let yoe = y - era * 400;
    let mp = (m + 9) % 12;
    let doy = (153 * mp + 2) / 5 + d - 1;
    let doe = yoe * 365 + yoe / 4 - yoe / 100 + doy;
    Some(era * 146_097 + doe - 719_468)
}

fn main() {
    let path = env::args().nth(1).unwrap_or_else(|| "README.md".into());
    let text = fs::read_to_string(&path).unwrap_or_else(|e| {
        eprintln!("{path}: {e}");
        process::exit(1);
    });

    let mut days: Vec<i64> = text
        .lines()
        .filter_map(|l| l.trim().strip_prefix("- "))
        .filter_map(day_number)
        .collect();
    days.sort_unstable();
    days.dedup();

    let (mut longest, mut run) = (0, 0);
    for (i, d) in days.iter().enumerate() {
        run = if i > 0 && d - days[i - 1] == 1 { run + 1 } else { 1 };
        longest = longest.max(run);
    }
    println!("total days: {}\nlongest streak: {longest} day(s)", days.len());
}
