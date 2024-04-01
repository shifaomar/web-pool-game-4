import math 
import Physics

def main():
    table = Physics.Table()
    #pos = Physics.Coordinate()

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

   
    print(table)

    
    while table:
        table = table.segment()  
        print(table)

if __name__ == "__main__":
    main()


