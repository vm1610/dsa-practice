class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        seen = set()
        for i in range (len(nums)):
            if nums[i] in seen:
                return True
            
            seen.add(nums[i])   

        return False
             
            
if __name__ =="__main__":
    s =Solution()
    print(s.containsDuplicate([1,2,3,1]))

