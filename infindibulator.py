

DEBUG_MODE = True

lowerCase = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
upperCase = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
numeric = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
alphaNumeric = lowerCase + upperCase + numeric

cPlusPlusTypes = ["void", "bool", "char", "char8_t", "char16_t", "char32_t", "wchar_t", "int", "short", "long", "signed", "unsigned", "float", "double"]


def newOne(txt):
    x = txt.splitlines()

    joined = " ".join(txt.splitlines())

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

    index = 0

    for index, element in enumerate(newArray):
        if (newArray[index] == ',') and (newArray[index + 1] != ' '):
            newArray = newArray[:index] + ", " + newArray[index + 1:]

    print(newArray)
    print()

    for index, element in enumerate(newArray):
        if (newArray[index] == '('):
            newArray = newArray[:index] + "(\n\t  " + newArray[index + 1:]

    print(newArray)
    print()

    for index, element in enumerate(newArray):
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

    closeParenthesis = newArray.find(')')
    newArray = newArray[:closeParenthesis] + "\n" + newArray[closeParenthesis:] + "\n"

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
                
                if line.find("("):
                    if line[0] in alphaNumeric or line.find("~") != -1:           # Found a function declaration, or constructor, or destructor
                        functionDeclarationString = line
                        while True:
                            # functionDeclarationString += removeExtraSpaces(file.readline().strip()).strip()
                            functionDeclarationString += file.readline()
                            if DEBUG_MODE == True:
                                print("functionDeclarationString")
                                print(functionDeclarationString)
                            if functionDeclarationString.find(")") != -1:
                                # output.write(formatFunctionDeclarationString(removeExtraSpaces(functionDeclarationString)))
                                output.write(newOne(functionDeclarationString))
                                break

                    else:
                        output.write(line)

                else:
                    output.write(line)


def doStuff():

    inputFile = "./inputFiles/graphics_pipeline.cpp"
    outputFile = "./outputFiles/graphics_pipeline.cpp"

    parseFunctionDeclarationString(inputFile, outputFile)
    
    # print(formatFunctionDeclarationString(removeExtraSpaces(myString)))



doStuff()