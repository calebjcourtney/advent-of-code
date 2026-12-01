use std::fs;

pub fn get_data(day: &str) -> String {
    let file_path = format!("2026/inputs/input{}.txt", day);

    fs::read_to_string(&file_path)
        .unwrap_or_else(|_| {
            eprintln!(
                "Warning: Could not read file {}. Returning empty string.",
                file_path
            );
            String::new()
        })
        .trim_end()
        .to_string()
}

pub fn get_line_data(day: &str) -> Vec<String> {
    get_data(day)
        .lines()
        .map(|s| s.to_string())
        .filter(|s| !s.is_empty())
        .collect()
}

pub fn get_int_data(day: &str) -> Vec<i64> {
    get_line_data(day)
        .iter()
        .map(|line| line.parse().expect("expected an integer"))
        .collect()
}

pub fn mult(nums: impl IntoIterator<Item = i64>) -> i64 {
    nums.into_iter().product()
}
