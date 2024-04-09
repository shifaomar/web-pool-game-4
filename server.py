import sys; # used to get argv
import cgi; # used to parse Mutlipart FormData 
            # this should be replace with multipart in the future
import Physics
import math
import random
import json

import glob
import os

# web server parts
from http.server import HTTPServer, BaseHTTPRequestHandler;

# used to parse the URL and extract form data for GET requests
from urllib.parse import urlparse, parse_qsl;


# handler for our web-server - handles both GET and POST requests
class MyHandler( BaseHTTPRequestHandler ):
    def __init__(self, *args, **kwargs):
        self.db = Physics.Database()  
        super().__init__(*args, **kwargs)  
    def do_GET(self):
        # parse the URL to get the path and form data
        parsed  = urlparse( self.path );
        query_pairs = parse_qsl(parsed.query)

        # check if the web-pages matches the list
        if parsed.path == '/shoot.html':          #CHANGED
            # retreive the HTML file
            with open('shoot.html', 'r') as fp:
                content = fp.read();
            # generate the headers
            self.send_response( 200 ); # OK
            self.send_header( "Content-type", "text/html" );
            self.send_header( "Content-length", len( content ) );
            self.end_headers();
            # send it to the broswer
            self.wfile.write( bytes( content, "utf-8" ) );
            # fp.close();

        # check if the web-pages matches the list
        # elif parsed.path.startswith('/table-') and parsed.path.endswith('.svg'):
        #     table_number_part = parsed.path[len('/table-'):-len('.svg')]
        
        # # Check if the extracted part is a digit
        #     if table_number_part.isdigit():
        #         file_name = f"table-{table_number_part}.svg"
        #         file_path = os.path.join(os.getcwd(), file_name)

        #         try:
        #         # Attempt to open and read the file
        #             with open(file_path, 'r') as file:
        #                 content = file.read()

        #         # Generate headers and send the file content
        #             self.send_response(200)  # OK
        #             self.send_header("Content-type", "image/svg+xml")
        #             self.send_header("Content-length", len(content))
        #             self.end_headers()
        #             self.wfile.write( bytes( content, "utf-8" ) );
            

        #         except FileNotFoundError:
        #         # File does not exist, return a 404 response
        #             self.send_error(404, f"File Not Found: {file_name}")

        elif parsed.path == '/get-table-state-at-time':
            #db = Physics.Database()
            #time_param = float(query_params['time'][0])  # Example of retrieving the time parameter
    
            time_param = None
            for name, value in query_pairs:
                if name == 'time':
                    time_param = float(value)
                    break  

            if time_param is None:
                # Handle the case where 'time' parameter is missing
                self.send_response(400)  # Bad request
                self.end_headers()
                self.wfile.write(b"Missing 'time' query parameter.")
                return

            table_state = self.db.findClosestSnapshots(time_param)  
            # print("Table state at time", time_param, ":", table_state) 
            svg_content = table_state.svg()
            # print("SVG content being sent:", svg_content) 
            self.send_response(200)
            self.send_header('Content-type', 'image/svg+xml')
            self.end_headers()
            self.wfile.write(bytes(svg_content, 'utf-8'))
            
            

        else:
            # generate 404 for GET requests that aren't the 3 files above
            self.send_response( 404 );
            self.end_headers();
            self.wfile.write( bytes( "404: %s not found" % self.path, "utf-8" ) );
            



    def do_POST(self):
        # hanle post request
        # parse the URL to get the path and form data
        parsed  = urlparse( self.path );


        

        if parsed.path in [ '/display.html' ]:

            # get data send as Multipart FormData (MIME format)
            form = cgi.FieldStorage( fp=self.rfile,
                                     headers=self.headers,
                                     environ = { 'REQUEST_METHOD': 'POST',
                                                 'CONTENT_TYPE': 
                                                   self.headers['Content-Type'],
                                               } 
                                   );

# 2) Delete all table-?.svg files in the server’s directory.
# go into server directory from os path and remove files
           
            for svg_file in os.listdir('.'):
                if svg_file.startswith("table") and svg_file.endswith(".svg"):
                    os.remove(svg_file)

# 3) Compute the acceleration on the RollingBall, the same way that you did at the end
# of the PHYLIB_ROLLING_BALL case of the phylib_bounce function. Do this calculation
# in Python.

