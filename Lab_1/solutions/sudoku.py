#!/usr/bin/env python

import sys
import numpy as np

def checkOnce( data ):
    """Check 1 to 9 occurs only once in each data set
       Note 0's from initial problem / interim stages
       ignored
    """

    # Go through numbers 1 to 9
    for testVal in range(1, 10):
        testValCount = 0

        # See if they occur more than once
        for val in data:
            if val == testVal:
                testValCount = testValCount + 1

            # if more than once error in row so return
            if testValCount > 1:
                return False

    # otherwise we got through data with nothing more than once
    return True

def checkRows( grid ):
    """Goes through each row in proposed solution checking its validity"""

    # Extract each row
    for i in range(0, 9):
        row = grid[i,:]

        # See is it valid 
        rowValid = checkOnce( row )

        # If not return false
        if rowValid == False:
            return False

    # otherwise we got through all the rows with nothing wrong so
    return True

def checkCols( grid ):
    """Goes through each col in proposed solution checking its validity"""

    # Extract each col
    for j in range(0, 9):
        col = grid[:,j]

        # See is it valid
        colValid = checkOnce( col )

        # If not return false
        if colValid == False:
            return False

    # otherwise we got through all the cols with nothing wrong so
    return True

def checkCells( grid ):
    """Extracts the cells by hand into arrays and then checks them"""

    # Extract the cells
    cell1 = np.concatenate((grid[0,0:3],
                            grid[1,0:3],
                            grid[2,0:3]))
    cell2 = np.concatenate((grid[0,3:6],
                            grid[1,3:6],
                            grid[2,3:6]))
    cell3 = np.concatenate((grid[0,6:9],
                            grid[1,6:9],
                            grid[2,6:9]))
    cell4 = np.concatenate((grid[3,0:3],
                            grid[4,0:3],
                            grid[5,0:3]))
    cell5 = np.concatenate((grid[3,3:6],
                            grid[4,3:6],
                            grid[5,3:6]))
    cell6 = np.concatenate((grid[3,6:9],
                            grid[4,6:9],
                            grid[5,6:9]))
    cell7 = np.concatenate((grid[6,0:3],
                            grid[7,0:3],
                            grid[8,0:3]))
    cell8 = np.concatenate((grid[6,3:6],
                            grid[7,3:6],
                            grid[8,3:6]))
    cell9 = np.concatenate((grid[6,6:9],
                            grid[7,6:9],
                            grid[8,6:9]))

    # Add them to a list
    cellList = [cell1, cell2, cell3,\
                cell4, cell5, cell6,\
                cell7, cell8, cell9]

    # Cycle through them to see if they are valid
    for cell in cellList:
        # If not return false
        if checkOnce( cell ) == False:
            return False

    # otherwise we got through all the cells with nothing wrong so
    return True

def checkProposedSolution( grid ):
    """Goes through the possible solution to see if it is valid
       Returns True if valid, False otherwise"""

    rowsValid = checkRows( grid )
    colsValid = checkCols( grid )
    cellsValid = checkCells( grid )

    gridValid = rowsValid and colsValid and cellsValid

    return gridValid

def doesGridHaveEmptyCell( grid ):
    for row in range(0,9):
        for col in range(0,9):
            if grid[row,col] == 0:
                return True

    return False

def updateNextEmptyElement( grid, row, col, val ):
    newgrid = np.copy(grid)
    newgrid[row, col] = val
    return newgrid

def findIndexOfNextEmptyElement( grid ):
    for row in range(0,9):
        for col in range(0,9):
            if grid[row,col] == 0:
                return (row, col)

def generateChildren( parentGrid ):
    """By looking at empty cells create children with possible values
       Then test if these child grids are valid and add those that
       are to a childStack. Continue the process on down until
       the solution is arrive at.
    """
    childStack = []
    currentGrid = np.copy( parentGrid ) # need to us np.copy as a = b doesn't work for numpy arrays

    # Find the next empty element and create child grid with potential solutions using
    # the values 1 to 9
    for val in range(1, 10):
        if doesGridHaveEmptyCell( currentGrid ) == True:
           (row, col) = findIndexOfNextEmptyElement( currentGrid )
           childGrid = updateNextEmptyElement( currentGrid, row, col, val)

           # Then check if the solution is valid and add valid solutions to the child stack
           # by culling invalid solutions here we save huge amount of compute time
           if checkProposedSolution(childGrid) == True:
               childStack.append(childGrid)

    # Now we go through the children
    for grid in childStack:
        # and if they are not fully populated we use these children as the next set of parents
        if doesGridHaveEmptyCell( grid ) == True:
            generateChildren( grid )

        # continuining on this way we'll eventually come to the only valid grid remaining
        # and this is the solution
        else:
            print(grid)
        
def solveSudokuProblem( problem ):
    """Generate the children grids from the problem"""
    generateChildren( problem )

 
def loadProblem( problemFile ):
    """Opens the problem file and loads the data into numpy
       integer array. If data is - then 0 recorded in the array"""
    
    fProblem = open( problemFile, 'r' )
    problemData = fProblem.readlines()
    fProblem.close()

    initialProblem = np.empty((9,9), dtype=int)
    row, col = 0, 0
    
    for line in problemData:
        vals = [*line]   # unpack the line into a list
        
        col = 0
        
        for val in vals:
            if val == '\n':
                continue
            elif val != '-':
                initialProblem[row,col] = int(val)
            else:
                initialProblem[row,col] = 0

            col = col + 1

        row = row + 1

    return initialProblem

def testbenches():
    """collection of testbenches to help development"""
    if checkOnce([0,0,0,1,1,2,3,9,4]) == True:
        print("Error in CheckOnce()")
        
    if checkOnce([1,2,3,4,5,6,7,8,9]) == False:
        print("Error in CheckOnce()")

    if checkOnce([0,0,0,0,0,0,0,0,0]) == False:
        print("Error in CheckOnce()")


    correctTestSolution = np.array([[4,3,5,2,6,9,7,8,1],
                                    [6,8,2,5,7,1,4,9,3],
                                    [1,9,7,8,3,4,5,6,2],
                                    [8,2,6,1,9,5,3,4,7],
                                    [3,7,4,6,8,2,9,1,5],
                                    [9,5,1,7,4,3,6,2,8],
                                    [5,1,9,3,2,6,8,7,4],
                                    [2,4,8,9,5,7,1,3,6],
                                    [7,6,3,4,1,8,2,5,9]])

    if checkProposedSolution(correctTestSolution) == False:
        print("Error in checkProposedSolution()")

    # errors at (row,col) = (3,3): 7->1 and (5,6): 2->3
    incorrectTestSolution = np.array([[4,3,5,2,6,9,7,8,1],
                                      [6,8,2,5,7,1,4,9,3],
                                      [1,9,1,8,3,4,5,6,2],
                                      [8,2,6,1,9,5,3,4,7],
                                      [3,7,4,6,8,3,9,1,5],
                                      [9,5,1,7,4,3,6,2,8],
                                      [5,1,9,3,2,6,8,7,4],
                                      [2,4,8,9,5,7,1,3,6],
                                      [7,6,3,4,1,8,2,5,9]])

    if checkProposedSolution(incorrectTestSolution) == True:
        print("Error in checkProposedSolution()")

def main():
    """main function"""
    problemFile = sys.argv[1]   
    problem = loadProblem( problemFile )
    solveSudokuProblem( problem )
    
if __name__ == "__main__":
    main()
    # testbenches()
