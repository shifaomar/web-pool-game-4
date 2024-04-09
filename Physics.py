import phylib;
import os;
import sqlite3;

################################################################################
# import constants from phylib to global varaibles
BALL_RADIUS   = phylib.PHYLIB_BALL_RADIUS;
BALL_DIAMETER = phylib.PHYLIB_BALL_DIAMETER
HOLE_RADIUS = phylib.PHYLIB_HOLE_RADIUS
TABLE_LENGTH = phylib.PHYLIB_TABLE_LENGTH
TABLE_WIDTH = phylib.PHYLIB_TABLE_WIDTH
SIM_RATE = phylib.PHYLIB_SIM_RATE 				  
VEL_EPSILON = phylib.PHYLIB_VEL_EPSILON				  
DRAG = phylib.PHYLIB_DRAG 						 
MAX_TIME = phylib.PHYLIB_MAX_TIME 					   
MAX_OBJECTS = phylib.PHYLIB_MAX_OBJECTS 
FRAME_INTERVAL = 0.01 #FRAME_RATE

HEADER = """<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"
"http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
<svg width="700" height="1375" viewBox="-25 -25 1400 2750"
xmlns="http://www.w3.org/2000/svg"
xmlns:xlink="http://www.w3.org/1999/xlink">
<rect width="1350" height="2700" x="0" y="0" fill="#C0D0C0" />""";
FOOTER = """</svg>\n""";

# add more here

################################################################################
# the standard colours of pool balls
# if you are curious check this out:  
# https://billiards.colostate.edu/faq/ball/colors/

BALL_COLOURS = [ 
    "WHITE",
    "YELLOW",
    "BLUE",
    "RED",
    "PURPLE",
    "ORANGE",
    "GREEN",
    "BROWN",
    "BLACK",
    "LIGHTYELLOW",
    "LIGHTBLUE",
    "PINK",             # no LIGHTRED
    "MEDIUMPURPLE",     # no LIGHTPURPLE
    "LIGHTSALMON",      # no LIGHTORANGE
    "LIGHTGREEN",
    "SANDYBROWN",       # no LIGHTBROWN 
    ];

################################################################################
class Coordinate( phylib.phylib_coord ):
    """
    This creates a Coordinate subclass, that adds nothing new, but looks
    more like a nice Python class.
    """
    pass;


################################################################################
class StillBall( phylib.phylib_object ):
    """
    Python StillBall class.
    """

    def __init__( self, number, pos ):
        """
        Constructor function. Requires ball number and position (x,y) as
        arguments.
        """

        # this creates a generic phylib_object
        phylib.phylib_object.__init__( self, 
                                       phylib.PHYLIB_STILL_BALL, 
                                       number, 
                                       pos, None, None, 
                                       0.0, 0.0 );
      
        # this converts the phylib_object into a StillBall class
        self.__class__ = StillBall;
        


    # add an svg method here
    def svg(self):
        color = BALL_COLOURS[self.obj.still_ball.number % len(BALL_COLOURS)]  
         
        if self.obj.still_ball.number == 0: 
            return '''<circle cx="%d" cy="%d" r="%d" fill="%s" id="cueBall" />\n''' % (
            self.obj.still_ball.pos.x, self.obj.still_ball.pos.y, phylib.PHYLIB_BALL_RADIUS, color)
        else:
            return ''' <circle cx="%d" cy="%d" r="%d" fill="%s" />\n''' % (self.obj.still_ball.pos.x, self.obj.still_ball.pos.y, phylib.PHYLIB_BALL_RADIUS, color)

