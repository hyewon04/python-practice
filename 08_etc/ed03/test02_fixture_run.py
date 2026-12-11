# test02_fixture_run.py

import unittest


class TestFixture(unittest.TestCase):

    def setUpClass():
        print("***setUpClass***")

    def setUp(self):
        print("=== 테스트 준비 ===>")

    def tearDown(self):
        print("<=== 테스트 정리 ===")

    def test_one(self):
        print("--- 첫 번째 테스트 ---")
        self.assertTrue(True)

    def test_two(self):
        print("--- 두 번째 테스트 ---")
        self.assertEqual(10,10)

    def tearDownClass():
        print("***tearDownClass***")



if __name__ == "__main__":
    unittest.main()