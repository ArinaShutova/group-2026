def find_duplicate(nums: list[int]) -> int:
    if len(nums) < 2:
        raise ValueError
    for number in nums:
        if number < 1 or number > len(nums) - 1:
            raise ValueError

    # ищем встречу черепахи и зайца внутри цикла
    slow = nums[0]
    fast = nums[nums[0]]
    while slow != fast:
        slow = nums[slow]
        fast = nums[nums[fast]]

    # ищем начало цикла - это и есть повтор
    slow = 0
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow
