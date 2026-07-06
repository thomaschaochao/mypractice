import sys

res = [0, 0, 0, 0, 0, 0, 0]


def checkIp(ip):
    if 1 <= ip[0] < 127:
        res[0] += 1
    elif 128 <= ip[0] <= 191:
        res[1] += 1
    elif 192 <= ip[0] <= 223:
        res[2] += 1
    elif 224 <= ip[0] <= 239:
        res[3] += 1
    elif 240 <= ip[0] <= 255:
        res[4] += 1


def checkPrimaryIp(ip):
    if (ip[0] == 10) or (ip[0] == 172 and 16 <= ip[1] <= 31) or (ip[0] == 192 and ip[1] == 168):
        res[6] += 1


def checkMsk(msk):
    wholeMsk = (msk[0] << 24) + (msk[1] << 16) + (msk[2] << 8) + msk[3]
    binMsk = bin(wholeMsk)[2:]
    flag = '1'
    if (binMsk.find('0') == -1) or (binMsk.find('1') == -1):
        return False
    for pos in binMsk:
        if pos == '0' and flag == '1':
            flag = '0'
        elif pos == '1' and flag == '0':
            return False
    return True


def judge(line):
    ip, msk = line.strip().split('~')
    ip = [int(x) for x in filter(None, ip.split('.'))]
    msk = [int(x) for x in filter(None, msk.split('.'))]

    if len(ip) != 4 or len(msk) != 4:
        res[5] += 1
        return

    if ip[0] == 0 or ip[0] == 127:
        return

    if checkMsk(msk):
        checkIp(ip)
        checkPrimaryIp(ip)
        return
    res[5] += 1
    return


for line in sys.stdin:
    judge(line)

res2 = [str(x) for x in res]
print(" ".join(res2))
