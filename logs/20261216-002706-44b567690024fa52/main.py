def sum_scores_by_course(records):
    res={}
    for course, score in records:
        res[course]=res.get(course, 0)+ int(score)
    return res
n=int(input())
records = []
for _in range(n):
    c, s = input().split()
    records.append((c, int(s)))
ans=sum_scores_by_course(records)
for k, v in ans.items():
    print(k, v)