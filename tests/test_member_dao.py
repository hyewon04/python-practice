# test_member_dao.py

import unittest
import time 
from pathlib import Path
from member.model.member import Member
from member.dao.member_dao import MemberDao


class TestMemberDao(unittest.TestCase):

    def setUp(self):
        # 테스트 마다 독립적으로 DAO, Member 생성
        print(" ")
        print("┌─────────────────────────────┐")
        print("│  setUp()                    │")
        print("└─────────────────────────────┘")
        # 테스트 데이터 피일 삭제
        file_path =Path(
            r"C:\AI_CAMP_20260921\01_PYTHON\WORKSPACE\member\data\members.json"
            )
        # 파일이 존재하면 삭제
        file_path.unlink(missing_ok=True)
        print("테스트 데이터 초기화: members.json")

        self.dao = MemberDao()
        self.member = Member(
                member_id ="pcwk99",
                name="이상무99",
                email="jame99@naver.com",
                role="ADMIN",
                password= "a123456789")

        self.member02 = Member(
                member_id ="pcwk02",
                name="이상무02",
                email="jame99@naver.com",
                role="ADMIN",
                password= "a123456789")

        self.member03 = Member(
                member_id ="pcwk03",
                name="이상무03",
                email="jame99@naver.com",
                role="ADMIN",
                password= "a123456789")

        # 메서드 실행 시간:
        self.start_time = time.perf_counter()

    # 비교를 위한 함수 정의
    def is_same_user(self, result_member:Member, member:Member):
        self.assertEqual(result_member.member_id,member.member_id)
        self.assertEqual(result_member.name,member.name)
        self.assertEqual(result_member.email,member.email)
        self.assertEqual(result_member.role,member.role)
        self.assertEqual(result_member.password,member.password)

    def test_member_not_found(self):
        """ LookupError 예외가 발생하면 성공 """
        with self.assertRaises(LookupError) as e:
            self.dao.do_select_one("UNKnown")
        message = str(e.exception)
        print("message:", message)


    @unittest.skip("skip test_update_member")
    def test_update_member(self):
        print("┌────────────────────────┐")
        print("│  test_update_member()  │")
        print("└────────────────────────┘")

        # 1. 회원 등록
        self.dao.do_save(self.member)
        self.assertEqual(self.dao.do_count(),1)

        # 2. 회원 단건 조회
        result_member = self.dao.do_select_one(self.member.member_id)
        self.assertIsNotNone(result_member)

        # 2.1 등록 VS 기초 member 비교
        self.is_same_user(result_member, self.member)

        # 3. 조회한 데이터 수정
        result_member.name = result_member.name +"_U"
        result_member.email = "jame_U@naver.com"
        result_member.role = "USER"
        result_member.password = result_member.password + "_U"

        # 4. 회원 수정
        flag = self.dao.do_update(result_member)
        self.assertEqual(flag,1)

        # 5. 수정한 데이터 조회
        up_result_member = self.dao.do_select_one(result_member.member_id)
        
        # 6. 비교
        self.is_same_user(result_member, up_result_member)


    # 등록부터 조회 비교까지
    @unittest.skip("skip test_add_and_get")
    def test_add_and_get(self):
        print("┌────────────────────┐")
        print("│ test_add_and_get() │")
        print("└────────────────────┘")

        # 여러 회원 등록

        # 1. 회원 1 등록
        flag = self.dao.do_save(self.member)
        self.assertEqual(flag,1)
        # 1.1 전체 회원수 조회
        count = self.dao.do_count()
        print("count:", count)
        self.assertEqual(count,1)

        # 2. 회원 2 등록
        flag = self.dao.do_save(self.member02)
        self.assertEqual(flag,1)
        # 2.1 전체 회원수 조회
        count = self.dao.do_count()
        print("count:", count)
        self.assertEqual(count,2)

        # 3. 회원 3 등록
        flag = self.dao.do_save(self.member03)
        self.assertEqual(flag,1)
        # 3.1 전체 회원수 조회
        count = self.dao.do_count()
        print("count:", count)
        self.assertEqual(count,3)

        # 1. 단건 조회
        result_member = self.dao.do_select_one(self.member.member_id)
        self.assertIsNotNone(result_member)
        # 비교  
        self.is_same_user(result_member)

        # 2. 단건 조회
        result_member02 = self.dao.do_select_one(self.member02.member_id)
        self.assertIsNotNone(result_member02)


    @unittest.skip("skip test_do_select_one ")
    def test_do_select_one(self):
        print("┌──────────────────────┐")
        print("│ test_do_select_one() │")
        print("└──────────────────────┘")

        # do_select_one확인을 위한 멤버 저장(do_save)
        flag = self.dao.do_save(self.member)
        self.assertEqual(flag,1)

        result_member = self.dao.do_select_one(self.member.member_id)
        print("result_member:\n", result_member)
        self.is_same_user(result_member)

    @unittest.skip("skip test_do_delete")
    def test_do_delete(self):
        print("┌──────────────────┐")
        print("│ test_do_delete() │")
        print("└──────────────────┘")

        # test_do_delete를 위한 데이터 저장(do_save)
        flag = self.dao.do_save(self.member)
        print("flag:",flag)
        self.assertEqual(flag,1)

        result_delete = self.dao.do_delete(self.member.member_id)
        print("result_delete:",result_delete)
        self.assertEqual(result_delete,1)
    

    @unittest.skip("skip test_do_save")
    def test_do_save(self):
        print("┌────────────────┐")
        print("│ test_do_save() │")
        print("└────────────────┘")

        flag = self.dao.do_save(self.member)
        print("flag:",flag)
        self.assertEqual(flag,1)

    def tearDown(self):
        # 테스트 마다 독립적으로 DAO, Member 생성
        print("┌─────────────────────────────┐")
        print("│  tearDown()                 │")
        print("└─────────────────────────────┘")

        # 메서드 종료 시간:
        elapsed = time.perf_counter() - self.start_time
        print(
            f"\n{self._testMethodName}"
            f"실행 시간: {elapsed:.6f}초"
        )

if __name__ == "__main__":
    unittest.main()