class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        count=0
        l=list(hamsters)
        n=len(l)
        for i in range(len(l)):
            if l[i]=='H':
                if i>0 and l[i-1]=='B':
                    continue
                elif i+1<n and l[i+1]=='.':
                    l[i+1]='B'
                    count+=1
                elif  i>0 and l[i-1]=='.':
                    l[i-1]='B'
                    count+=1
                else:
                    return -1
        return count
