import os
a = os.listdir("dir")

# print(a)
# print(os.getcwd())
# print(os.path.exists("harry"))

# Get the current working directory
current_dir = os.getcwd()
print("Current directory:", current_dir)

#create a new directory
os.mkdir("new_directory") # creates only one level of directory
os.makedirs("path/to/new_directory") #create nested directory

#change the current directory
os.chdir("new_directory")

# list files adn directories in a directory 
files = os.listdir(".") # "." represents current directory
print("Files in current diretory: ", files)

# remove a file or directory

os.remove("my_file.txt")
os.rmdir("new_directory") #remove empty directory
# shutil.rmtree("path/to/new_directory") # remove non-empty direc