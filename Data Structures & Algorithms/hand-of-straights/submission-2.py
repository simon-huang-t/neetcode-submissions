class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        hand.sort()
        counter = Counter(hand)
        for i, num in enumerate(hand):
            if counter[num] == 0:
                continue
            for j in range(groupSize):
                if counter[num + j] == 0:
                    return False
                counter[num + j] -= 1
        return True

        