class RollingBall( phylib.phylib_object):

    def __init__(self, number, pos, vel, acc):

        phylib.phylib_object.__init__(self, phylib.PHYLIB_ROLLING_BALL, number, pos, vel, acc, 0.0, 0.0)

        self.__class__ = RollingBall

    def svg(self):
        color = BALL_COLOURS[self.obj.rolling_ball.number % len(BALL_COLOURS)]
        if self.obj.rolling_ball.number == 0:  
            return ''' <circle cx="%d" cy="%d" r="%d" fill="%s" id="cueBall"/>\n''' % (self.obj.rolling_ball.pos.x, self.obj.rolling_ball.pos.y, phylib.PHYLIB_BALL_RADIUS, color)
        else:
            return ''' <circle cx="%d" cy="%d" r="%d" fill="%s" />\n''' % (self.obj.rolling_ball.pos.x, self.obj.rolling_ball.pos.y, phylib.PHYLIB_BALL_RADIUS, color)

class Hole(phylib.phylib_object):
    def __init__(self, pos):
        phylib.phylib_object.__init__( self, phylib.PHYLIB_HOLE, None, pos, None, None, 0.0, 0.0)
        self.__class__ = Hole
    
    def svg(self):
        return ''' <circle cx="%d" cy="%d" r="%d" fill="black" />\n''' % (self.obj.hole.pos.x, self.obj.hole.pos.y, phylib.PHYLIB_HOLE_RADIUS)

class HCushion(phylib.phylib_object):
    def __init__(self, y):
        phylib.phylib_object.__init__(self, phylib.PHYLIB_HCUSHION, 0.0, None, None, None, None, y)   #0.0 before y (try if anything goes wrong ig)
        self.__class__ = HCushion
        

    def svg(self):
        if self.obj.hcushion.y == 0.0:
            y = -25 
        else:
            y = 2700
        return ''' <rect width="1400" height="25" x="-25" y="%d" fill="darkgreen" />\n''' % y

class VCushion(phylib.phylib_object):
    def __init__(self, x):
        phylib.phylib_object.__init__(self, phylib.PHYLIB_HCUSHION, 0.0, None, None, None, x, None)
        self.__class__ = VCushion

    def svg(self):
        if self.obj.vcushion.x == 0.0:
            x = -25
        else:
            x = 1350
        return ''' <rect width="25" height="2750" x="%d" y="-25" fill="darkgreen" />\n''' % x


################################################################################

class Table( phylib.phylib_table ):
    """
    Pool table class.
    """

    def __init__( self ):
        """
        Table constructor method.
        This method call the phylib_table constructor and sets the current
        object index to -1.
        """
        phylib.phylib_table.__init__( self );
        self.current = -1;

    def __iadd__( self, other ):
        """
        += operator overloading method.
        This method allows you to write "table+=object" to add another object
        to the table.
        """
        self.add_object( other );
        return self;

    def __iter__( self ):
        """
        This method adds iterator support for the table.
        This allows you to write "for object in table:" to loop over all
        the objects in the table.
        """
        return self;

    def __next__( self ):
        """
        This provides the next object from the table in a loop.
        """
        self.current += 1;  # increment the index to the next object
        if self.current < MAX_OBJECTS:   # check if there are no more objects
            return self[ self.current ]; # return the latest object

        # if we get there then we have gone through all the objects
        self.current = -1;    # reset the index counter
        raise StopIteration;  # raise StopIteration to tell for loop to stop

    def __getitem__( self, index ):
        """
        This method adds item retreivel support using square brackets [ ] .
        It calls get_object (see phylib.i) to retreive a generic phylib_object
        and then sets the __class__ attribute to make the class match
        the object type.
        """
        result = self.get_object( index ); 
        if result==None:
            return None;
        if result.type == phylib.PHYLIB_STILL_BALL:
            result.__class__ = StillBall;
        if result.type == phylib.PHYLIB_ROLLING_BALL:
            result.__class__ = RollingBall;
        if result.type == phylib.PHYLIB_HOLE:
            result.__class__ = Hole;
        if result.type == phylib.PHYLIB_HCUSHION:
            result.__class__ = HCushion;
        if result.type == phylib.PHYLIB_VCUSHION:
            result.__class__ = VCushion;
        return result;

    def __str__( self ):
        """
        Returns a string representation of the table that matches
        the phylib_print_table function from A1Test1.c.
        """
        result = "";    # create empty string
        result += "time = %6.1f;\n" % self.time;    # append time
        for i,obj in enumerate(self): # loop over all objects and number them
            result += "  [%02d] = %s\n" % (i,obj);  # append object description
        return result;  # return the string

    def segment( self ):
        """
        Calls the segment method from phylib.i (which calls the phylib_segment
        functions in phylib.c.
        Sets the __class__ of the returned phylib_table object to Table
        to make it a Table object.
        """

        result = phylib.phylib_table.segment( self );
        if result:
            result.__class__ = Table;
            result.current = -1;
        return result;

    def roll( self, t ):
        new = Table();
        for ball in self:
            if isinstance( ball, RollingBall ):
                # create4 a new ball with the same number as the old ball
                new_ball = RollingBall( ball.obj.rolling_ball.number,
                                        Coordinate(0,0),
                                        Coordinate(0,0),
                                        Coordinate(0,0) );
                # compute where it rolls to
                phylib.phylib_roll( new_ball, ball, t );
                # add ball to table
                new += new_ball;
            if isinstance( ball, StillBall ):
                # create a new ball with the same number and pos as the old ball
                new_ball = StillBall( ball.obj.still_ball.number,
                                    Coordinate( ball.obj.still_ball.pos.x,
                                    ball.obj.still_ball.pos.y ) );
                # add ball to table
                new += new_ball;
        # return table
        return new;
    
    def cueBall(self):
        for ball in self:
            if ball.type == phylib.PHYLIB_ROLLING_BALL:
                if ball.obj.rolling_ball.number == 0:
                    return ball
            elif ball.type == phylib.PHYLIB_STILL_BALL:
                if ball.obj.still_ball.number == 0:
                    return ball
        return None

    # add svg method here
    def svg(self):
        result = HEADER
        for obj in self:  
            if obj is not None:
                result += obj.svg()  
        result += '<line id="shotLine" x1="0" y1="0" x2="0" y2="0" stroke="white" stroke-width="10" style="display: none;"/>\n'
        result += FOOTER
        return result

    


