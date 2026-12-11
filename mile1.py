import json 
import sys
from itertools import permutations
filename=sys.argv[1]
with open(filename,'r') as file:
    data=json.load(file)
#print(data)
initial=data['InitialPosition']
dies=data['Dies']
velocity=data['StageVelocity']
#print(dies)
centre=[]
def anglefind(initial,)
for i in range (len(dies)):
    sumx=0
    sumy=0
    for j in range(4):
        sumx+= dies[i]["Corners"][j][0]  
        sumy+= dies[i]["Corners"][j][1]
    centre.append((sumx/4,sumy/4))  
mindist=float('inf')
best=()

for p in permutations(centre):
    i=initial
    dist=0
    for val in p:
        dist+=((i[0]-val[0])**2 + (i[1]-val[1])**2)**0.5
        i=val
    if mindist>dist:
        mindist=dist
        best=p

ans=(tuple(initial),)+best
time=(mindist/velocity)
result={"Total Time":time , "Path":ans}
print(result)
with open('Output.json','w') as file :
    json.dump(result,file)