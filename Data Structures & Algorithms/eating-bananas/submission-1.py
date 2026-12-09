class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min=1
        largest=max(piles)
        while min<largest:
            middle=(min+largest)//2
            rate=self.calculateRate(middle,piles)
            if rate<=h:
                largest=middle
            else:
                min=middle+1
        return min
    def calculateRate(self,middle: int, piles: List[int]) -> int:
        total=0
        for num in piles:
            total+=(num + middle - 1)//middle
        return total
