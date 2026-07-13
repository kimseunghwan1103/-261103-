import random
import sys
import time #내장 함수 부르기

used = [0]
userused = [0]
aihigh = 8
ailow = 2
fakechoose = 0
notused = [1, 2, 3, 4, 5, 6, 7, 8, 9]
cheat = 0
userchoose = -1
choosing = 0
singleis = 0
user = 0
ai = 0
rounds = 1 #변수 및 리스트 선언

def finish(): # 9라운드 이후 최종 판정
    print()
    print('9 라운드까지 모두 완료하였습니다. 컴퓨터와 유저님의 점수를 비교하겠습니다. ')
    time.sleep(3)
    if user > ai:
        print(f'{ai}:{user}, 유저님의 승리입니다. 축하드립니다.')
    elif user < ai:
        print(f'{ai}:{user}, 컴퓨터의 승리입니다.')
    else:
        print(f'{ai}:{user}, 동점입니다.')
    print(f'컴퓨터의 선택: {used[1:]}') #컴퓨터와 유저가 낸 수들을 순서대로 나열함
    print(f'유저님의 선택: {userused[1:]}')

def starts():
    global singleis
    singleis = random.randint(1,2) #유저 선인지 컴퓨터 선인지 결정, 이후 9개의 함수(=9라운드)를 번갈아 실행하며 진행
    print()
    if singleis == 1:
        singleis = 'ai'
        print('1 라운드는 컴퓨터 먼저 시작합니다.')
        for i in range (1,5,1):
            aichoose()
            user_choose()
        aichoose()
    else:
        singleis = 'user'
        print('1 라운드는 유저님 먼저 시작합니다.')
        for ii in range (1,5,1):
            user_choose()
            aichoose()
        user_choose()

def scan_user():
    global userchoose
    while (type(userchoose) != int) or (userchoose > 9 or userchoose <= 0 or userchoose in userused): # 정수 형태, 1~9 사이, 폐기 여부 확인
        if type(userchoose) != int:
            userchoose = input('문자가 아닌 1~9 중 폐기되지 아니한 자연수를 입력해주세요: ')
        else:
            userchoose = input('1~9 중 폐기되지 아니한 자연수를 골라야 합니다. 다시 입력해주세요: ')
        if userchoose.isdigit():
            userchoose = int(userchoose)
        else:
            userchoose = 'string'

def decidescore():
    global user, ai, userchoose, choosing, rounds
    print('유저님과 컴퓨터의 수를 확인 및 비교 중 입니다...')
    time.sleep(random.randint(3,5))
    if (userchoose == 1 and choosing == 9) or (userchoose > choosing and not (userchoose == 9 and choosing == 1)): #유저 수가 컴퓨터 수보다 크거나 유저가 9이고 컴퓨터가 1, 컴퓨터가 1이고 유저가 9가 아닐 때
        print('유저님의 승리입니다. 유저님께서 승점 1점을 획득합니다.')
        user = user + 1
    elif (userchoose == 9 and choosing == 1) or (userchoose < choosing and not (userchoose == 1 and choosing == 9)):#유저 수가 컴퓨터 수보다 작거나 유저가 1이고 컴퓨터가 9, 혹은 컴퓨터가 9이고 유저가 1아 아닐 때
        print('컴퓨터의 승리입니다. 컴퓨터가 승점 1점을 획득합니다.')
        ai = ai + 1
    else:
        print('동점입니다. 유저님과 컴퓨터 둘 다 승점 변화가 없습니다.')
    time.sleep(1)
    print('이번 라운드에 사용한 수를 폐기합니다. 폐기된 수는 더이상 사용하실 수 없습니다.')
    rounds = rounds + 1
    time.sleep(1)
    userused.append(userchoose)
    used.append(choosing) #사용한 수를 리스트에 넣어 폐기된 수를 모아둠
    pre_reset() #불계승 판독

def aichoose():
    global user, ai, userchoose, choosing, rounds, fakechoose, ailow, used
    print()
    print(f'---{rounds}라운드 시작---')
    time.sleep(1)
    print('컴퓨터가 수를 먼저 고릅니다.')
    time.sleep(2)
    choosing = 0
    while choosing in used: #이미 사용한 자연수가 리스트에 있기에 리스트에 있는 수가 아닐 때까지 반복
        fakechoose = random.randint(1,12) #1~9의 자연수 중 하나 고르기
        fakechoose = int(fakechoose)
        if fakechoose == 10:
            choosing = 1
        elif fakechoose == 11 or fakechoose == 12:
            choosing = ailow
        else:
            choosing = fakechoose
        choosing = int(choosing)
    userchoose = 0
    if cheat == 1:
        print(choosing)
    if choosing%2 == 0:
        resulta = [item for item in notused if item not in userused]
        print(f'아직 폐기되지 않은 수: {resulta}')
        time.sleep(1)
        userchoose = int(input(f'짝수를 선택하였습니다. 1~9 중 폐기되지 아니한 자연수 하나를 선택해주세요.'))
    else:
        resulta = [item for item in notused if item not in userused]
        print(f'아직 폐기되지 않은 수: {resulta}')
        time.sleep(1)
        userchoose = int(input(f'홀수를 선택하였습니다. 1~9 중 폐기되지 아니한 자연수 하나를 선택해주세요.'))
    scan_user()
    decidescore()

def user_choose():
    global user, ai, userchoose, choosing, rounds, fakechoose, aihigh
    print()
    print(f'---{rounds}라운드 시작---')
    time.sleep(1)
    print('유저님부터 먼저 수를 고릅니다.')
    time.sleep(1)
    userchoose = 0
    result = [item for item in notused if item not in userused]
    print(f'아직 폐기되지 않은 수: {result}')
    time.sleep(1)
    userchoose = int(input('1~9 중 자연수를 하나 선택하세요. 폐기된 수는 사용하실 수 없습니다.'))
    scan_user()
    print('컴퓨터가 수를 선택하는 중입니다...')
    choosing = 0
    time.sleep(2)
    while choosing in used:
        fakechoose = random.randint(1,12)
        fakechoose = int(fakechoose)
        if fakechoose == 10 or fakechoose == 12:
            choosing = 9
        elif fakechoose == 11:
            choosing = aihigh
        else:
            choosing = fakechoose
        choosing = int(choosing)
    if cheat == 1:
        print(choosing)
    if choosing%2 == 0:
        print('컴퓨터가 짝수를 선택하였습니다.')
    else:
        print('컴퓨터가 홀수를 선택하였습니다.')
    time.sleep(1)
    decidescore()

def pre_reset(): #9라운드로서 5점을 얻는 순간 불계승
    global user, ai, rounds
    if rounds < 9:
        if user > 4:
            print(f'현 점수 {ai}:{user}로 유저님이 먼저 5점을 달성하여 유저님의 불계승으로 판정합니다. 축하드립니다.')
            sys.exit()
        elif ai > 4:
            print(f'현 점수 {ai}:{user}로 컴퓨터가 먼저 5점을 달성하여 컴퓨터의 불계승으로 판정합니다.')
            sys.exit()

print('1~9까지 중 하나를 고르세요. \n큰 수가 작은 수를 이깁니다. 예외적으로 1은 9를 이깁니다.')
time.sleep(1)
print('---구룡투(九龍鬪) 경기 시작---')
time.sleep(1)
weew = input('시작을 원하시면 Enter키를 눌러주세요')
if weew == "cheating":
    cheat = 1
    print('cheat모드를 활성화합니다.')
starts()
finish()
