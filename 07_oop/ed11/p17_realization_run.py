# p17_realization_run.py
from abc import ABC, abstractclassmethod


class DaoInterface(ABC):
    @abstractclassmethod
    def do_save(self,dto):
        pass

class MemberDao(DaoInterface):

    def do_save(self, dto):
        print("회원 저장:", dto)
        return 1

dao = MemberDao()
dao.do_save("홍길동")