def common_end(a: list, b: list) -> bool:
    #if a[0] and b[0], or a[-1] and b[-1] are the same, return True
    if a[0] == b[0]:
        return True
    if a[-1] == b[-1]:
        return True
    else:
        return False
def laststring(strings: list) -> str:
    #return the last string from list
    return strings[-1]
def middlelist(nums: list, a: int, b: int) -> list:
    return nums[a:b]
def centered_average(nums: list) -> float:
    min = 0
    max = 0
    total = 0
    for x in nums:
        if x > max:
            max = x
            total += x
        if x < min:
            min = x
            total += x
        else:
            total += x
    total -= min
    total -= max
    return total / len(nums)
def count_evens(nums: list) -> int:
    even = 0
    for i in nums:
        if i % 2 == 0:
            even += 1
    return even