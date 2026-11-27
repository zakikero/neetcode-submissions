class Solution:
    def __init__(self):
        self.urlMap = {}
        self.customUrl = "https://TinyUrlLeetcode.com/"
        self.counter = 0
        
    def encode(self, longUrl: str) -> str:
        url = self.customUrl + str(self.counter)
        self.urlMap[url] = longUrl
        self.counter += 1
        return url
                

    def decode(self, shortUrl: str) -> str:
        return self.urlMap[shortUrl]
