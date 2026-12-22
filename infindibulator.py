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
        if ord(myString[index + 2]) == 9 or ord(myString[index + 2]) == 13 or ord(myString[index + 2]) == 32:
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

    for index in range(len(functionDeclarationString)):    

        if ord(functionDeclarationString[index]) == 40:
            # myString = functionDeclarationString[:index + 1] + "\n" + functionDeclarationString[index + 1:]
            openParenthesis = index

            print()
            print("index:                                 " + str(index))
            print("range(len(functionDeclarationString)): " + str(range(len(functionDeclarationString))))
            print("ord(functionDeclarationString[index]): " + str(ord(functionDeclarationString[index])))
            print()

        if ord(functionDeclarationString[index]) == 44:
            functionDeclarationString = functionDeclarationString[:index] + "\n" + functionDeclarationString[index:]

            # commaList.insert(0, index)
            print()
            # print("commaList: ")
            # print(commaList)
            print("index:                                 " + str(index))
            print("range(len(functionDeclarationString)): " + str(range(len(functionDeclarationString))))
            print("ord(functionDeclarationString[index]): " + str(ord(functionDeclarationString[index])))
            print()

            print(functionDeclarationString)
    
    print(functionDeclarationString)

    # for element in commaList:
    #     functionDeclarationString = functionDeclarationString[element:] + "\n" + functionDeclarationString[:element]
    #     print(functionDeclarationString)


formatFunctionDeclarationString(removeExtraSpaces(myString))