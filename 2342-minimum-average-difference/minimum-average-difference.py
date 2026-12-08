class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        index=-1
        min_diff=float('INF')
        prefix_sum=[-1]*n
        suffix_sum=[-1]*n
        if len(nums)==0:
            return 0
        prefix_sum[0]=nums[0]
        for i in range(1,n):
            prefix_sum[i]=prefix_sum[i-1]+nums[i]
        for i in range(n):
            suffix_sum[i]=prefix_sum[n-1]-prefix_sum[i]
        for i in range(n):
            if (n-i-1)!=0:
                diff=abs((prefix_sum[i]//(i+1))-(suffix_sum[i]//(n-i-1)))
            else:
                diff=abs(prefix_sum[i]//(i+1))
            if diff<min_diff:
                index=i
                min_diff=diff
        return index