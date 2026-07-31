# error_make.py
class MyError(Exception):
    def __str__(self):
        return "허용되지 않는 별명입니다."

def say_nick(nick):
    if nick == '보몽가':
        raise MyError()
    print(nick)
try:
    say_nick("치이카와")
    say_nick("하치와레")
    say_nick("보몽가")
except MyError as e:
    print(e)
    # print("허용되지 않는 별명입니다.")


