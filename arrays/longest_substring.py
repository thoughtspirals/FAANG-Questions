class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_index = {}  # Dictionary to store the last index of each character
        max_length = 0
        start = 0  # Left boundary of the current window

        print(f"Processing string: {s}\n")
        for end, char in enumerate(s):
            print(f"Step {end}: Processing '{char}'")

            # If the character is already in the window, move the start
            if char in char_index and char_index[char] >= start:
                print(f"  '{char}' is a duplicate. Moving start from {start} to {char_index[char] + 1}")
                start = char_index[char] + 1

            # Update the last seen index of the character
            char_index[char] = end

            # Calculate the current window length
            current_length = end - start + 1
            max_length = max(max_length, current_length)

            print(f"  Window: s[{start}:{end + 1}] -> '{s[start:end + 1]}'")
            print(f"  Current Length: {current_length}, Max Length: {max_length}\n")

        print(f"Final Max Length: {max_length}")
        return max_length


# Example usage:
s = "abcabcbb"
solution = Solution()
solution.lengthOfLongestSubstring(s)
