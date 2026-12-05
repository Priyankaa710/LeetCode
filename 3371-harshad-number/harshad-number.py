class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        temp =x
        sum_digit=0

        while temp>0:
            digit= temp % 10
            sum_digit += digit
            temp= temp//10

       

        if x % sum_digit== 0:
            return sum_digit
        return -1