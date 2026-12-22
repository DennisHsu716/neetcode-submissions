class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        count = Counter(hand)

        for i in sorted(hand):
            if count[i] == 0:
                continue 
            
            for card in range(groupSize):
                cur = card + i 
                if count[cur] == 0:
                    return False 
                
                count[cur] -= 1
        return True 