# bounce function from phylib.c in A1 using the inputs from the html variables 
            def nudge():
                return random.uniform( -1.5, 1.5 );

            table = Physics.Table()
            # db = Physics.Database()

            # PHYLIB_VEL_EPSILON = 0.01 
            # PHYLIB_DRAG = 150.0
            # speed = ((rb_dx * rb_dx) + (rb_dy * rb_dy)) ** 0.5
            
            # rb_acc = Physics.Coordinate(0, 0)

            # rb_acc_x, rb_acc_y = 0, 0

            # if speed > PHYLIB_VEL_EPSILON:
            #     rb_acc_x = ((-rb_dx) / speed * PHYLIB_DRAG)
            #     rb_acc_y = ((-rb_dy) / speed * PHYLIB_DRAG)
            #     rb_acc = Physics.Coordinate(rb_acc_x, rb_acc_y)

            # 1 ball
            pos = Physics.Coordinate( 
                            Physics.TABLE_WIDTH / 2.0,
                            Physics.TABLE_WIDTH / 2.0,
                            );

            sb = Physics.StillBall( 1, pos );
            table += sb;

            # 2 ball
            pos = Physics.Coordinate(
                            Physics.TABLE_WIDTH/2.0 - (Physics.BALL_DIAMETER+4.0)/2.0 +
                            nudge(),
                            Physics.TABLE_WIDTH/2.0 - 
                            math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                            nudge()
                            );
            sb = Physics.StillBall( 2, pos );
            table += sb;

            # 3 ball
            pos = Physics.Coordinate(
                            Physics.TABLE_WIDTH/2.0 + (Physics.BALL_DIAMETER+4.0)/2.0 +
                            nudge(),
                            Physics.TABLE_WIDTH/2.0 - 
                            math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                            nudge()
                            );
            sb = Physics.StillBall( 3, pos );
            table += sb;

            # 4 ball 
            pos = Physics.Coordinate(
                            Physics.TABLE_WIDTH/2.0 - 2.0*((Physics.BALL_DIAMETER+4.0)/2.0 +
                            nudge()) + nudge(),
                            Physics.TABLE_WIDTH/2.0 - 
                            2.0*(math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                            nudge()) + nudge()
                            );
            sb = Physics.StillBall( 4, pos );
            table += sb;

            # 5 ball
            pos = Physics.Coordinate(
                            Physics.TABLE_WIDTH/2.0 + 2.0*((Physics.BALL_DIAMETER+4.0)/2.0 +
                            nudge()) + nudge(),
                            Physics.TABLE_WIDTH/2.0 - 
                            2.0*(math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                            nudge()) + nudge()
                            );
            sb = Physics.StillBall( 5, pos );
            table += sb;

            # 6 ball 
            pos = Physics.Coordinate(
                            Physics.TABLE_WIDTH/2.0 - 3.0*((Physics.BALL_DIAMETER+4.0)/2.0 +
                            nudge()) + nudge(),
                            Physics.TABLE_WIDTH/2.0 - 
                            3.0*(math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                            nudge()) + nudge()
                            );
            sb = Physics.StillBall( 6, pos );
            table += sb;

            # 7 ball
            pos = Physics.Coordinate(
                            Physics.TABLE_WIDTH/2.0 + 3.0*((Physics.BALL_DIAMETER+4.0)/2.0 +
                            nudge()) + nudge(),
                            Physics.TABLE_WIDTH/2.0 - 
                            3.0*(math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                            nudge()) + nudge()
                            );
            sb = Physics.StillBall( 7, pos );
            table += sb;

            # 8 ball
            pos = Physics.Coordinate( 
                            Physics.TABLE_WIDTH / 2.0 + nudge(),
                            Physics.TABLE_WIDTH / 2.0  - 
                            2.0*(math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                            nudge()) + nudge(),
                            );

            sb = Physics.StillBall( 8, pos );
            table += sb;

            # 9 ball
            pos = Physics.Coordinate(
                            Physics.TABLE_WIDTH/2.0 - (Physics.BALL_DIAMETER+4.0)/2.0 +
                            2*nudge(),
                            Physics.TABLE_WIDTH/2.0 - 
                            3.0*(math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                            nudge()) + nudge()
                            );
            sb = Physics.StillBall( 9, pos );
            table += sb;


            # 10 ball 
            pos = Physics.Coordinate(
                            Physics.TABLE_WIDTH/2.0 - 4.0*((Physics.BALL_DIAMETER+4.0)/2.0 +
                            nudge()) + nudge(),
                            Physics.TABLE_WIDTH/2.0 - 
                            4.0*(math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                            nudge()) + nudge()
                            );
            sb = Physics.StillBall( 10, pos );
            table += sb;

            # 11 ball
            pos = Physics.Coordinate(
                            Physics.TABLE_WIDTH/2.0 + (Physics.BALL_DIAMETER+4.0)/2.0 +
                            nudge(),
                            Physics.TABLE_WIDTH/2.0 - 
                            3.0*(math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                            nudge()) + nudge()
                            );
            sb = Physics.StillBall( 11, pos );
            table += sb;

            # 12 ball 
            pos = Physics.Coordinate(
                            Physics.TABLE_WIDTH/2.0 - 2.0*((Physics.BALL_DIAMETER+4.0)/2.0 +
                            nudge()) + nudge(),
                            Physics.TABLE_WIDTH/2.0 - 
                            4.0*(math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                            nudge()) + nudge()
                            );
            sb = Physics.StillBall( 12, pos );
            table += sb;

            # 13 ball
            pos = Physics.Coordinate( 
                            Physics.TABLE_WIDTH / 2.0 + nudge(),
                            Physics.TABLE_WIDTH / 2.0  - 
                            4.0*(math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                            nudge()) + nudge(),
                            );

            sb = Physics.StillBall( 13, pos );
            table += sb;

            # 14 ball
            pos = Physics.Coordinate(
                            Physics.TABLE_WIDTH/2.0 + 2.0*((Physics.BALL_DIAMETER+4.0)/2.0 +
                            nudge()) + nudge(),
                            Physics.TABLE_WIDTH/2.0 - 
                            4.0*(math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                            nudge()) + nudge()
                            );
            sb = Physics.StillBall( 14, pos );
            table += sb;

            # 15 ball 
            pos = Physics.Coordinate(
                            Physics.TABLE_WIDTH/2.0 + 4.0*((Physics.BALL_DIAMETER+4.0)/2.0 +
                            nudge()) + nudge(),
                            Physics.TABLE_WIDTH/2.0 - 
                            4.0*(math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                            nudge()) + nudge()
                            );
            sb = Physics.StillBall( 15, pos );
            table += sb;

            # cue ball
            pos = Physics.Coordinate( Physics.TABLE_WIDTH/2.0 + random.uniform( -3.0, 3.0 ),
                                    Physics.TABLE_LENGTH - Physics.TABLE_WIDTH/2.0 );
            vel = Physics.Coordinate( 0.0, -1000.0 );
            acc = Physics.Coordinate( 0.0, 150.0 );
            rb  = Physics.RollingBall( 0, pos, vel, acc );

            table += rb;

            self.db.createDB();

            tableID = self.db.writeTable(table)

            # while table:
            #     #print( table );
            #     #print( table.svg() );
            #     print( "w" );
            #     db.writeTable( table );
            #     #print("a")
            #     table = table.segment();

            # db.close();

            svgjs = table.svg()



