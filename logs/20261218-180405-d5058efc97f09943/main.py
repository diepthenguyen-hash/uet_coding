a=list(map(int, input().split()))
max_dodai=0
for i in a:
    if (i+1) in a:
       dodai=a.count(i)+a.count(i+1)
       if dodai > max_dodai:
          max_dodai=dodai
print(max_dodai)