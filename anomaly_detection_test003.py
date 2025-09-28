import dgl
import networkx as nx
from match_return import return_data

real_seek = return_data()
onlylist = real_seek

def get_edge_score(n,m):
    score = []
    with open('data_edge/pred.txt','r') as f:
        for line in f.readlines():
            line = line.strip()
            line = line.strip('\n').split(' ')
            line = list(map(float,line[:]))
            score.append(line)
    scorenum = score[n][m]
    return scorenum
def get_all_score(remain_list):
    all_score = []
    for i in range(len(remain_list)):
        score_edge = get_edge_score(remain_list[i][0],remain_list[i][1])
        all_score.append(score_edge)
    num_A = 0
    num_B = 1
    for k in range(len(all_score)):
        num_A += all_score[k]
        num_B *= all_score[k]
    return num_A*(num_B**25)
def Group(G,n):
    a = G.edges(form="all")[0][n:].tolist()
    b = G.edges(form="all")[1][n:].tolist()
    c = list(zip(a,b))
    d = G.edges(form="all")[2][n:].tolist()
    e = []
    for i in d:
        i -= n
        e.append(i)
    return c,e

traindata = []
with open('data/True_data_Test.txt','r') as f:
    for line in f.readlines():
        line = line.strip()
        line = line.strip('\n').split(' ')
        line = list(map(int,line[:]))
        traindata.append(line)
traindata = traindata[0:111747]


u = []
v = []
seq_dir = []
seq_edge = []
# check_list = []
for i in traindata:
    # check = check_false(i)
    # check_list.append(check)
    if len(i) < 3:
        i.append(0)
    make1 = i[:-11]
    make2 = i[11:]
    u.append(make1)
    v.append(make2)
N = []

for i in range(len(u)):
    numm = list(zip(u[i],v[i]))
    seq_dir.append(numm)

maxlist = []
maxnumlist = []
alllist = []
stoplist = []

for i in range(len(seq_dir)):
    max_num = 0
    mm = 0
    maxlist.append(0)
    for j in range(len(onlylist)):
        if len(seq_dir[i]) == 0:
            mm = -1
            max_num = 0
            for x in range(len(traindata[i])):
                nummm = traindata[i][x]
                seq_dir[i].append((nummm, 0))
            break
        else:
            s = min(len(onlylist[j]),len(seq_dir[i]))
            for n in range(s):
                if seq_dir[i][n] != onlylist[j][n]:
                    mm = 0
                    if max_num != -1 and n > max_num:
                        max_num = n
                        maxlist[i] = j
                    break
                else:
                    mm = 1
            if mm == 1:
                max_num = -1

    maxnumlist.append(max_num)
    alllist.append(len(seq_dir[i])-1)
    if max_num == -1:
        stoplist.append([])
    else:
        stoplist.append(seq_dir[i][max_num:])
    max_num = 0
# print("stoplist",stoplist)
# print("max_num",max_num)
x = 0
for i in range(111747):
    if alllist[i] == 0:
        alllist[i] = 1
    S = get_all_score(stoplist[i])
    if len(stoplist[i]) == 0:
        S = 1.0
    # if check_list[i] == 1:
    #     S = 0.0
    print(i,S)
    if S > 0.99:
        x += 1
print("正常数目：",x)
print("准确率：",111747-x)