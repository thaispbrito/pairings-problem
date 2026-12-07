# def find_pairs(num_string):

#   numbers = num_string.split()
#   nums = sorted(numbers, key=int)
#   pairs = set()

#   for i in range(len(nums)):
#     for j in range(len(nums)):

#       if nums[i] != nums[j] and int(nums[i]) < int(nums[j]):
#         pair = (int(nums[i]), int(nums[j]))
#         pairs.add(pair)

  # return pairs

# Alternative solution:
def find_pairs(num_string):

  numbers = num_string.split()
  nums = sorted(numbers, key=int)
  pairs = set()

  for i in range(len(nums)):
      for j in range(i + 1, len(nums)):
          pair = (int(nums[i]), int(nums[j]))
          pairs.add(pair)

  return pairs

# Time complexity: O(n²), where n is the number of
# numbers in the input string.
# Splitting takes O(n), sorting takes O(n log n),
# and the nested loops take O(n²).
# Therefore, O(n²) is the dominant term.

# Space complexity: O(n²), because we create two
# lists of size n and a set that can store up to
# n(n-1)/2 unique pairs.


# Test cases
assert find_pairs("7 3 99") == {(7, 99), (3, 7), (3, 99)}
assert find_pairs("2 1") == {(1, 2)}
assert find_pairs("24 7 365 94") == {(7, 94), (24, 94), (94, 365), (7, 365), (24, 365), (7, 24)}
assert find_pairs("94") == set()

print("All tests passed!")
print("Finished early? Discuss time & space complexity")