import math 
import Physics

def main():
    table = Physics.Table()
    file_index = 0  # Initialize file index

    x = Physics.phylib.PHYLIB_TABLE_WIDTH / 2.0 - math.sqrt(Physics.phylib.PHYLIB_BALL_DIAMETER**2 / 2.0)
    y = Physics.phylib.PHYLIB_TABLE_WIDTH / 2.0 - math.sqrt(Physics.phylib.PHYLIB_BALL_DIAMETER**2 / 2.0)
    pos = Physics.Coordinate(x, y)

    sb = Physics.StillBall(1, pos)
    table += sb 

    pos = Physics.Coordinate(Physics.phylib.PHYLIB_TABLE_WIDTH / 2.0, Physics.phylib.PHYLIB_TABLE_LENGTH - Physics.phylib.PHYLIB_TABLE_WIDTH / 2.0)
    vel = Physics.Coordinate(0.0, -1000.0) 
    acc = Physics.Coordinate(0.0, 180.0)

    rb = Physics.RollingBall(0, pos, vel, acc)
    table += rb

    # Write the initial state of the table to an SVG file
   # svg_content = table.svg()
    #file_name = "table-%d.svg" % file_index  # Using %d for integer substitution
    #with open(file_name, 'w') as file:
     #   file.write(svg_content)
    #file_index += 1
    file_index = 0
    while table is not None:
       
       # while table is not None: 
        #svg_content = table.svg()
        file_name = "table-%d.svg" % file_index 
        with open(file_name, 'w') as file:
            file.write(table.svg())
        file_index += 1
        table = table.segment()

if __name__ == "__main__":
    main()