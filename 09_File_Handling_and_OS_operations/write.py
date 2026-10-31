#write to a fie called john Doe.txt
#It should contain data about John Doe

# f = open("John Doe.txt", "w")

# string = '''
# John Doe is a nice guy. He lives in Nyc and he works with python His 
# facourite package is Pandas
# '''

# f.write(string)
# f.close()


# append in file
 
f = open("John Doe.txt", "a")

string = '''
John Doe initially lived in Phoenix, Arizone. He is a very nice guyy
'''

f.write(string)

f.close()