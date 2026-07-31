# generator2_listcomphrehension

import time

def longtime_job():
    print("job start")
    time.sleep(1) # 1초 지연: 실제로는 데이터베이스 조회, 파일 처리 등을 시뮬레이션
    return "done"

# list comphrehension: 5번의 작업을 모두 실행해서 리스트로 만든다.
# list_job = [longtime_job() for i in range(5)]
# print(list_job[0])

gen_job = (longtime_job() for i in range(5))
print(next(gen_job))