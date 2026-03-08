import os
 
# List all files and directories in the specified path
directory = 'C:/Users/DELL/OneDrive'

# Get the current working directory
contents = os.listdir(directory)

# Print the contents of the directory
print("Contents of the directory:", contents)