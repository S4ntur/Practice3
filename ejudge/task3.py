nums = {
    "ONE": 1, "TWO": 2, "THR": 3, "FOU": 4, "FIV": 5, "SIX": 6, "SEV": 7, "EIG": 8, "NIN": 9, "ZER": 0
}

def calc(s):
    if "+" in s: op = "+"
    elif "-" in s: op = "-"
    else: op = "*"
    first, second = s.split(op)
    
    def conv(word):
        num = ""
        for i in range(0, len(word), 3):
            x = word[i:i+3]
            num += str(nums[x])
        return int(num)
    num1 = conv(first)
    num2 = conv(second)
    if op == "+": res = num1 + num2
    elif op == "-": res = num1 - num2
    else: res = num1 * num2

    reverse = {val: key for key, val in nums.items()}

    ress = ""
    for num in str(res):
        ress += reverse[int(num)]

    return ress
s = input()
print(calc(s))