class Database:


    def __init__( self, reset=False ):
        """This constructor should create/open a database connection to a file in the local directory called
        “ phylib.db” and store it as a class attribute. If reset is set to True, it should first delete the
        file “ phylib.db” so that a fresh database is created upon connection."""
        self.db_file = "phylib.db"
        if reset and os.path.exists(self.db_file):
            os.remove(self.db_file)
        self.conn = sqlite3.connect(self.db_file)
        

    def createDB( self ):
        """This method should create the database tables described above. If any of the tables already
        exist, it should leave them alone and not re-create them. Make sure to call close on your 
        cursor and commit on your connection."""
        self.cur = self.conn.cursor()
        self.cur.execute( """CREATE TABLE IF NOT EXISTS Ball 
                 ( BALLID     INTEGER PRIMARY KEY,
                   BALLNO     INTEGER NOT NULL,
                   XPOS         FLOAT NOT NULL,
                   YPOS         FLOAT NOT NULL,
                   XVEL         FLOAT,
                   YVEL         FLOAT);""" );
        self.cur.execute(""" CREATE TABLE IF NOT EXISTS TTable
                        ( TABLEID    INTEGER PRIMARY KEY,
                          TIME       FLOAT   NOT NULL);""")
        self.cur.execute(""" CREATE TABLE IF NOT EXISTS BallTable
                        ( BALLID    INTEGER NOT NULL,
                          TABLEID   INTEGER NOT NULL,
                          FOREIGN KEY (BALLID)  REFERENCES Ball ,
                          FOREIGN KEY (TABLEID) REFERENCES TTable);""")
        self.cur.execute(""" CREATE TABLE IF NOT EXISTS Shot
                        ( SHOTID     INTEGER PRIMARY KEY,
                          PLAYERID   INTEGER NOT NULL,
                          GAMEID     INTEGER NOT NULL,
                          FOREIGN KEY (PLAYERID) REFERENCES Player,
                          FOREIGN KEY (GAMEID)   REFERENCES Game);""")
        self.cur.execute(""" CREATE TABLE IF NOT EXISTS TableShot
                        ( TABLEID     INTEGER NOT NULL,
                          SHOTID      INTEGER NOT NULL,
                          FOREIGN KEY (TABLEID) REFERENCES TTable,
                          FOREIGN KEY (SHOTID)  REFERENCES Shot);""")
        self.cur.execute(""" CREATE TABLE IF NOT EXISTS Game
                        ( GAMEID     INTEGER PRIMARY KEY,
                          GAMENAME   VARCHAR(64) NOT NULL);""")
        self.cur.execute(""" CREATE TABLE IF NOT EXISTS Player
                        ( PLAYERID     INTEGER PRIMARY KEY,
                          GAMEID       INTEGER     NOT NULL,
                          PLAYERNAME   VARCHAR(64) NOT NULL,
                          FOREIGN KEY (GAMEID) REFERENCES Game);""")
        self.conn.commit()
        self.cur.close()

 

    def readTable( self, tableID ):

        self.cur = self.conn.cursor()
        #If TABLEID does not exist in the BallTable table, then the method should return None.
        self.cur.execute("SELECT 1 FROM BallTable WHERE TABLEID = ?", (tableID +1,))
        result = self.cur.fetchone()
        if result is None:
            return None
        #retrieving the table’s time attribute from the TTable SQL table.
        self.cur.execute("SELECT TIME FROM TTable WHERE TABLEID = ?", (tableID + 1,))
        time_result = self.cur.fetchone()
        if time_result:
            table_time = time_result[0]
        else:
            return None

        # Query to get all balls associated with the table
        self.cur.execute("""
        SELECT Ball.BALLID, Ball.BALLNO, Ball.XPOS, Ball.YPOS, Ball.XVEL, Ball.YVEL
        FROM Ball 
        INNER JOIN BallTable ON BallTable.BALLID = Ball.BALLID
        WHERE BallTable.TABLEID = ?""", (tableID + 1,))

        balls = []
        for row in self.cur.fetchall():
            id, number, xpos, ypos, xvel, yvel = row
            position = Coordinate(xpos, ypos)
            #balls with no velocity instantiated as StillBalls
            if xvel is None and yvel is None:
                ball = StillBall(number, position)
            #setting acceleration like in A2 and instantiating as Rolling Balls
            else:
                velocity = Coordinate(xvel, yvel)
                speed = ((velocity.x * velocity.x) + (velocity.y * velocity.y)) ** 0.5
                if speed > VEL_EPSILON:
                    acc_x = (-velocity.x / speed) * DRAG
                    acc_y = (-velocity.y / speed) * DRAG
                else:
                    acc_x, acc_y = 0, 0
                acceleration = Coordinate(acc_x, acc_y)
                ball = RollingBall(number, position, velocity, acceleration)
        
            balls.append(ball)

        #adding balls to table
        new_table = Table()  
        for ball in balls:
            new_table += ball  

        new_table.time = table_time  
        self.cur.close()
       #returning table object
        return new_table

    def writeTable( self, table ):

        #print("nooooooo")
        """This method stores the contents of the Table class object named table in the database, such
            that it can be perfectly reconstructed by readTable. This method will return the
            autoincremented TABLEID value minus 1 (because we like to start numbering tableID at zero,
            but SQL likes to start numbering TABLEID at 1). You can test these two methods by creating a
            Table object (like in A3Test1.py) printing the table, writing the table, shutting down your
            program, then starting a new program (like in A3Test2.py) where you read and print the table
            and see if it is the same. Make sure to call close on your cursor and commit on your
            connection."""
        self.cur = self.conn.cursor()
        self.cur.execute("INSERT INTO TTable (TIME) VALUES (?)", (table.time,))
        self.conn.commit() 
        tableID = self.cur.lastrowid
        for ball in table:
            if ball is None or isinstance(ball, (HCushion, VCushion, Hole)):
                continue  
            #print("yesss ")
            if isinstance(ball, StillBall):
                self.cur.execute("""INSERT INTO Ball (BALLNO, XPOS, YPOS) VALUES (?, ?, ?)""",
                                 (ball.obj.still_ball.number, ball.obj.still_ball.pos.x, ball.obj.still_ball.pos.y))  
            elif isinstance(ball, RollingBall):
                self.cur.execute("""INSERT INTO Ball (BALLNO, XPOS, YPOS, XVEL, YVEL) VALUES (?, ?, ?, ?, ?)""",
                                 (ball.obj.rolling_ball.number, ball.obj.rolling_ball.pos.x, ball.obj.rolling_ball.pos.y, 
                          ball.obj.rolling_ball.vel.x, ball.obj.rolling_ball.vel.y)) 
            self.conn.commit() 
            ballID = self.cur.lastrowid  
            self.cur.execute("INSERT INTO BallTable (BALLID, TABLEID) VALUES (?, ?)", (ballID, tableID))
            
        self.conn.commit()  
        self.cur.close()

        return tableID - 1


    def close( self ):
        """This method should call commit on the connection and call close on the connection."""
        self.conn.commit()
        self.conn.close()

    def getGame(self, gameID):
        self.cur = self.conn.cursor()
        self.cur.execute("""
            SELECT Game.GAMENAME, 
                MIN(Player.PLAYERID) AS player1ID, 
                MAX(Player.PLAYERID) AS player2ID
            FROM Game
            INNER JOIN Player ON Game.GAMEID = Player.GAMEID
            WHERE Game.GAMEID = ?
        """, (gameID +1,))
        rows = self.cur.fetchall()

        # Process the results
        for row in rows:
            game_name = row[0]
            player1_id = row[1]
            player2_id = row[2]

            # Fetch player names based on player IDs
            self.cur.execute("""
                SELECT PLAYERNAME
                FROM Player
                WHERE PLAYERID = ? OR PLAYERID = ?
            """, (player1_id, player2_id))
            player_names = self.cur.fetchall()

            # Assign player names based on player IDs
            player1_name = player_names[0][0]
            player2_name = player_names[1][0]

            return {
                #'gameID': gameID,
                'gameName': game_name,
                'player1Name': player1_name,
                'player2Name': player2_name,
            }
        self.conn.commit()  
        self.cur.close()
        return None
        
    def setGame( self, gameName, Player1Name, Player2Name ):
        self.cur = self.conn.cursor()
        self.cur.execute("INSERT INTO Game (GAMENAME) VALUES (?)", (gameName,))
        gameID = self.cur.lastrowid
        self.cur.execute("INSERT INTO Player (GAMEID, PLAYERNAME) VALUES (?, ?)", (gameID, Player1Name))
        self.cur.execute("INSERT INTO Player (GAMEID, PLAYERNAME) VALUES (?, ?)", (gameID, Player2Name))
        self.conn.commit()  
        self.cur.close()
        return gameID


    def newShot(self, gameName, playerName):
        self.cur = self.conn.cursor()
        self.cur.execute("SELECT GAMEID FROM Game WHERE GAMENAME = ?", (gameName,))
        gameName_result = self.cur.fetchone()

        if gameName_result:
            gameID = gameName_result[0]

            self.cur.execute("SELECT PLAYERID FROM Player WHERE PLAYERNAME = ?", (playerName,))
            playerName_result = self.cur.fetchone()

            if playerName_result:
                playerID = playerName_result[0]

                self.cur.execute("""
                    INSERT INTO Shot (GAMEID, PLAYERID)
                    VALUES (?, ?)
                """, (gameID, playerID))
                shotID = self.cur.lastrowid  

                self.conn.commit()
                self.cur.close()

                return shotID  
            else:
                self.cur.close()
                return None  
        else:
            self.cur.close()
            return None 
        

    def tableShotIDS(self, TABLEID, SHOTID):
        self.cur = self.conn.cursor()
        self.cur.execute("""
                INSERT INTO TableShot (TABLEID, SHOTID)
                VALUES (?, ?)
            """, (TABLEID, SHOTID))
        self.conn.commit() 
        self.cur.close

    def getLatestTableID(self):
        """Retrieve the latest table ID from the database."""
        try:
            self.cur = self.conn.cursor()
            self.cur.execute("SELECT MAX(TABLEID) FROM TTable")
            max_id = self.cur.fetchone()[0]
            if max_id is not None:
                return max_id - 1  #check if should be -1
            return None 
        finally:
            self.cur.close()

    def findClosestSnapshots(self, desiredTime):
        """Finds the table state closest to the desired time."""
        self.cur = self.conn.cursor()
        self.cur.execute("""
        SELECT * FROM TTable
        WHERE TIME = ? 
        ORDER BY TIME DESC
        LIMIT 1;
        """, (desiredTime,))
        result = self.cur.fetchone()
        self.cur.close()

        if result:
            tableID = result[0]  # Assuming TABLEID is the first column
            return self.readTable(tableID)
        else:
            return None




