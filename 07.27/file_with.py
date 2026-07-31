#file_with
with open("foo.txt", "w") as f:
    f.write("Life is too short, you need python")
    print(f.closed)
print(f.closed)