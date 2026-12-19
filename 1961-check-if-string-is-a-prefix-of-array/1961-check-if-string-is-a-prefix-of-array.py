class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        
        prefix=""
        for word in words:
            prefix=prefix+word
            if prefix == s:
                return True
        
        return False