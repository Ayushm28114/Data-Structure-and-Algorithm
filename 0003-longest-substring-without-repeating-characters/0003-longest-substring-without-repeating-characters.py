class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        st = set()
        count, curr_count = 0, 0
        i=0

        for ch in s:
            if ch not in st:
                curr_count+=1
                st.add(ch)
            else:
                while ch in st:
                    st.discard(s[i])
                    i+=1
                    curr_count -= 1
                st.add(ch)
                curr_count += 1
            count = max(curr_count, count)
        return count