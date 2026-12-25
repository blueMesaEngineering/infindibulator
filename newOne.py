txt = "void GraphicsPipeline::CreateDescriptorSets(const SimpleMesh* pMesh, int NumImages,\
											std::vector<BufferAndMemory>& UniformBuffers, \
											int UniformDataSize)"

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
newArray = newArray[:closeParenthesis] + "\n" + newArray[closeParenthesis:]

print(newArray)
print()
