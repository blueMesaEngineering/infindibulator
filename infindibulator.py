import re
import string

DEBUG_MODE = True

lowerCase = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
upperCase = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
numeric = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
alphaNumeric = lowerCase + upperCase + numeric

cPlusPlusTypes = ["void", "bool", "char", "char8_t", "char16_t", "char32_t", "wchar_t", "int", "short", "long", "signed", "unsigned", "float", "double"]

functionCommentBlockTemplate = "\
//****************************************************************************************************\n\
//\n\
// Name:        \n\
// Type:        \n\
// Parameters:  \n\
// Author:      \n\
// Date:        \n\
// Comments:    \n\
//\n\
//****************************************************************************************************\n\n"


def newOne(textLine):
    x = textLine.splitlines()

    joined = " ".join(textLine.splitlines())

    print(joined)
    print()
    print(x)
    print()

    newArray = []

    for element in x:
        print(element)
        newArray += element.strip()

    print()
    print(newArray)
    print()

    char = '\t'
    for index, element in enumerate(newArray):
        newArray[index] = element.replace(char, '')

    print(newArray)
    print()

    newArray = ''.join(newArray)

    print(newArray)
    print()

    # index = 0

    for index, element in enumerate(newArray):
        if (newArray[index] == ',') and (newArray[index + 1] != ' '):
            newArray = newArray[:index] + ", " + newArray[index + 1:]

    print(newArray)
    print()

    for index, element in enumerate(newArray):
        if newArray.find("~") == -1:
            if (newArray[index] == '('):
                newArray = newArray[:index] + "(\n\t  " + newArray[index + 1:]

    print(newArray)
    print()

    for index, element in enumerate(newArray):
        if newArray.find("~") == -1:
            if (newArray[index] == ','):
                newArray = newArray[:index] + "\n\t" + newArray[index + 1:]

    print(newArray)
    print()

    firstTab = newArray.find('\t')
    for index, element in enumerate(newArray):
        if (newArray[index] == '\t'):
            if index > firstTab:
                newArray = newArray[:index] + "\t," + newArray[index + 1:]

    print(newArray)
    print()

    if newArray.find("~") == -1:
        closeParenthesis = newArray.find(')')
        newArray = newArray[:closeParenthesis] + "\n" + newArray[closeParenthesis:]

    print(newArray)
    print()

    newArray += "\n"

    print(newArray)
    print()

    firstSpace = newArray.find(" ")
    firstParenthesis = newArray.find("(")

    print(firstSpace)
    print()

    if firstSpace > firstParenthesis:
        functionName = newArray[0:firstParenthesis]
    else:
        functionName = newArray[firstSpace + 1:firstParenthesis]

    print(functionName)
    print()

    namePos = functionCommentBlockTemplate.find("Name:")
    commentBlock = functionCommentBlockTemplate[:namePos + 13] + functionName + functionCommentBlockTemplate[namePos + 13:]

    print(commentBlock)
    print()

    if newArray[0:firstSpace].find("~") != -1:
        functionType = "Destructor"
    elif firstSpace > firstParenthesis:
        functionType = "Constructor"
    else:
        functionType = newArray[0:firstSpace]

    typePos = commentBlock.find("Type:")
    commentBlock = commentBlock[:typePos + 13] + functionType + commentBlock[typePos + 13:]

    print(commentBlock)
    print()

    parameterList = newArray[firstParenthesis + 1:newArray.find(")") - 1]

    print(parameterList)
    print()

    parameterList = parameterList.translate(str.maketrans(",", " "))

    print(parameterList)
    print()

    parameterList = parameterList.replace("\n\t", "\n//            ")

    print(parameterList)
    print()

    parameterPos = commentBlock.find("Parameters:")
    commentBlock = commentBlock[:parameterPos + 13] + parameterList[17:] + commentBlock[parameterPos + 13:]

    print(commentBlock)
    print()

    newArray = commentBlock + newArray

    print(newArray)
    print()

    return newArray



def parseFunctionDeclarationString(inputFile, outputFile):
    if DEBUG_MODE == True:
        print("Entering parseFunctionDeclarationString")

    with open(outputFile, "w") as output:
        with open(inputFile, "r") as file:
            while True:
                line = file.readline()
                if not line:
                    break
                if line.find("(") != -1:
                    if line.find("~") != -1:                # Found the destructor
                        output.write(newOne(line)   )
                    elif line[0] in alphaNumeric:           # Found a function declaration, or constructor
                        functionDeclarationString = line
                        while True:
                            functionDeclarationString += file.readline()
                            if DEBUG_MODE == True:
                                print("functionDeclarationString")
                                print(functionDeclarationString)
                            if functionDeclarationString.find(")") != -1:
                                # output.write(functionCommentBlockTemplate)
                                output.write(newOne(functionDeclarationString))
                                break

                    else:
                        output.write(line)

                else:
                    output.write(line)


def doStuff():

    inputFile = "./inputFiles/graphics_pipeline.cpp"
    outputFile = "./stage001/graphics_pipeline.cpp"

    parseFunctionDeclarationString(inputFile, outputFile)



doStuff()