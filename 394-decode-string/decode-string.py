class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        cur_str = ""
        cur_num = 0

        for ch in s:
            if ch.isdigit():
                cur_num = int(str(cur_num) + ch)
            elif ch == '[':
                stack.append((cur_str, cur_num)) # save the context as a pair
                cur_str = "" # start fresh for the inside
                cur_num = 0 # reset the count as well
            elif ch == ']':
                prev_str, count = stack.pop() # unpack tuple
                cur_str = prev_str + (count * cur_str)
            else: # letter
                cur_str += ch
        
        return cur_str