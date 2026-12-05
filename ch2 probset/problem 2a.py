import random

def get_astronauts():
    pskill = []

    for _ in range(18300):
        skill = random.random() * 100
        pskill.append(skill)

    pskill.sort()
    psa = pskill[-11:]

    return psa

def ex_skill():
    psum = 0
    for _ in range(1000):
        psa = get_astronauts()
        psum += sum(psa)/11

    print(psum/1000)

ex_skill()