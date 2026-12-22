class Solution:
    def orderOfLargestPlusSign(self, n: int, mines: list[list[int]]) -> int:

        grid=[[1]*n for _ in range(n)]
        for rr,cc in mines:
            grid[rr][cc]=0
       
        dp_left=[[-1]*n for _ in range(n)]

        def left_solve(r,c):

            
            result=0
            if r>=n or r<0 or c>=n or c<0:
                return 0

            if dp_left[r][c]!=-1:
                return dp_left[r][c]

            if grid[r][c]==0:
                dp_left[r][c]=0
                return 0

            else:
                result=1+left_solve(r,c-1)

            dp_left[r][c]=result
            return result

        dp_right=[[-1]*n for _ in range(n)]

        def right_solve(r,c):
            result=0
            if r>=n or r<0 or c>=n or c<0:
                return 0

            if dp_right[r][c]!=-1:
                return dp_right[r][c]

            if grid[r][c]==0:
                dp_right[r][c]=0
                return 0

            else:
                result=1+right_solve(r,c+1)

            dp_right[r][c]=result
            return result

        dp_down=[[-1]*n for _ in range(n)]

        def down_solve(r,c):
            result=0
            if r>=n or r<0 or c>=n or c<0:
                return 0

            if dp_down[r][c]!=-1:
                return dp_down[r][c]

            if grid[r][c]==0:
                dp_down[r][c]=0
                return 0

            else:
                result=1+down_solve(r+1,c)

            dp_down[r][c]=result
            return result

        dp_up=[[-1]*n for _ in range(n)]

        def up_solve(r,c):
            result=0
            if r>=n or r<0 or c>=n or c<0:
                return 0

            if dp_up[r][c]!=-1:
                return dp_up[r][c]

            if grid[r][c]==0:
                dp_up[r][c]=0
                return 0

            else:
                result=1+up_solve(r-1,c)

            dp_up[r][c]=result
            return result
                

        res=float('-inf')

        for i in range(n):
            for j in range(n):

                left=left_solve(i,j)
                right=right_solve(i,j)
                down=down_solve(i,j)
                up=up_solve(i,j)

                res=max(res,min(left,right,down,up))

        return res