# write_data
f = open("C:/sunghee/Python/새파일2.txt", 'w') # 파일저장 경로 지정
for i in range(1, 11):
    data = f"{i}번째 줄입니다.\n"
    f.write(data)
f.close()
