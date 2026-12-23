# filename = "graphics_pipeline.cpp"

# with open(filename, 'r') as file
#     for line in file
#         print(line.strip())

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

print(myString)

def removeExtraSpaces(myString):

    for index in range(len(myString) - 3):
        if index > len(myString) - 3:
            break
        
        if ord(myString[index + 2]) == 9 or ord(myString[index + 2]) == 13 or ord(myString[index + 2]) == 32:
            # print()
            # print("index:                    " + str(index))
            # print("range(len(myString)):     " + str(range(len(myString))))
            # print("ord(myString[index + 2]): " + str(ord(myString[index + 2])))
            # print()
            # print(myString)
            # print()
            secondIndex = 2
            while (ord(myString[index + secondIndex]) == 9 or ord(myString[index + secondIndex]) == 13 or ord(myString[index + secondIndex]) == 32):
                myString = myString[:index + 2] + myString[index + secondIndex:len(myString)]
                secondIndex += 1
                # print(secondIndex)
                # print(myString)

    print(myString)

    return myString

def formatFunctionDeclarationString(functionDeclarationString):

    index = 0

    while index < len(functionDeclarationString):
        # print(str(index) + "/" + str(len(functionDeclarationString)))

        if ord(functionDeclarationString[index]) == 40:
            functionDeclarationString = functionDeclarationString[:index + 1] + "\n\t  " + functionDeclarationString[index + 1:]

        if ord(functionDeclarationString[index]) == 44:
            if (functionDeclarationString[index + 2] == " "):
                functionDeclarationString = functionDeclarationString[:index] + "\n\t," + functionDeclarationString[index + 2:]
            else:
                functionDeclarationString = functionDeclarationString[:index] + "\n\t, " + functionDeclarationString[index + 2:]

            index += 2

        if ord(functionDeclarationString[index]) == 41:
            functionDeclarationString = functionDeclarationString[:index] + "\n" + functionDeclarationString[index:]

            break

            # print()
            # print("index:                                 " + str(index))
            # print("range(len(functionDeclarationString)): " + str(range(len(functionDeclarationString))))
            # print("ord(functionDeclarationString[index]): " + str(ord(functionDeclarationString[index])))
            # print()

        index += 1

    return functionDeclarationString

print(formatFunctionDeclarationString(removeExtraSpaces(myString)))