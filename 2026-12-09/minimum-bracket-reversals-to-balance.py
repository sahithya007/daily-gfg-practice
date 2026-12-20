# Minimum Bracket Reversals to Balance (Medium)
# https://www.geeksforgeeks.org/problems/count-the-reversals0401/1
# Solved 2026-12-09 — Python 3

def countMinReversals(s):
    if len(s) % 2 == 1:
        return -1
    open_needed = 0
    close_needed = 0
    for ch in s:
        if ch == '{':
            open_needed += 1
        elif open_needed > 0:
            open_needed -= 1
        else:
            close_needed += 1
    return (open_needed + 1) // 2 + (close_needed + 1) // 2
