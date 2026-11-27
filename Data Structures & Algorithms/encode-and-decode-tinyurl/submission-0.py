class Solution:
    def __init__(self):
        self.urlMap = {}
        self.customUrl = "https://TinyUrlLeetcode.com/"
        
    def encode(self, longUrl: str) -> str:
        curChar = longUrl[0]
        count = 0

        extension = ""

        for c in longUrl: 
            if c == curChar:
                count += 1
            else:
                extension += curChar
                extension += str(count)

                count = 1
                curChar = c

        self.urlMap[extension] = longUrl
        return extension
                

    def decode(self, shortUrl: str) -> str:
        return self.urlMap[shortUrl]
