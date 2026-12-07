def contains(l1,l2):
  """ 
  list,list->boolean
  takes in two lists, l1 and l2, and returns True if all of the elements of l1 are in l2, False otherwise.

  >>> contains([1,2,3,4],[32,3,5])
  False
  >>> contains([1,2],[4,2,56,1])
  True
  >>> contains([1,1],[1,6,2])
  False
  >>> contains([3,4],[2,3,4,5])
  True
  >>> contains([5,6],[1,2,3,4])
  False
  >>> contains([7,8],[5,6,7,8])
  True
  """
  l3 = []
  for i in l2:
    l3.append(i)
  for i in l1:
    if i not in l3:
      return False
    l3.remove(i)  
  return True
