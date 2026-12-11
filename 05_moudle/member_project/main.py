import member

# 회원 등록
def do_save():
    print(f'do_save()')

    is_saved = member.do_save('pcwk01','이상무','jame@paran.com')
    if is_saved == True:
        print('등록 성공')
    else:
        print('등록 실패')

    print(f'등록 회원 조회: {member.do_retrieve()}')

# ID로 회원 조회
def do_select_one():
    print(f'do_select_one()')

    member_data = member.do_select_one('pcwk01')

    if member_data is None:
        print('조회 실패')
    else:
        print('단건 조회 성공')

    print(f'member_data:{member_data}')

# 회원 ID 삭제
def do_delete():
    print(f'do_delete()')

    is_deleted = member.do_delete('pcwk01')

    if is_deleted == True:
        print('삭제 성공')
    else:
        print('삭제 실패')

    # 전체 데이터 조회
    print(f'삭제 이후 데이터:{member.do_retrieve()}')


def main():
    """
        프로그램의 시작점
    """
    print(f'main()')

    do_save()       # 등록
    do_select_one() # 단건 조회
    do_delete()     # 단건 삭제

# 이 파일을 실행하면 바로 main()함수를 호출 
if __name__ == "__main__":
    main()