class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
       prefix = []
       prefix_int = 1
       for i in nums:
            prefix_int = prefix_int * i
            prefix.append(prefix_int)
       postfix = []
       postfix_int = 1
       for i in reversed(nums):
            postfix_int = postfix_int * i
            postfix.append(postfix_int)
       postfix.reverse()
        
       result = []
       for i, num in enumerate(nums):
           if i == 0:
               result.append(1 * postfix[i + 1])
           elif i == len(nums) - 1:
               result.append(1 * prefix[i - 1])
           else:
               result.append(prefix[i - 1] * postfix[i + 1])          
       return result
               
           
