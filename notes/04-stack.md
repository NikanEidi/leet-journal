# Pattern: Stack

![Stack / Valid Parentheses visual recap](../assets/04-stack-valid-parentheses.webp)

I reach for this whenever the most recently seen thing matters more than anything earlier — matching, undoing, or backtracking in the reverse order things were opened. Mental model: a pile of plates, you can only add or remove from the top. LIFO (Last In, First Out). In Python, a plain `list` with `.append()` (push) and `.pop()` (pop, no argument) does the job.

## Valid Parentheses — 2026-12-07

Given a string of `()[]{}`, check whether every bracket closes in the right order. I push every opening bracket onto a stack. When I hit a closing bracket, I check the top of the stack (`stack[-1]`) against a `pairs` dict that maps each closing bracket to the opening bracket it should match. If it matches, pop. If it doesn't match, or the stack is already empty when I hit a closing bracket, the string is invalid. At the end, the string is only valid if `is_valid` never flipped to `False` AND the stack is empty (catches a string like `"((("` — never triggers the mismatch branch, but leaves unmatched opens behind).

```python
u_input = "{[]}"
l_bracket = []
is_valid = True

pairs = {
    ")": "(",
    "]": "[",
    "}": "{"
}

for bracket in u_input:
    if bracket in "{([":
        l_bracket.append(bracket)
    elif bracket in "}])":
        if len(l_bracket) != 0:
            if l_bracket[-1] == pairs[bracket]:
                l_bracket.pop()
            else:
                is_valid = False
        else:
            is_valid = False

if len(l_bracket) == 0 and is_valid:
    print("valid")
else:
    print("Invalid")
```

Tested against `"([)]"`, `"(]"`, `"((("`, and `"()[]{}"` after the first pass worked — all four came back correct.

## Common mistakes I actually hit

- Tried to loop over `len(l_bracket)` directly — `len()` returns a single int, not something iterable. The loop needs to run over the input string itself (`for bracket in u_input`), not over the stack.
- Pushed the whole input string (`l_bracket.append(u_input)`) instead of just the current character (`bracket`).
- Checked `bracket == "{["` instead of `bracket in "{(["` — comparing a single character against a literal multi-character string can never be true; membership (`in`) is what's needed when checking against a set of valid characters.
- Used `is not 0` instead of `!= 0` to compare a length to a number — `is`/`is not` check identity (same object in memory), not value equality. Only `==`/`!=` compare values correctly for numbers.
- Called `.pop(bracket)` instead of `.pop()` — passing an argument to `.pop()` treats it as an index, not a value to remove. Since the match was already confirmed via `stack[-1]`, no argument is needed; it always removes the top.
- Checked `len(l_bracket) == 0` before pushing an opening bracket — that guard only matters before a *pop*, never before a push. An opening bracket always gets pushed, stack empty or not.
- Forgot the final `len(stack) == 0` check after the loop — a boolean flag alone misses the case where every closing bracket matched fine but open brackets were left over unmatched (e.g. `"((("`).

## When I would NOT reach for a stack

- When order doesn't matter and I just need to know if something was seen before — a hashmap/set is the right tool, not a stack.
- When I need to look at *any* previous element, not just the most recent one — a stack only gives you the top; a list with full indexing is better if order further back matters.
