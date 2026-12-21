def is_isomorphic(a: str, b: str) -> bool:
  if len(a)=len(b) and len(set(a))=len(set(b))=len(set(a,b))
  return True 
  
a, b = input().split()
print(is_isomorphic(a, b))