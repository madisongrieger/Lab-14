def union(l1,l2):
  ''' 
  list, list -> list
  takes two lists without duplicates and returns a sorted list with no duplicates of l1 and l2 combined

  >>> union([1, 2, 3, 5],[3, 4, 5])
  [1, 2, 3, 4, 5]
  >>> union([-13, 32, 52, 1],[34, 2, 5])
  [-13, 1, 2, 5, 32, 34, 52]
  >>> union([-5, 2, 5], [2, 8, -1])
  [-5, -1, 2, 5, 8]
  >>> union([-9, 8, -7], [0, 3, 6, 6])
  [-9, -7, 0, 3, 6, 8]
  >>> union([-10, -5, -5], [0, 5, 10])
  [-10, -5, 0, 5, 10]
  '''
  l3 = []
  for i in l1:
    if i not in l3:
      l3.append(i)
  for i in l2:
    if i not in l3:
      l3.append(i)
  l3.sort()
  return l3
