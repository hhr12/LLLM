import dgl
import networkx as nx
from match_return import return_data

real_seek = return_data()
onlylist = [i[0] for i in real_seek]


def check_false(listt):
    falsedata = []
    with open('data/False_data_Train.txt', 'r') as f:
        for line in f.readlines():
            line = line.strip()
            line = line.strip('\n').split(' ')
            line = list(map(int,line[:]))
            falsedata.append(line)
    n = 0
    for i in range(len(falsedata)):
        num = 0
        if len(falsedata[i]) != len(listt):
            pass
        else:
            for j in range(len(falsedata[i])):
                if falsedata[i][j] == listt[j]:
                    num += 1
        if num == len(listt):
            n = 1
            break
    return n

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
    return num_A*num_B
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
with open('data/False_data_Test.txt','r') as f:
    for line in f.readlines():
        line = line.strip()
        line = line.strip('\n').split(' ')
        line = list(map(int,line[:]))
        traindata.append(line)
traindata = traindata[0:13470]

u = []
v = []
seq_dir = []
seq_edge = []
for i in traindata:
    if len(i) < 3:
        i.append(0)
    make1 = i[:-11]
    make2 = i[11:]
    u.append(make1)
    v.append(make2)
N = []
for i in u:
    num = len(i)
    N.append(num)
G = dgl.graph([])
G.add_nodes(29)
count = 0

for i in range(13470):
    start = u[i]
    end = v[i]
    G.add_edges(start,end)
    dir,edge = Group(G,count)
    seq_dir.append(dir)
    seq_edge.append(edge)
    count += N[i]
nx.draw(G.to_networkx(),with_labels=True)

maxlist = []
maxnumlist = []
alllist = []
stoplist = []
valid = []
check_list = []

for i in range(len(seq_dir)):
    max_num = 0
    mm = 0
    check = check_false(seq_dir[i])
    check_list.append(check)
    maxlist.append(0)
    for j in range(len(onlylist)):
        for n in range(len(seq_dir[i])):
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
    valid.append(len(onlylist[maxlist[i]])-1)
    max_num = 0
x = 0
for i in range(13470):
    if alllist[i] == 0:
        alllist[i] = 1
    S = get_all_score(stoplist[i])
    if len(stoplist[i]) == 0:
        S = 1.0
    if check_list[i] == 1:
        S = 0.0
    print(i,S)
    if S > 0.5:
        x += 1
print("正常数目：",x)
print("准确率：",x/13470)