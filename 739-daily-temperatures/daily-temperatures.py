class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        st=[]
        n=len(temperatures)
        ans=[0]*n
        for i in range(n):
            while st and temperatures[i]>temperatures[st[-1]]:
                index=st.pop()
                ans[index]=i-index
            st.append(i)
        return ans