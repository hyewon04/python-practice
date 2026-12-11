# member.py
# 회원 등록, 조회, 삭제, 전체 조회
# 함수 목록 단축키:ctrl + shift + o
members = []

# 회원 ID 삭제
def do_delete(user_id):
    """
        회원 아이디로 삭제 합니다. 
    """

    # 회원이 있는지 확인
    member = do_select_one(user_id)

    # 없다면 False
    if member is None:
        return False

    # 있다면 삭제
    members.remove(member)
    return True


# ID로 회원 조회
def do_select_one(user_id):
    """
        회원 아이디로 조회합니다.
        
        Args:
            user_id(str) : 회원 ID

        Returs:
            member : {}

    """
    # 전체 리스트 순회
    for member in members:

        # user_id가 있는지 찾는다. 
        # 리스트에 있다면 member, 없으면 None을 돌려준다. 
        if member['user_id'] == user_id:
            return member 
        else:
            return None


# 회원 등록
def do_save(user_id, name, email):
    """
        회원을 등록 합니다.
    
        Args:
            user_id(str) : 회원 ID
            name(str) : 이름
            email : 이메일

        Return:
            True : 등록 성공
            False : 등록 실패

    """
    # 기존 회원 ID 존재 확인
    for member in members:
        if member['user_id'] == user_id:
            return False

    # 회원 정보
    member = {
        "user_id": user_id,
        "name": name,
        "email": email
    }
	# 회원 정보(dict)를 member 리스트에 추가
    members.append(member)

    return True 

# 회원 전체 조회
def do_retrieve():
    """
    전체 회원 목록을 반환합니다.
    """
    return members.copy()

if __name__ == "__main__":
    print(f'members:{members}')
    is_saved01=do_save('pcwk01','이상무','jame@paran.com')
    is_saved02=do_save('pcwk02','이순희','jame02@paran.com')

    print(f'is_saved01:{is_saved01}')
    print(f'is_saved02:{is_saved02}')
    print(f'members:{do_retrieve()}')