# Pattern: Two Pointers

I use two pointers when I can look at two positions and use what I see to decide which position to move. The pointers in my Python code are just integer indexes. The important part is being able to explain why moving a pointer lets me skip some pairs safely.

## Container With Most Water

In [my solution](../code/10_two_pointers.py), I start with the left pointer on the first wall and the right pointer on the last wall. That gives me the widest pair first. The width is the difference between the indexes. The shorter wall limits the water level, so the area is the width times the shorter height. I keep the best area I have seen.

If the left wall is shorter and I keep it in place, moving the right pointer inward can only make the gap smaller. The water level still cannot go above the left wall, so every remaining pair with that left wall is at most as good as the one I just checked. That is why I can move the left pointer. The same reasoning works when the right wall is shorter.

When both walls are the same height, I move both pointers. Keeping either wall and moving the other one inward makes the gap smaller, and the wall I keep still caps the height. I already checked the best possible pair involving either of those two walls within the remaining range.

I stop when the pointers meet or cross, because I need two distinct walls. On my sample, the walls at indexes 1 and 8 give a width of 7 and a usable height of 7, for an area of 49. The script prints 49. The scan takes O(n) time and O(1) extra space.

## Valid Palindrome

In [my solution](../code/12_valid_palindrome.py), I start at opposite ends of the string. If a character fails `isalnum()`, I move just that pointer and use `continue` to start the loop again. Once I have two letters or digits, I compare their lowercase forms. If they match, I move both pointers inward. If they differ, I return `False`.

I first wrapped the string in brackets. `["A, b a!"]` is a list with one item because the comma is inside the quotes. That made `len(...) - 1` equal to zero. With the string itself, the right pointer starts at index 6 on the exclamation mark.

My first comparison returned `True` as soon as a pair matched. That would accept `"abca"` after comparing the two outer `a` characters, without ever reaching `b` and `c`. I fixed it by moving both pointers after a match and returning `True` only after the loop finishes.

My sample `"A, b a!"` returned `True`. The edge-case checks also covered mismatches, punctuation on both ends, a digit paired with a letter, and an empty string. The scan takes O(n) time and O(1) extra space.
