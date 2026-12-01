class unique:
    def __init__(self,number,count):
        self.count = count
        self.number = number
    def increment(self):
        self.count += 1
        
with open("input.txt") as f:
    lines = f.read().splitlines()
    
lines.sort()

uniqueNum = 0
uniqueIndex = -1
uniqueIdxCounts = []
uniques = []


for i in range(len(lines)):
    if lines[i] != uniqueNum:
        uniqueNum = lines[i]
        uniqueIndex += 1
        uniques.append(unique(uniqueNum,0))
        uniqueIdxCounts.append(0)
        print(f"appended new number {lines[i]} uniqueidx {uniqueIndex}")
    
    print(uniqueIndex)
    uniqueIdxCounts[uniqueIndex] += 1
    
    uniques[uniqueIndex].increment()
    

biggestIdxCounts = sorted(uniques,key = lambda x: x.count, reverse=True )[0:3] # swap reverse = True for reverse = False for part 2 solution

print(int(biggestIdxCounts[0].number) * int(biggestIdxCounts[1].number) * int(biggestIdxCounts[2].number))


