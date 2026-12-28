import re
import string
import stage001 as stage001

DEBUG_MODE = False

def doStuff():

    inputFile = "./inputFiles/graphics_pipeline.cpp"
    outputFile = "./stage001/graphics_pipeline.cpp"

    stage001.parseFunctionDeclarationString(inputFile, outputFile)



doStuff()