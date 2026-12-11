from member_service import (
    load_members,
    register_member,
    save_members
)

def main():
    members = load_members()
    print(f'members: {members}')

    result = register_member(members,"pcwk04","이상무4")
    print(f'result: {result}')
    print(f'members: {members}')

    if result == True:
        save_members(members)
        print("회원 등록 완료")
    else:
        print("이미 등록된 회원입니다.")

    print("===회원 목록===")
    for member in members:
        print(member)


if __name__ == "__main__":
    main()