def common_end(a, b):
    #if a[0] and b[0], or a[-1] and b[-1] are the same, return True
    if a[0] == b[0]:
        return True
    if a[-1] == b[-1]:
        return True
    else:
        return False

def laststring(strings):
    # return the last string from list
    return strings[-1]


def middlelist(nums, a, b):
    return nums[a:b]

def centered_average(nums):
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
    return total/len(nums)
    
def count_evens(nums):
    even = 0
    for i in nums:
        if i % 2 == 0:
            even += 1
    return even
