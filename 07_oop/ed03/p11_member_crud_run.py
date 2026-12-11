# p11_member_crud_run.py

class Member:
    def __init__(self, member_id, name, email, reg_date, password, role="USER"):

        if not member_id.strip():
            raise ValueError("회원ID는 필수입니다.")

        if not name.strip():
            raise ValueError("이름은 필수입니다.")

        if "@" not in email:
            raise ValueError("이메일 형식이 올바르지 않습니다.")

        self.member_id = member_id
        self.name = name
        self.email = email
        self.reg_date = reg_date
        self.role = role
        self.password = password

    def show_info(self):
        print(
            f"{self.member_id}/{self.name}/{self.email}/{self.reg_date}/{self.role}/{self.password}"
             )

# 회원 추가
def do_save(members,add_member):
    # 기존 회원 존재 -> 0 / 회원 등록 성공 -> 1 을 각각 반환 
    # 기존 회원 중 member_id가 동일한 회원 filter
    for member in members:
        if member.member_id == add_member.member_id:
            print('기존 회원 ID가 존재 합니다.\n등록 불가')
            return 0 

    # 회원 등록 
    members.append(add_member)
    return 1 

# 회원 조회
def do_retrieve(members):

    for member in members:
        member.show_info()

# 회원 삭제
def do_delete(members,member_id):

    # 회원이 있는지 확인하고 있다면 삭제
    for index, member in enumerate(members):
        # print(index, member.show_info())
        if member.member_id == member_id:
            del members[index]
            return 1

    return 0

# 회원 단건 조회
def do_select_one(members, member_id):

    for member in members:
        if member.member_id == member_id:
            return member

    return None

# 회원 수정
def do_update(members, mod_member):
    # 수정 회원 찾기 
    # 있으면 수정, 없으면 return 0
    existing_member = do_select_one(members, mod_member.member_id)

    if existing_member is None:
        return 0 

    # 수정
    existing_member.name = mod_member.name
    existing_member.email = mod_member.email
    existing_member.role = mod_member.role
    existing_member.password = mod_member.password

    return 1


def main():
    members = [
        Member("user01", "이상무", "jame9@naver.com", "2026-10-19","USER", "4321a"),
        Member("user02", "이영희", "jame8@naver.com", "2026-10-20","USER", "4321a"),
        Member("user03", "김철수", "jame7@naver.com", "2026-10-21","USER", "4321a")
    ]

    new_member =  Member(
        "user13", "김철수11", "jame11@naver.com", "2026-10-21","USER", "4321a"
    )

    flag = do_save(members, new_member)

    if flag == 1:
        print("회원 등록 성공")
    else:
        print("회원 등록 실패")

    print("=== 전체회원 ===")
    do_retrieve(members)

    flag = do_delete(members,"user01")

    if flag == 1:
        print("회원 삭제")
    else:
        print("회원 삭제 실패")

    print("=== 전체회원 ===")
    do_retrieve(members)

    print("=== 단건 조회 ===")
    one_member = do_select_one(members = members, member_id="user03")
    one_member.show_info()

    # 수정
    
    mod_member = Member(
                "user03", "김철수_U", "jame7_U@naver.com", "2026-10-21","ADMIN", "4321aU"
    )

    print("=== 회원 수정 ===")
    flag = do_update(members, mod_member)

    if flag == 1:
        print("수정 성공")
    else:
        print("수정 실패")

    print("=== 전체회원 ===")
    do_retrieve(members)

if __name__ == "__main__":
    main()