class Solution:
    def decodeString(self, s: str) -> str:
        stack = [] # bookmarks: (string built before a '[', repeat count for that bracket)
        cur_str = "" # the str being built at the curr bracket level
        cur_num = 0 # the repeat count being red (can be multidigit)

        for ch in s: # scan input one char at a time
            if ch.isdigit(): # digit: part of a repeat count
                cur_num = int(str(cur_num) + ch) # add the digit on the right: 1 then '2' -> 12
            elif ch == '[': # opening bracket: go one level deeper
                stack.append((cur_str, cur_num)) # save the context as a pair
                cur_str = "" # start fresh for the inside
                cur_num = 0 # reset the count as well
            elif ch == ']': # closing bracket: inside is finished
                prev_str, count = stack.pop() # get back the bookmark from the matching '['
                cur_str = prev_str + (count * cur_str) # repeat the inside, then attach it after the earlier text
            else: # letter
                cur_str += ch # add the letter to the str at the curr level
        
        return cur_str # every bracket is closed so cur_str holds the whole answer