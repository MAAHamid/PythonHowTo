from typing import List

# nums = [4, 60, 11, 5]
# target = 9

# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         for i in range(len(nums)):
#             for j in range(i+1,len(nums)):
#                 if nums[i]+nums[j] == target:
#                     return [nums[i],nums[j]]
#                 else: j+=1

# print(Solution().twoSum(nums, target))

########################################################

# nums1 = list(range(0, 10, 1))
# nums2 = list(range(11, 20, 1))

# class Solution:
#     def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
#         merged_array = []
#         i, j = 0, 0
#         while i < len(nums1) and j < len(nums2):
#             if nums1[i] <= nums2[j]:
#                 merged_array.append(nums1[i])
#                 i+=1
#             elif nums1[i] > nums2[j]:
#                 merged_array.append(nums2[j])
#                 j+=1
#         if i == len(nums1):
#             merged_array.extend(nums2[j:])
#         elif j == len(nums2):
#             merged_array.extend(nums1[i:])
#         n = len(merged_array)
#         mid = n // 2
#         if n % 2 == 0:
#             median = (merged_array[mid - 1] + merged_array[mid]) / 2
#         else:
#             median = merged_array[mid]
#         return median


# print(Solution().findMedianSortedArrays(nums1, nums2))
            
########################################################

# from typing import List
# height = [1,8,6,2,5,4,8,3,7]

# class Solution:
#     def maxArea(self, height: List[int]) -> int:
#         max_area = 0
#         for i in range(len(height)):
#             if height[i] > height[len(height)-i-1]:
#                 area = height[len(height)-i]*(len(height)-i-1)
#             else:
#                 area = height[i]*(len(height)-i)
#             if area > max_area:
#                 max_area = area
#             i+=1
#         return max_area

# print(Solution().maxArea(height))

########################################################

nums = [-1,0,1,2,-1,-4]

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        sol=[]

        for i in range(len(nums)):
            lp=i+1
            rp=len(nums)-1
            while rp > lp:
                if nums[i]+nums[lp]+nums[rp] > 0:
                    rp -=1
                elif nums[i]+nums[lp]+nums[rp] < 0:
                    lp +=1
                elif nums[i]+nums[lp]+nums[rp] == 0:
                    if [nums[i],nums[lp],nums[rp]] not in sol: sol.append([nums[i],nums[lp],nums[rp]])
                    rp -=1; lp +=1
                elif rp-lp==1: break
        return sol

print(Solution().threeSum(nums))