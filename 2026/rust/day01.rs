use std::collections::HashMap;

use crate::y2026::utils;

pub fn main() {
    let data = utils::get_int_data("01");

    let mut counts: HashMap<i64, usize> = HashMap::new();
    let mut order = Vec::new();
    for n in data {
        if !counts.contains_key(&n) {
            order.push(n);
        }
        *counts.entry(n).or_default() += 1;
    }

    order.sort_by(|a, b| counts[b].cmp(&counts[a]));

    // part 1
    println!("{}", utils::mult(order.iter().take(3).copied()));
    // part 2
    println!("{}", utils::mult(order.iter().rev().take(3).copied()));
}
