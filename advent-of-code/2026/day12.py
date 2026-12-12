from collections import deque
import heapq

InputLines = []
with open("advent-of-code/2026/inputs/day12.txt", "r") as data:
    for t in data:
        InputLines.append(t.strip())

RecursiveRooms = {}
MundaneRooms = {}
RoomSet = set()
Y = 0
for i in InputLines:
    Y += 1
    if i == "":
        RecursiveMode = False
        MundaneMode = False
        continue
    elif "Room" in i:
        CurrentRoom = i[6]
        RoomSet.add(CurrentRoom)
    elif "." in i or "#" in i:
        if not(MundaneMode):
            Y = 0
            MundaneMode = True
            MundaneRooms[CurrentRoom] = {}
        for X, c in enumerate(i):
            MundaneRooms[CurrentRoom][(X,Y)] = c
    else:
        if not(RecursiveMode):
            Y = 0
            RecursiveMode = True
            RecursiveRooms[CurrentRoom] = {}
        for X, c in enumerate(i):
            RecursiveRooms[CurrentRoom][(X,Y)] = c


MundaneBFSResults ={}

def MundaneBFS(Room):
    Endpoints = {(9,0):"N",(9,18):"S",(0,9):"E",(18,9):"W"}
    Results = {}

    for SP in Endpoints:
        ImperialCore = set()
        ImperialFrontier = deque()
        ImperialFrontier.append((SP,0))

        while ImperialFrontier:
            Loc, Distance = ImperialFrontier.pop()
            if Loc in ImperialCore:
                continue
            ImperialCore.add(Loc)
            if Loc in Endpoints and Distance > 0:
                Result = (Endpoints[Loc], Endpoints[SP])
                Results[Result] = Distance
            X,Y = Loc

            Directions = [(1,0),(-1,0),(0,1),(0,-1)]
            for DX, DY in Directions:
                NX,NY = X+DX,Y+DY
                if NX < 0 or NX > 18 or NY < 0 or NY > 18:
                    continue
                NewLoc = (NX,NY)
                if MundaneRooms[Room][NewLoc] == "#":
                    continue
                ImperialFrontier.append((NewLoc,Distance+1))
    
    return Results

for r in RoomSet:
    MundaneBFSResults[r] = MundaneBFS(r)
CurrentBFSResults = MundaneBFSResults.copy()

def RecusiveBFS(Room):
    Opposite = {"E": "W", "W": "E", "N": "S", "S": "N"}
    Endpoints = {(9,0,"N"),(9,18,"S"),(0,9,"E"),(18,9,"W")}
    Results = {}
    Directions = {"N": (0,-1), "S": (0,1), "W": (1,0), "E": (-1,0)}

    for SP in Endpoints:
        ImperialCore = set()
        ImperialFrontier = []
        ImperialFrontier.append((0,SP))
        StartDirection = SP[2]
        heapq.heapify(ImperialFrontier)

        while ImperialFrontier:
            Distance, Node = heapq.heappop(ImperialFrontier)
            if Node in ImperialCore:
                continue
            ImperialCore.add(Node)
            X,Y,Direction = Node
            Subroom = RecursiveRooms[Room][(X,Y)]

            for ND in ("N", "S", "E", "W"):
                if ND == Direction:
                    continue
                NewLine = (Direction, ND)
                if NewLine not in CurrentBFSResults[Subroom]:
                    continue
                NewDistance = CurrentBFSResults[Subroom][NewLine]
                if (X,Y,ND) in Endpoints and Distance > 0:
                    if StartDirection == ND:
                        continue
                    if (StartDirection, ND) not in Results:
                        Results[(StartDirection, ND)] = Distance + NewDistance
                    else:
                        NewValue = Distance + NewDistance
                        if NewValue < Results[(StartDirection, ND)]:
                            Results[(StartDirection, ND)] = NewValue
                OppositeDir = Opposite[ND]
                DX,DY = Directions[ND]
                NX,NY = X+DX,Y+DY
                if NX < 0 or NX > 18 or NY < 0 or NY > 18:
                    continue
                NewNode = (Distance+NewDistance+1,(NX,NY,OppositeDir))
                heapq.heappush(ImperialFrontier, NewNode)
    
    return Results


for u in range(8):
    NewBFSResults = {}
    for y in RoomSet:
        NewBFSResults[y] = RecusiveBFS(y)
    CurrentBFSResults = NewBFSResults.copy()

FinalResults = RecusiveBFS("T")
Part1Answer = FinalResults[("E","W")]
            
print(f"{Part1Answer = }")