class Solution:
    def robotSim(self, commands: List[int], obstacles: List[List[int]]) -> int:
        obs = set()
        for o in obstacles:
            obs.add(tuple(o))

        pos = [0,0]
        res = 0 

        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)] 
        moveIndex = 0

        for c in commands:
            if c == -2:
                moveIndex = (moveIndex - 1 + len(directions)) % len(directions)
            elif c == -1:
                moveIndex = (moveIndex + 1 + len(directions)) % len(directions)
            
            for i in range(c):
                if (pos[0]+directions[moveIndex][0], pos[1]+directions[moveIndex][1]) in obs:
                    continue
                
                pos[0] += directions[moveIndex][0]
                pos[1] += directions[moveIndex][1]

                res = max(res, pos[0]*pos[0] + pos[1]*pos[1])
        

        return res