# 5) Save the table-?.svg files that are generated in the same directory as the server.

            # i = 0
            # while table:
                # if table:
                #     svgfile = f"table-{i}.svg"
                #     file = open(svgfile, 'w')
                #     file.write(table.svg())
                #     table = table.segment()
                #     i += 1 
                #print("Current table:", table)
            # with open(f"table-{0}.svg", "w") as file:  #0 supposed to be i
            #         file.write(table.svg())
                    # i+=1
                    # table = table.segment()


# 6) Generate a string containing a “nice” HTML web-page, that describes the original Ball
# positions and velocities. Add one <img> tag to the web-page for each svg file that
# exists in the directory. Set the src attribute of the <img> tag to load the svg file into
# the page (using GET requests). Include a “ Back” link on the form that takes you back to
# the “/shoot.html” page.

# add the values of the vel, pos, and acc into the display.html using the values from the input


            # htmlcontent = "<html><head><title>Table </title></head><body>"
            

            #svg_files = [f for f in os.listdir('.') if f.startswith('table-') and f.endswith('.svg')]
            # svg_files = sorted([f for f in os.listdir('.') if f.startswith('table-') and f.endswith('.svg')], key=lambda x: int(x.split('-')[1].split('.')[0]))

            # #print(svg_files)
            # for svg_file in svg_files:
            #     htmlcontent += f'<img src="{svg_file}" alt="{svg_file}style="width:300px;">'
            # for svg_file in os.listdir('.'):
            #     if svg_file.startswith('table-') and svg_file.endswith('.svg'):
            #         htmlcontent += f"""
            #         <div>
            #             <h2>{svg_file}</h2>
            #             <img src="{svg_file}" alt="{svg_file}style="width:100%;max-width:600px;">
            #         </div>
            #         """
            # htmlcontent += '<br><a href="/shoot.html">Back to Start</a>'
            # htmlcontent += "</body></html>" 

            htmlcontent = """<!DOCTYPE html>
                            <html>
                            <head>
                                <title>Table</title>
                                <!-- Include jQuery -->
                                <script src='https://ajax.googleapis.com/ajax/libs/jquery/3.6.0/jquery.min.js'></script>
                                <style>
                                    #poolTable {{
                                        display: flex;
                                        justify-content: center;
                                        align-items: center; 
                                        height: 100vh; 
                                    }}
                                    #poolTable svg {{
                                        width: 25%; 
                                        height: auto; 
                                    }}
                                </style>
                            </head>
                            <body>
                                <div id='poolTable'>
                                    {svgjs}
                                </div>
                                <br><a href='/shoot.html'>Back to Start</a>
                            
                            <!--<script src="cueBall.js" /></script>-->
                            <script>
                                $(document).ready(function() {{
                                    let isDragging = false;
                                    let startX, startY;
                                    
                                    $('#cueBall').on('mousedown', function(event) {{
                                        // Ensure we get the position relative to the SVG, not the page
                                        const rect = this.getBoundingClientRect();
                                        //const x = event.clientX - rect.left; x position within the element.
                                        //const y = event.clientY - rect.top;  y position within the element.

                                        cueBallX = parseFloat($(this).attr('cx'));
                                        cueBallY = parseFloat($(this).attr('cy'));

                                        startX = cueBallX;
                                        startY = cueBallY;
                                        isDragging = true;
                                        
                                        $('#shotLine').attr({{
                                            'x1': startX,
                                            'y1': startY,
                                            'x2': startX, // Initially, line end = start
                                            'y2': startY,
                                            'style': 'display: inline'
                                        }});
                                    }});
                                    
                                    $(document).on('mousemove', function(event) {{
                                        if (!isDragging) return;
                                        
                                        const svgElement = $('#poolTable svg')[0]; 
                                        const bbox = svgElement.getBoundingClientRect(); 
                                        const svgRect = svgElement.viewBox.baseVal; 
                                        const scaleX = bbox.width / svgRect.width;
                                        const scaleY = bbox.height / svgRect.height;

                                        const svgOffset = $(svgElement).offset(); 
                                        const mouseX = (event.pageX - svgOffset.left) / scaleX; 
                                        const mouseY = (event.pageY - svgOffset.top) / scaleY; 

                                        $('#shotLine').attr({{
                                            'x2': mouseX,
                                            'y2': mouseY
                                        }});
                                    }});

                                    $(document).on('mouseup', function(event) {{
                                        if (!isDragging) return;
                                        isDragging = false;
                                        
                                        // Hide the line
                                        $('#shotLine').attr('style', 'display: none');
                                        
                                        // Additional code to calculate velocity and execute the shot 
                                        let line = document.getElementById('shotLine');
                                        let x1 = parseFloat(line.getAttribute('x1'));
                                        let y1 = parseFloat(line.getAttribute('y1'));
                                        let x2 = parseFloat(line.getAttribute('x2'));
                                        let y2 = parseFloat(line.getAttribute('y2'));

                                        let VEL_EPSILON = 0.01; 
                                        let DRAG = 150;

                                        let velX = x2 - x1;
                                        let velY = y2 - y1;

                                        let speed = Math.sqrt((velX * velX) + (velY * velY)); 

                                        let accX, accY; 

                                        if (speed > VEL_EPSILON) {{
                                            accX = (-velX / speed) * DRAG;
                                            accY = (-velY / speed) * DRAG;
                                        }} else {{
                                            accX = 0;
                                            accY = 0;
                                        }}


                                        $.ajax({{
                                            url: '/update-velocity', 
                                            type: 'POST', 
                                            data: JSON.stringify({{
                                                cueBall: {{
                                                    velocityX: velX,
                                                    velocityY: velY,
                                                    accelerationX: accX,
                                                    accelerationY: accY

                                                }}
                                            }}),
                                            contentType: 'application/json', 
                                            success: function(response) {{
                                                console.log('Velocity n acceleration updated on server', response);
                                                // let newTableID = response.newTableID;
                                            }},
                                            error: function(xhr, status, error) {{
                                                console.log('An error occurred womp', error);
                                            }}
                                        }});
                                    }});

                                    let lastSvgState = null;
                                    let currentTime = 0.0;
                                    const simulation_rate = 0.0001; // check which one to use
                                    const frame_rate = 0.01;

                                    function fetchAndUpdateTableState() {{
                                        $.ajax({{
                                            url: `/get-table-state-at-time?time=${{currentTime}}`,
                                          success: function(svgState) {{
                                                console.log(svgState);
                                                console.log($('#poolTable'));
                                                //$('#poolTable').html(svgState); 
                                                //document.getElementById('poolTable').innerHTML = svgState;
                                                
                                                // Continue the loop or stop based on some condition
                                                if (svgState == lastSvgState) {{
                                                    console.log('No change in table state. Animation could be stopped.');
                                                    return; // Stop the loop
                                                }}
                                                lastSvgState = svgState;
                                                currentTime += frame_rate;
                                                setTimeout(fetchAndUpdateTableState, 100);
                                            }},
                                            error: function(xhr, status, error) {{
                                                console.log('Error fetching state:', error);
                                            }}
                                        }});
                                    }}
                                    var poolTable = $('<div id="poolTable"></div>');
                                    $('body').append(poolTable);
                                    fetchAndUpdateTableState(); // Start the animation loop
                                }});
            </script>
                            </body>
                            </html>
                            """.format(svgjs=svgjs)


