# add_data.py
f = open("C:/sunghee/Python/새파일2.txt", 'a')
for i in range(11, 20):
    data = f"{i}번째 줄입니다.\n"
    f.write(data)
f.close()
print("완료")