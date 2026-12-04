use std::collections::HashMap;

use crate::y2026::utils;

const PATTERN: &str = "roygbv";

fn solve(data: &str) -> usize {
    let mut index = 0;
    let mut distance = 0;
    for ch in data.chars() {
        let next_index = PATTERN.find(ch).expect("character not in pattern");
        distance += if next_index > index {
            next_index - index
        } else {
            next_index + PATTERN.len() - index
        };
        index = next_index;
    }
    distance
}

pub fn main() {
    let data = utils::get_data("02");

    println!("{}", solve(&data));

    let mut counts: HashMap<char, usize> = HashMap::new();
    for ch in data.chars() {
        *counts.entry(ch).or_default() += 1;
    }
    let p2_data: String = "rvbgyo"
        .chars()
        .flat_map(|letter| {
            std::iter::repeat(letter).take(counts.get(&letter).copied().unwrap_or(0))
        })
        .collect();
    println!("{}", solve(&p2_data));
}
