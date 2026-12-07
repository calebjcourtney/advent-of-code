#[path = "../2026/rust/utils.rs"]
mod utils;

#[path = "../2026/rust/day01.rs"]
mod day01;
#[path = "../2026/rust/day02.rs"]
mod day02;

pub fn run_day(day: u32) {
    match day {
        1 => day01::main(),
        2 => day02::main(),
        _ => {
            eprintln!("Error: Day {} not yet implemented for year 2026.", day);
            std::process::exit(1);
        }
    }
}
