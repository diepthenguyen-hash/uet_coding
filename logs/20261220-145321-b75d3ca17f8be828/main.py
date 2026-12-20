s= input().strip()
stack=[]
pairs={')': '(', ']': '[', '}': '{'}
for ch in s:
    if ch in "([{":
       stack.append(ch)
    elif ch in ")]}":
         if not stack or stack[-1] != pairs[ch]:
            print("NO")
            exit()
         stack.pop()
print("YES" if not stack else "NO")