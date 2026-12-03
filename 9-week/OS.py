

import os

# Main Current Working Directory
print(os.getcwd())

# You can also change your current directory:
os.chdir("\\Users\\RPC\\Desktop")

print(os.getcwd())

# List everything inside a folder:

files = os.listdir(".")

for file in files:
    print(file)
# Create a folder: 
    # os.mkdir("my_folder")
os.makedirs("subfoldertest\\subsubfoldertest")

# os.rmdir("my_folder") delete a folder 
# os.rmovedirs("my_folder") delete a folder 
# Be careful: rmdir() only deletes empty directories.!_!

print(os.path.join("C:\\Users\\RPC\\Desktop", "my_folder")) # Join paths together

# os.path.getsize("main.py") =>     get the size of a file in bytes
# os.path.getmtime("main.py") =>   get the last modified time of a file
# os.path.abspath("main.py") =>  get the absolute path of a file
# os.path.basename("/home/user/main.py") => get the base name of a file
# os.path.dirname("/home/user/main.py") => get the directory name of a file