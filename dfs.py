from pyamaze import maze # type: ignore
import time

def generator(m, start, goal):
    
    s = time.perf_counter_ns()
    
    explored = [start]
    frontier = [start]
    
    dfsPath = {}
    
    while len(frontier)>0:
        
        currCell=frontier.pop()
        
        if currCell == goal:
            break
        for d in 'ESNW':
            if m.maze_map[currCell][d] == True:
                if d == 'E':
                    childCell=(currCell[0], currCell[1]+1)
                elif d == 'W':
                    childCell=(currCell[0], currCell[1]-1)
                elif d == 'S':
                    childCell=(currCell[0]+1, currCell[1])
                elif d == 'N':
                    childCell=(currCell[0]-1, currCell[1])
                    
                if childCell in explored:
                    continue
                
                explored.append(childCell)
                frontier.append(childCell)
                dfsPath[childCell] = currCell
    
    fwdPath = {}
    cell = goal
    
    while cell != start:
        fwdPath[dfsPath[cell]] = cell
        cell = dfsPath[cell]   
    
    e = time.perf_counter_ns()    
    
    return fwdPath, (e-s)*10**-9

