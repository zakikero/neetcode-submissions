class Solution:
    def expand(self, s: str) -> List[str]:
        res = []
        variations = []

        i = 0
        while i < len(s):
            if s[i] == "{":
                options = []
                i+=1
                while s[i] != "}":
                    if s[i] != ",":
                        options.append(s[i])
                    i += 1

                options.sort()
                variations.append(options)
            else:
                variations.append([s[i]])
            i += 1


        def combinations(index, variations, s) -> List[str]:
            if index == len(variations) -1:
                return [s+c for c in variations[index]]
            
            comb = []
            for c in variations[index]:
                comb += combinations(index +1, variations, s+c)

            return comb
        return combinations(0,variations,"")
        
        

            
            