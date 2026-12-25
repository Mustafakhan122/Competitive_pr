# Practice: Product Of Array Except Self | Medium | Prefix and suffix products
# https://leetcode.com/problems/product-of-array-except-self/
# AI-generated Python. Checked on the cases below; no judge submission.

def product_except_self(nums):
    result = [1] * len(nums)
    left = right = 1
    for i, value in enumerate(nums):
        result[i] *= left
        result[~i] *= right
        left *= value
        right *= nums[~i]
    return result


if __name__ == '__main__':
    cases = [
        (([1, 2, 3, 4],), [24, 12, 8, 6]),
        (([0, 2, 0],), [0, 0, 0]),
        (([-1, 0],), [0, -1]),
    ]
    for args, expected in cases:
        result = product_except_self(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
