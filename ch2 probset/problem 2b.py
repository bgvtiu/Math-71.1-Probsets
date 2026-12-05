import random

def get_astronauts(l):
    pskill = []
    mskill = []

    for i in range(18300):
        skill = random.random() * 100
        luck = random.random() * 100

        pskill.append((skill, i))
        mskill.append(((1-l)*skill + l*luck, i))

    pskill.sort(), mskill.sort()

    psa = pskill[-11:]
    msa = mskill[-11:]

    return psa, msa

def both(l):
    percent = 0
    for _ in range(1000):
        psa, msa = get_astronauts(l)
        ctr = 0

        for x in range(11):
            for y in range(11):
                if psa[x][1] == msa[y][1]:
                    ctr += 1
                    break

        percent += ctr / 11

    print(percent/10) #already divided by 1000 then multiplied by 100

both(0.05)
both(0.01)