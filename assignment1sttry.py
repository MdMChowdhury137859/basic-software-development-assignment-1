import math

def idw(grid):
    rows = len(grid)
    cols = len(grid[0])
    p = 2
    new_grid = []

    for r in range(rows):
        new_row = []
        for c in range(cols):
            if grid[r][c] is not None:
                new_row.append(grid[r][c])
            else:
                top = 0.0
                bottom = 0.0

                # Find the weighted average of all known cells.
                for kr in range(rows):
                    for kc in range(cols):
                        if grid[kr][kc] is not None:
                            dx = r - kr
                            dy = c - kc
                            distance = (dx**2 + dy**2)**0.5
                            weight = 1 / (distance**p)
                            top = top + (weight * grid[kr][kc])
                            bottom = bottom + weight

                estimated_value = top / bottom
                new_row.append(estimated_value)

        new_grid.append(new_row)

    return new_grid   

#An example input is as follows:
example_input = [ 
[1.0, None, 3.0], 
[None, None, 2.0], 
[4.0, 5.0, None] 
]

answer = idw(example_input)

for row in answer:
    print(row)
        