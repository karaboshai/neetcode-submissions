class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        prefix = []
        postfix =[]

        for i in range(len(nums)):
            prefix.append(0)
            postfix.append(0)
            result.append(0)

        for i in range(len(nums)):
            if i == 0:
                prefix[i] = nums[i]
            else:
                prefix[i] = nums[i] * prefix[i-1]

        for i in range(1, len(nums) + 1):
            if i == 1:
                postfix[-i] = nums[-i]
            else:
                postfix[-i] = nums[-i] * postfix[-i+1]

        for i in range(len(nums)):
            left = prefix[i-1] if i > 0 else 1
            right = postfix[i+1] if i < len(nums)-1 else 1

            result[i] = left * right

        return result