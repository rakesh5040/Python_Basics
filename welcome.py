my_file = open('resources/sample.txt')

content= my_file.read()
print(content)
print("-"*100)
my_file.seek(0)
data = my_file.read()
print(data)