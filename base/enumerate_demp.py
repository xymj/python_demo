
nums = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven']
itr = enumerate(nums)
print(type(itr))
print(itr)
print(next(itr))

itr2 = enumerate(nums, start=1)
print("itr2: ", next(itr2))
for index, value in itr2:
    print(f"index: {index}, value: {value}")


for idx, val in enumerate(nums, start=1000):
    print(f"idx: {idx}, val: {val}")

