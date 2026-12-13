class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:

        if n == 0:
            return True

        for x in range(len(flowerbed)):

            if (flowerbed[x] == 0
                and (x == 0 or flowerbed[x-1] == 0)
                and (x == len(flowerbed)-1 or flowerbed[x+1] == 0)):

                flowerbed[x] = 1
                n -= 1

                if n == 0:
                    return True

        return False

        