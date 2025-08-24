# Program to read from one file and write a modified version to another

# Input and output file names
input_file = "input.txt"
output_file = "output.txt"

# Open the input file in read mode
with open(input_file, "r") as infile:
    content = infile.read()   # Read the entire content of the file

# Modify the content (example: convert text to uppercase)
modified_content = content.upper()

# Open the output file in write mode and save modified content
with open(output_file, "w") as outfile:
    outfile.write(modified_content)

print("File has been modified and written to", output_file)