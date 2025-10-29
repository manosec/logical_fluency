l = [10, 20, 30, 40, 50]

def removeElement(nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        if len(nums) < 0:
            return
        count = 0

        for i in range(len(nums)):
            if nums[i] != val:
                nums[count] = nums[i]
                count +=1

        return count
    
removeElement(l, 20)
print(l)