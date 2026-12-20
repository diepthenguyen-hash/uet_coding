def process_scores(data): 
    # Add your code here 
  if not data:
     return (0.0, [])
avg=round(sum(score for name, score in data)/len(data), 2)
above=sorted([name for name, score in data if score >avg])

return (avg, above)
data=eval(input())
print(process_scores(data))


























  
    return

data = eval(input())
print(process_scores(data))