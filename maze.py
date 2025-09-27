from pyamaze import maze, agent, COLOR, textLabel # type: ignore
import dfs, bfs, astar, time
  
#Menu to show the types of algorithms we will deal with  
print('''|===================================|
|            Maze solver            |
|===================================|
|                                   |
|> Available algorithms :           |
| ------------------------          |
|  1. DFS  (Red)                    |
|  2. BFS  (Green)                  |
|  3. A*   (Blue)                   |
|  ------------------------         |
|                                   |''')

print('''|> Do not forget to close the maze  | 
|  to execute again                 |''')

time.sleep(2)

#  Creates a maze object with a goal point 
# at row 1 column 20, set thr loop to 100%
# for better calculation
#------------------------------------------
m = maze(20,20) 
m.CreateMaze(y = 20, loopPercent = 100) 

#  Creates an agent for each algorithm with 
# diffirent colors
#------------------------------------------
a_dfs = agent(m, x = 20, y = 1, shape = 'arrow',footprints = True, color = COLOR.red)
a_bfs = agent(m, x = 20, y = 1, shape = 'arrow',footprints = True, color = COLOR.green)
a_Astar = agent(m, x = 20, y = 1, shape = 'arrow',footprints = True, color = COLOR.blue)

#  Hold the returned variables from the methods;
# the pathing made by each algorithm, and the time 
# took to find the path for each
#------------------------------------------
p_dfs, t_dfs =  dfs.generator(m, a_dfs.position, m._goal)
p_bfs, t_bfs =  bfs.generator(m, a_bfs.position, m._goal)
p_Astar, t_Astar =  astar.generator(m, a_Astar.position, m._goal)

#  Simulates the path for each algorithm
#------------------------------------------
m.tracePath({a_dfs:p_dfs}, delay = 10)
m.tracePath({a_bfs:p_bfs}, delay = 10)
m.tracePath({a_Astar:p_Astar}, delay = 10)
m.run()

#  Prints out the time taken for each 
# algorithm
#------------------------------------------
print(f'''|                                   |
|> Time taken for each algorithm :  |
| ------------------------          |
|  1. DFS  {t_dfs:.5f} s                |
|  2. BFS  {t_bfs:.5f} s                |
|  3. A*   {t_Astar:.5f} s                |''')
    
print('''|===================================|
|               Exit                |
|===================================|''')