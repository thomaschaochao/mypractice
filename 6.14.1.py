import sys


def solve(s: str) -> str:
    # 在这里写你的处理逻辑
    # 返回最终结果字符串
    digits = []
    character = []
    result = []
    i = 0
    for ch in s:
        if ch.isdigit():
            digits.append(ch)
        else:
            character.append(ch)
    if len(digits) == 0 or len(character) == 0:
        return s
    else:
        while i < len(digits) and i < len(character):
            num = int(digits[i])
            result.append(digits[i])
            result.append(character[i] * num)
            i += 1
        if i < len(digits):
            result.extend(digits[i:])
        if i < len(character):
            result.extend(character[i:])


    return "".join(result)


def main():
    s = sys.stdin.readline().strip()

    ans = solve(s)

    print(ans)


if __name__ == "__main__":
    main()