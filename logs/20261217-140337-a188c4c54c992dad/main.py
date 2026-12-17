def user_only(w, a):
    return set(w.lower())<= set(a.lower())
def user_all(w, r):
    return set(r.lower())<= set(w.lower())
def check_word(w, a, r):
    return len(w) >= 4 and user_all(w, r) and user_only(w, a)
def word_score(w, a, r):
    if not check_word(w, a, r): return 0
    return (1 if len(w) == 4 else len(w)) + (7 if user_all(w, a) else 0)

a, r, n = input().strip(), input().strip(), int(input())
total = 0
for _ in range(n):
    w = input().strip()
    s = word_score(w, a, r)
    print(w, s)
    total += s
print("Total:", total)

        