# 7) Send the string back to the browser, with a 200 response.

            # generate the headers
            self.send_response( 200 ); # OK
            self.send_header( "Content-type", "text/html" );
            self.send_header( "Content-length", len(htmlcontent ) );
            self.end_headers();

            # send it to the browser
            self.wfile.write( bytes(htmlcontent, "utf-8" ) );
            #fp.close();

        elif self.path == '/update-velocity':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))

            # Extract the velocity values
            cueBallData = data['cueBall']  # Access the 'cueBall' dictionary
            velX = cueBallData['velocityX']  # Access 'velocityX' within the nested 'cueBall' dictionary
            velY = cueBallData['velocityY']  #
            accX = cueBallData['accelerationX']
            accY = cueBallData['accelerationY']

            # db = Physics.Database()

            # Update the cue ball velocity in your game logic here

            tableID = self.db.getLatestTableID()
            if tableID is not None:
                current_table = self.db.readTable(tableID)
                if current_table:
                    cue_ball = current_table.cueBall()
                    if cue_ball:
                        print("YESSSS")
                        cue_ball.obj.rolling_ball.vel.x = velX
                        cue_ball.obj.rolling_ball.vel.y = velY
                        cue_ball.obj.rolling_ball.acc.x = accX
                        cue_ball.obj.rolling_ball.acc.y = accY

                        # Save the updated table state back to the database
                        # newTableID = self.db.writeTable(current_table)
                        self.db.writeTable(current_table)
                        # You can now use new_table_id as needed, e.g., send back to client
            else:
                print("No existing table states found.")


            # Send a response back to the client
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {'message': 'Velocity updated successfully'}#, 'newTableID': newTableID}
            self.wfile.write(bytes(json.dumps(response), 'utf-8'))

        else:
        # generate 404 for POST requests that aren't the file above
            self.send_response( 404 );
            self.end_headers();
            self.wfile.write( bytes( "404: %s not found" % self.path, "utf-8" ) );




if __name__ == "__main__":
    httpd = HTTPServer( ( 'localhost', int(sys.argv[1]) ), MyHandler );
    print( "Server listing in port:  ", int(sys.argv[1]) );
    httpd.serve_forever();
