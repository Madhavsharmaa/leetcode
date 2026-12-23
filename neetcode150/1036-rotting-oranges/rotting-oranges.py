from collections import deque
from copy import deepcopy

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows=len(grid)
        cols=len(grid[0])
        grid_copy=deepcopy(grid)

        q=deque()
        cnt_fresh=0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j]==2:
                    q.append((i,j))
                elif grid[i][j]==1:
                    cnt_fresh+=1

        mins=0
        while q and cnt_fresh>0:
            mins+=1
            rotten_count=len(q)
            for _ in range(rotten_count):
                i,j=q.popleft()
                for dx,dy in ((-1,0), (0,1), (1,0), (0,-1)):
                    new_i=dx+i
                    new_j=dy+j

                    if new_i<0 or new_j<0 or new_i==rows or new_j==cols:
                        continue    
                    if grid_copy[new_i][new_j]==0 or grid_copy[new_i][new_j]==2:
                        continue
                    
                    grid_copy[new_i][new_j]=2
                    cnt_fresh-=1
                    q.append((new_i, new_j))

        if cnt_fresh>0:
            return -1
        
        return mins 