# p08_user_exception_run.py

class MemberNotFoundError(Exception):
    """ 회원을 찾을 수 없는 경우 발생 예외 """

def find_member(member_id:str):
    members = {"hong":"홍길동"}

    if member_id not in members:
        raise MemberNotFoundError(
            f"회원을 찾을 수 없습니다.:{member_id}"
        )
    return members[member_id]

try: 
    print(find_member("kim"))

except MemberNotFoundError as e:
    print (e)
