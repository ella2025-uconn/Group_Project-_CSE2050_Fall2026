from product import Product
#from store import Store - commenting out bc it gives an error when running unittest. Uncomment out if you want to test algorithms or test algorithms in the store.py file 
def fewest_coins(coins , amount, coin_cache = None ):
  '''Calculates the minimum number of coins needed to make change for inputted amount'''
  min = float("inf")
  if coin_cache is None :
    coin_cache = {}
  if amount in coins:
    coin_cache[amount] = 1
    return 1
  if amount in coin_cache:
    return coin_cache[amount]
  if amount == 0:
    return 0

  val = [i for i in coins if i <= amount]
  for c in val:
    num = 1 + fewest_coins(coins, amount - c, coin_cache)
    if num < min:
      min = num
      coin_cache[amount] = min  

  if min == float("inf"):
    return -1
  return min

def selection_sort(products):
  """this algorthim compares the product ids to find the largest and moves it to the end and repeats moving the next largest to the next spot """
  length = len(products)
  for i in range(length - 1):
    max = 0
    sort = length - i
    for j in range(sort):
      if products[j].get_id() > products[max].get_id():
        max = j

      if sort - 1 != max:
        products[sort - 1], products[max] =  products[max], products[sort - 1]

def binary_search(products, product_id):
  """Searches through a sorted list using binary search"""
  low = 0
  high =len(products) - 1
  if low > high:
    return -1

  mid = (low + high) // 2

  if products[mid].get_id() == product_id:
    return mid
  elif products[mid].get_id() > product_id:
    return binary_search(products[low : mid - 1 ], product_id)
  else:
    return binary_search(products[mid + 1 : high], product_id)
      
def recursive_total_price(products):
  """Calculates the total price of products in a list, recursively"""
  if len(products) == 0:
    return 0
  else:
    return products[0].price + recursive_total_price(products[1:])

def bubble_sort(products):
  """Sorts products by id in-place via bubble sort"""
  for i in range(len(products) - 1):
    swapped = True
    for j in range(len(products) - 1 - i):
      if products[j].get_id() > products[j + 1].get_id():
        products[j], products[j+1] = products[j+1], products[j]
        swapped = True 
    if not swapped: break

def insertion_sort(products):
  """Sorts products by id in-place via insertion sort"""
  for i in range(1, len(products)):
    j = i
    while j > 0 and products[j - 1].get_id() > products[j].get_id():
      products[j], products[j-1] = products[j-1], products[j]
      j -= 1
  return products

def merge(A , B , products):
  i = 0
  j = 0
  while i < len(A) and j < len(B):
    if A[i].get_id() <= B[j].get_id():
        products[i+j] = A[i]
        i += 1
    else:
        products[i+j] = B[j]
        j += 1
  products[i+j:] = A[i:] + B[j:]
  return products
      
def merge_sort(products):
    if len(products) < 2:
        return products 

    # Divide
    mid = len(products) // 2
    A = products[:mid]
    B = products[mid:]

    # Conquer
    A = merge_sort(A)
    B = merge_sort(B)
    # Combine
    merge(A, B , products)
    return products

def partition(products , i, j):
    pivot = j -1
    j = pivot -1

    while i < j :
        while i < j and products[i].get_id() < products[pivot].get_id():
            i += 1
        while i < j and products[j].get_id() >= products[pivot].get_id():
            j -= 1
        if i < j:
            products[i], products[j] = products[j], products[i]
    if products[i].get_id() < products[pivot].get_id():
        i += 1
    products[pivot], products[i] = products[i], products[pivot]
    pivot = i
    return pivot
    

def quick_sort(products, left = 0 , right = 0):
    left, right = left, right if right != 0 else len(products)
    if right - left <= 1:
      return products
    
    pivot = partition(products, left, right)

    quick_sort(products, left, pivot)
    quick_sort(products, pivot + 1, right) 
def quick_select(products, k):
  if k < 1 or k > len(products):
    return None
  left, right = 0, len(products)
  pivot = partition(products, left, right)

  if k == (pivot + 1):
    return products[pivot]
  elif k <= pivot:
    return quick_select(products[left:pivot], k)
  else:
    return quick_select(products[pivot+ 1: right], k - (pivot + 1))




if __name__ == "__main__":
    pass