import random

def get_astronauts(l):
    mskill = []

    for _ in range(18300):
        skill = random.random() * 100
        luck = random.random() * 100

        mskill.append(((1-l)*skill + l*luck, skill))

    mskill.sort()
    msa = mskill[-11:]

    return msa

def ex_skill(l):
    msum = 0
    for _ in range(1000):
        msa = get_astronauts(l)
        for i in range(11):
            msum += msa[i][1]

    print(msum/11000)

ex_skill(0.05)
ex_skill(0.01)