# readline_test.py
f = open("C:/sunghee/Python/새파일2.txt", 'r')
while True:
    line = f.readline()
    if not line:break
    print(line)
f.close()