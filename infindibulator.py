# filename = "graphics_pipeline.cpp"

# with open(filename, 'r') as file
#     for line in file
#         print(line.strip())

myString = "GraphicsPipeline::GraphicsPipeline(VkDevice Device,\
                                   GLFWwindow* pWindow, VkRenderPass RenderPass,\
								   VkShaderModule vs, VkShaderModule fs,\
								   const SimpleMesh* pMesh,\
								   int NumImages,\
								   std::vector<BufferAndMemory>& UniformBuffers,\
								   int UniformDataSize,\
 bool DepthEnabled)"

lowerCase = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
upperCase = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
numeric = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
alphaNumeric = lowerCase + upperCase + numeric

print(myString)

firstOpenParenthesis = myString.find("(")
# print(firstOpenParenthesis)

numberOfCommasInMyString = myString.count(",")

def firstTry(myString):

    currentComma = myString.find(",")
    print(currentComma)
    myNewString = ""

    # if myString[currentComma + 2] == " ":
    #     while myString[currentComma + 2] == " ":
    #         myNewString = myNewString + myString[:currentComma + 1] + myString[currentComma + 2:]
    #         print(myNewString)


    # nextComma = myString.find(",", currentComma + 1, len(myString))

    while(currentComma != -1):
        print(currentComma)
        if (myString[currentComma + 2] == " "):
            print("Found a space character.")
            while myString[currentComma + 2] == " ":
                myString = myString[:currentComma + 1] + myString[currentComma + 2:]
                print(myString)

        if (ord(myString[currentComma + 2]) == 9):
            print("Found a tab character.")
            while ord(myString[currentComma + 2]) == 9:
                myString = myString[:currentComma] + myString[currentComma + 2:]
                print(myString)

        # if (ord(myString[currentComma + 2]) == 10):
        #     print("Found a tab character.")
        #     while ord(myString[currentComma + 2]) == 9:
        #         myString = myString[:currentComma + 1] + myString[currentComma + 2:]
        #         print(myString)

        currentComma = myString.find(",", currentComma + 2, len(myString))
        print(currentComma)
        print("currentComma + 2: ")
        print(ord(myString[currentComma + 2]))
        print("\n")

        print(myString)

# firstTry(myString)

def removeExtraSpaces(myString):

    for index in range(len(myString) - 3):
        if index > len(myString) - 3:
            break
        # if ord(myString[index + 2]) == 9 or ord(myString[index + 2]) == 13 or ord(myString[index + 2]) == 32:
        if myString[index + 2] not in alphaNumeric:
            print()
            print("index:                    " + str(index))
            print("range(len(myString)):     " + str(range(len(myString))))
            print("ord(myString[index + 2]): " + str(ord(myString[index + 2])))
            print()
            print(myString)
            print()
            secondIndex = 2
            while (ord(myString[index + secondIndex]) == 9 or ord(myString[index + 2]) == 13 or ord(myString[index + secondIndex]) == 32):
                myString = myString[:index + 2] + myString[index + secondIndex:len(myString)]
                secondIndex += 1
                print(secondIndex)

    print(myString)

    return myString

def formatFunctionDeclarationString(functionDeclarationString):

    myString = ""
    commaList = []

    index = 0

    # for index in range(len(functionDeclarationString)):
    while index < len(functionDeclarationString):
        print(str(index) + "/" + str(len(functionDeclarationString)))

        if ord(functionDeclarationString[index]) == 40:
            functionDeclarationString = functionDeclarationString[:index + 1] + "\n\t  " + functionDeclarationString[index + 1:]
            openParenthesis = index

            print()
            print("index:                                 " + str(index))
            print("range(len(functionDeclarationString)): " + str(range(len(functionDeclarationString))))
            print("ord(functionDeclarationString[index]): " + str(ord(functionDeclarationString[index])))
            print()

        if ord(functionDeclarationString[index]) == 44:
            functionDeclarationString = functionDeclarationString[:index] + "\n\t, " + functionDeclarationString[index + 2:]

            print()
            print("index:                                 " + str(index))
            print("range(len(functionDeclarationString)): " + str(range(len(functionDeclarationString))))
            print("ord(functionDeclarationString[index]): " + str(ord(functionDeclarationString[index])))
            print()

            print(functionDeclarationString)
            index += 2

        if ord(functionDeclarationString[index]) == 41:
            functionDeclarationString = functionDeclarationString[:index] + "\n" + functionDeclarationString[index:]

            print()
            print("index:                                 " + str(index))
            print("range(len(functionDeclarationString)): " + str(range(len(functionDeclarationString))))
            print("ord(functionDeclarationString[index]): " + str(ord(functionDeclarationString[index])))
            print()

            break

        index += 1

    return functionDeclarationString

print(formatFunctionDeclarationString(removeExtraSpaces(myString)))