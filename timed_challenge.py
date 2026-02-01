"""
Timed Challenge (from timed_challenge.txt):

13. Balanced Symbols
Check if the brackets in a string are balanced.
Input: "{[()]}"
Output: True
Input: "{[(])}"
Output: False
"""

def balanced_symbols(s):
    # Stack is the best fit for matching nested symbols (last-opened must close first).
    # We push opening brackets, then pop/compare on closing brackets.
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []

    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:
            # Ignore non-bracket characters (optional but makes function more robust)
            continue

    return len(stack) == 0


if __name__ == "__main__":
    tests = [
        ("{[()]}", True),
        ("{[(])}", False),
        ("", True),             # edge: empty string
        ("[", False),           # edge: missing close
        ("]", False),           # edge: starts with close
        ("([]{})", True),       # mixed valid
        ("([)]", False),        # crossed nesting
        ("abc{[x(y)]}z", True)  # includes non-bracket chars
    ]

    for s, expected in tests:
        result = balanced_symbols(s)
        print(f"{s!r} -> {result} (expected {expected})")


# Reflection (200–300 words)
"""
For this timed challenge, I chose a stack because the problem is about validating properly nested brackets, and stacks naturally match the “last in, first out” behavior of nested symbols. Each time I see an opening bracket, I push it onto the stack. When I see a closing bracket, I check whether the most recent opening bracket (the top of the stack) matches the correct pair. This makes each character processed once, giving an O(n) runtime with O(n) space in the worst case.

The 30-minute timer pushed me toward a simple and reliable approach rather than trying to be overly clever. I focused on correctness first (handling mismatched pairs, early closing brackets, and leftover openings), then added a few tests to prove the solution works. Under time pressure, I chose to ignore non-bracket characters instead of rejecting them, because it made the function more robust without adding much complexity.

A compromise I made was keeping the stack as a plain Python list instead of building a custom stack class, because Python lists already support push/pop in O(1) average time and this saved time. If this were a larger project, I might add stricter input validation and more organized unit tests, but for an interview-style timed task, the current solution is clear, efficient, and easy to explain.
"""
