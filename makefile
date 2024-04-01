###CC = clang
#CFLAGS = -g -Wall -std=c99 -pedantic -fpic
#LDFLAGS = -lm

#EXE = phylib
#LIB_NAME = libphylib.so

#OBJS = phylib.o 

#all : $(EXE) $(LIB_NAME)

#$(EXE) : $(OBJS)
#	$(CC) $(CFLAGS) -o $(EXE) $(OBJS) $(LDFLAGS)

#$(LIB_NAME) : $(OBJS)
#	$(CC) -shared -o $(LIB_NAME) $(OBJS) $(LDFLAGS)

#clean :
#	- rm -f $(OBJS) $(EXE) $(LIB_NAME)
#####################

#CC = clang
#CFLAGS = -g -Wall -std=c99 -pedantic

#all:  myprog

#clean:  
#	rm -f *.o *.so myprog

#libphylib.so: phylib.o
#	$(CC) phylib.o -shared -o libphylib.so

#phylib.o:  phylib.c phylib.h
#	$(CC) $(CFLAGS) -c phylib.c -fPIC -o phylib.o

#A1test1.o:  A1test1.c
#	$(CC) $(CFLAGS) -c A1test1.c -o A1test1.o

#myprog:  A1test1.o libphylib.so
#	$(CC) A1test1.o -L. -lphylib -lm -o myprog





CC = clang
CFLAGS = -g -Wall -std=c99 -pedantic
SWIG = swig
#PYTHON_VERSION = 3.11 
PYTHON_INCLUDE = /usr/include/python3.11
SWIG_CFLAGS = -fPIC -I$(PYTHON_INCLUDE)


all: myprog _phylib.so


clean:  
	rm -f *.o *.so myprog 


phylib_wrap.c phylib.py: phylib.i
	$(SWIG) -python phylib.i


phylib_wrap.o: phylib_wrap.c
	$(CC) $(CFLAGS) $(SWIG_CFLAGS) -c phylib_wrap.c -o phylib_wrap.o


_phylib.so: phylib_wrap.o libphylib.so
	$(CC) -shared phylib_wrap.o -L. -lphylib -o _phylib.so


libphylib.so: phylib.o
	$(CC) phylib.o -shared -o libphylib.so


phylib.o:  phylib.c phylib.h
	$(CC) $(CFLAGS) -c phylib.c -fPIC -o phylib.o


A1test1.o:  A1test1.c
	$(CC) $(CFLAGS) -c A1test1.c -o A1test1.o


myprog:  A1test1.o libphylib.so
	$(CC) A1test1.o -L. -lphylib -lm -o myprog