print_file= open("Codingal.txt", 'r')

print(print_file.read())
print_file.close()

write_file= open("Codingal.txt", 'w')
print('\n Write mode \n')
write_file.write("Hi I am Prasanna and I am 12 years old")
write_file.close()

file= open("Codingal.txt", 'a')
file.write("\n Append mode")
file.write("Hi! I am Prasanna and I am 12 years old.")
file.close()