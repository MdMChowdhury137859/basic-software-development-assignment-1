import math

def idw(grid):
    rows = len(grid)
    cols = len(grid[0])
    p = 2
    new_grid = []

    for r in range(rows): # this loops through each row of the grid.
        new_row = []
        for c in range(cols):
            if grid[r][c] is not None:
                new_row.append(grid[r][c])  # If the cell is known, we keep its value.and rcent value added to the end of the new_row .
            else:
                top = 0.0
                bottom = 0.0

                # Find the weighted average of all known cells.
                for kr in range(rows):
                    for kc in range(cols):
                        if grid[kr][kc] is not None:
                            # Calculate the distance between the known cell and the unknown cell.
                            dx = r - kr
                            dy = c - kc
                            distance = (dx**2 + dy**2)**0.5
                            weight = 1 / (distance**p)
                            top = top + (weight * grid[kr][kc])
                            bottom = bottom + weight

                estimated_value = top / bottom # Calculate the estimated value for the unknown cell using the weighted average formula.
                new_row.append(estimated_value) # Append the estimated value to the new row.

        new_grid.append(new_row) # Append the new row to the new grid.

    return new_grid   # Return the new grid with estimated values for unknown cells.

#An example input is as follows:
example_input = [ 
[1.0, None, 3.0], 
[None, None, 2.0], 
[4.0, 5.0, None] 
]

answer = idw(example_input)

for row in answer:
    print(row)
        