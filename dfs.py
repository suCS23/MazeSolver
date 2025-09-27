from pyamaze import maze # type: ignore
import time

#  Parameters: 
#  - m : Maze object
#  - start : Starting cell (x, y)
#  - goal : Goal cell (x, y)
#
#  Returns:
#  - fwdPath : Dictionary of the path taken
#  - Execution time in seconds
#------------------------------------------
def generator(m, start, goal):
    
    s = time.perf_counter_ns()
    
    explored = [start]
    frontier = [start]
    
    dfsPath = {}
    
    # Explore cells until the goal is reached
    #------------------------------------------
    while len(frontier)>0:
        
        currCell = frontier.pop()
        
        if currCell == goal:
            break
        
        # Explore neighbors (East, South, North, West)
        #------------------------------------------
        for d in 'ESNW':
            if m.maze_map[currCell][d] == True:
                if d == 'E':
                    childCell=(currCell[0], currCell[1]+1)
                elif d == 'W':
                    childCell=(currCell[0], currCell[1]-1)
                elif d == 'N':
                    childCell=(currCell[0]-1, currCell[1])
                elif d == 'S':
                    childCell=(currCell[0]+1, currCell[1])
                
                # Skip already explored cells  
                if childCell in explored:
                    continue
                
                # Add new cell to frontier and record path
                explored.append(childCell)
                frontier.append(childCell)
                dfsPath[childCell] = currCell
    
    # Reconstruct forward path 
    #------------------------------------------
    fwdPath = {}
    cell = goal
    
    while cell != start:
        fwdPath[dfsPath[cell]] = cell
        cell = dfsPath[cell]   
    
    e = time.perf_counter_ns()    
    
    return fwdPath, (e-s)*10**-9

