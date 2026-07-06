import sys

def convert(num,base):
    digits = "0123456789abcdef"
    if num == 0:
        return "0"
    res = []
    while num > 0:
        remainder = num % base
        res.append(digits[remainder])
        num = num // base

    return "".join(res[::-1])
def solve(nums, base):
    # 在这里写你的核心逻辑
    # 返回转换并排序后的字符串数组

    result = []
    for num in nums:
        result.append(convert(num,base))
    result.sort(key=lambda x:int(x,base), reverse=True)
    return result


def main():
    nums = list(map(int, sys.stdin.readline().strip().split(",")))
    base = int(sys.stdin.readline().strip())

    ans = solve(nums, base)

    print(" ".join(ans))


if __name__ == "__main__":
    main()