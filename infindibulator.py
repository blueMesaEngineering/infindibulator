

DEBUG_MODE = True

myString = "GraphicsPipeline::GraphicsPipeline(VkDevice Device, GLFWwindow* pWindow, VkRenderPass RenderPass,\n\
								   VkShaderModule vs, VkShaderModule fs,\n\
								   const SimpleMesh* pMesh,\n\
								   int NumImages,\n\
								   std::vector<BufferAndMemory>& UniformBuffers,\n\
								   int UniformDataSize,\n\
 bool DepthEnabled)"

lowerCase = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
upperCase = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
numeric = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
alphaNumeric = lowerCase + upperCase + numeric

cPlusPlusTypes = ["void", "bool", "char", "char8_t", "char16_t", "char32_t", "wchar_t", "int", "short", "long", "signed", "unsigned", "float", "double"]

# print(myString)

def removeExtraSpaces(myString):

    for index in range(len(myString) - 3):
        if index > len(myString) - 3:
            break
        
        if ord(myString[index + 2]) == 9 or ord(myString[index + 2]) == 10 or ord(myString[index + 2]) == 13 or ord(myString[index + 2]) == 32:
            if DEBUG_MODE == True:
                print()
                print("index:                    " + str(index))
                print("range(len(myString)):     " + str(range(len(myString))))
                print("ord(myString[index + 2]): " + str(ord(myString[index + 2])))
                print()
                print(myString)
                print()
            secondIndex = 2
            while (ord(myString[index + secondIndex]) == 9 or ord(myString[index + secondIndex]) == 10 or ord(myString[index + secondIndex]) == 13 or ord(myString[index + secondIndex]) == 32):
                myString = myString[:index + 2] + myString[index + secondIndex:len(myString)]
                secondIndex += 1
                if DEBUG_MODE == True:
                    print(secondIndex)
                    print(myString)

    return myString



def formatFunctionDeclarationString(functionDeclarationString):

    index = 0

    while index < len(functionDeclarationString):
        if DEBUG_MODE == True:
            print(str(index) + "/" + str(len(functionDeclarationString)))

        if ord(functionDeclarationString[index]) == 40:
            functionDeclarationString = functionDeclarationString[:index + 1] + "\n\t  " + functionDeclarationString[index + 1:]

        if ord(functionDeclarationString[index]) == 44:
            if (functionDeclarationString[index + 1] == " "):
                functionDeclarationString = functionDeclarationString[:index] + "\n\t," + functionDeclarationString[index + 1:]
            else:
                functionDeclarationString = functionDeclarationString[:index] + "\n\t, " + functionDeclarationString[index + 1:]

            index += 2

        if ord(functionDeclarationString[index]) == 41:
            functionDeclarationString = functionDeclarationString[:index] + "\n" + functionDeclarationString[index:]

            break

        if DEBUG_MODE == True:
            print()
            print("index:                                 " + str(index))
            print("range(len(functionDeclarationString)): " + str(range(len(functionDeclarationString))))
            print("ord(functionDeclarationString[index]): " + str(ord(functionDeclarationString[index])))
            print(functionDeclarationString)
            print()

        index += 1

    return functionDeclarationString



def importCPlusPlusFile(filename):
    
    with open(filename, "r") as file:
        fileData = file.read()

    return fileData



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
                            functionDeclarationString += removeExtraSpaces(file.readline().strip()).strip()
                            if DEBUG_MODE == True:
                                print("functionDeclarationString")
                                print(functionDeclarationString)
                            if functionDeclarationString.find(")") != -1:
                                output.write(formatFunctionDeclarationString(removeExtraSpaces(functionDeclarationString)))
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