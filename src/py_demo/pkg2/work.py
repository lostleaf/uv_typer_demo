from ..pkg.tester import Tester


class Work:
    def test_add(self, a: int, b: int) -> int:
        tester = Tester()
        return tester.add(a, b)