class Game:
    def __init__(self, gameID=None, gameName=None, player1Name=None, player2Name=None, ):
        self.db = Database()
        if gameID is not None:
            if any([gameName, player1Name, player2Name]): 
                raise TypeError("Invalid argument")
            self.con1(gameID)
        elif all([gameName, player1Name, player2Name]):
            self.con2(gameName, player1Name, player2Name)
        else:
            raise TypeError("Invalid argument")

    def con1(self, gameID):
        game_info = self.db.getGame(gameID)
        if game_info:
            self.gameID = gameID
            self.gameName = game_info['gameName']
            self.player1Name = game_info['player1Name']
            self.player2Name = game_info['player2Name']
        

    def con2(self, gameName, player1Name, player2Name):
        
        self.gameID = self.db.setGame(gameName, player1Name, player2Name)
        self.gameName = gameName
        self.player1Name = player1Name
        self.player2Name = player2Name
            

    def shoot( self, gameName, playerName, table, xvel, yvel ):
       
        SHOTID = self.db.newShot(gameName, playerName)
        
        cue_ball = table.cueBall()
        if cue_ball:
            xpos = cue_ball.obj.still_ball.pos.x
            ypos = cue_ball.obj.still_ball.pos.y

            print(xpos, ypos)

        cue_ball.type = phylib.PHYLIB_ROLLING_BALL

        cue_ball.obj.rolling_ball.pos.x = xpos
        cue_ball.obj.rolling_ball.pos.y = ypos
        cue_ball.obj.rolling_ball.vel.x = xvel
        cue_ball.obj.rolling_ball.vel.y = yvel
        #print("all pos", xpos, ypos, xvel, yvel)
        speed = ((xvel*xvel) + (yvel*yvel)) ** 0.5
        # if speed > VEL_EPSILON:
        acceleration_x = (-xvel/speed)* DRAG
        acceleration_y = (-yvel/speed)* DRAG
        # else:
        #     acceleration_x, acceleration_y = 0, 0
        cue_ball.obj.rolling_ball.acc.x = acceleration_x
        cue_ball.obj.rolling_ball.acc.y = acceleration_y

        cue_ball.obj.number = 0

        # max_iterations = 1000 
        # iteration = 0

        initial_time = table.time 
        while True:
        #while iteration < max_iterations:
            segment = table.segment() 
            print(segment)
            if segment is None:
                print("none")
                break  
        

            current_time = table.time 
            segment_duration = current_time - initial_time 
            
            num_frames = int(segment_duration / FRAME_INTERVAL)

            for i in range(num_frames):
                frame_time = initial_time + (i * FRAME_INTERVAL)
                new_table = table.roll(frame_time)
                new_table.time = initial_time + frame_time
                TABLEID = self.db.writeTable(new_table)
                self.db.tableShotIDS(TABLEID, SHOTID)
            initial_time = current_time 
            # iteration += 1 
            table = segment
        # if iteration >= max_iterations:
        #     print("Max iterations reached, simulation stopped.")




    

