# Big-O Notes (Week 1 / Day 1)

- Definitions: Big-O (upper bound), Big-Theta (tight bound), Big-Omega (lower bound).
- Drop constants and non-dominant terms; focus on growth rate as n → ∞.
- Composition rules:
  - Sequential work adds: O(f(n)) + O(g(n)) → O(f(n) + g(n)).
  - Nested work multiplies: O(f(n) · g(n)).
- Common complexities: O(1), O(log n), O(n), O(n log n), O(n^2), O(2^n), O(n!).
- Patterns:
  - Hash lookups: average O(1) operations; use sets/dicts to cut O(n) scans.
  - Sorting trade-off: pre-sort O(n log n) to enable binary search O(log n).
  - Sliding window and two pointers often reduce O(n^2) to O(n).
- Space complexity matters: track auxiliary memory beyond inputs.

