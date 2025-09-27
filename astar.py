from pyamaze import maze # type: ignore
from queue import PriorityQueue
import time

#  Calculates the estimated cost between
# two cells based on grid distance
#------------------------------------------
def h(cell1,cell2):
    x1,y1=cell1
    x2,y2=cell2

    return abs(x1-x2) + abs(y1-y2)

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
    
    g_score = {cell:float('inf') for cell in m.grid}
    g_score[start] = 0
    f_score = {cell:float('inf') for cell in m.grid}
    f_score[start] = h(start,(1,1))

    open = PriorityQueue()
    open.put((h(start,(1,1)),h(start,(1,1)),start))
    aPath={}
    
    # Explore cells until the goal is reached
    #------------------------------------------
    while not open.empty():
        
        currCell=open.get()[2]
        
        if currCell == goal:
            break
        
        # Explore neighbors (East, South, North, West)
        #------------------------------------------
        for d in 'ESNW':
            if m.maze_map[currCell][d]==True:
                if d=='E':
                    childCell=(currCell[0],currCell[1]+1)
                if d=='W':
                    childCell=(currCell[0],currCell[1]-1)
                if d=='N':
                    childCell=(currCell[0]-1,currCell[1])
                if d=='S':
                    childCell=(currCell[0]+1,currCell[1])

                # Compute temporary scores
                temp_g_score = g_score[currCell]+1
                temp_f_score = temp_g_score + h(childCell,goal)
                
                # Update path if better score is found
                if temp_f_score < f_score[childCell]:
                    g_score[childCell]= temp_g_score
                    f_score[childCell]= temp_f_score
                    open.put((temp_f_score,h(childCell,goal),childCell))
                    aPath[childCell]=currCell
     
    # Reconstruct forward path 
    #------------------------------------------               
    fwdPath={}
    cell = goal
    
    while cell!=start:
        fwdPath[aPath[cell]]=cell
        cell=aPath[cell]
    
    e = time.perf_counter_ns()
     
    return fwdPath, (e-s)*10**-9