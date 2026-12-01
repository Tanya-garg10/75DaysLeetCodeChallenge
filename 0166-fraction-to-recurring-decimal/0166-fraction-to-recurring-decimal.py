class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"

        sign = "-" if (numerator < 0) != (denominator < 0) else ""
        num, den = abs(numerator), abs(denominator)

        integer, rem = divmod(num, den)
        if rem == 0:
            return sign + str(integer)

        digits = []
        seen = {}
        while rem:
            if rem in seen:
                i = seen[rem]
                return (sign + str(integer) + "." +
                        "".join(digits[:i]) + "(" + "".join(digits[i:]) + ")")
            seen[rem] = len(digits)
            rem *= 10
            digits.append(str(rem // den))
            rem %= den

        return sign + str(integer) + "." + "".join(digits)