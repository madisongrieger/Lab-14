def contains(l1,l2):
  """ 
  list,list->boolean
  takes in two lists, l1 and l2, and return True if all of the elements of l1 are in l2, False otherwise.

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
  """
  for i in l1:
    if i not in l2:
      return False
  return True
