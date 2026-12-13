class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        bool_candey=[]
        for i in candies:
            temp_bool=True
            new_candies=i+extraCandies
            for j in candies:
                if j> new_candies:
                    temp_bool=False
                    break
            bool_candey.append(temp_bool)
        return bool_candey
            

        


                    



        