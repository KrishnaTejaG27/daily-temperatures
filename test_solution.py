from solution import Solution


def test_example():
    solution = Solution()
    assert solution.dailyTemperatures([73,74,75,71,69,72,76,73]) == [1,1,4,2,1,1,0,0]


def test_increasing():
    solution = Solution()
    assert solution.dailyTemperatures([30,40,50,60]) == [1,1,1,0]


def test_decreasing():
    solution = Solution()
    assert solution.dailyTemperatures([60,50,40,30]) == [0,0,0,0]


def test_same_temperature():
    solution = Solution()
    assert solution.dailyTemperatures([70,70,70]) == [0,0,0]


def test_single_day():
    solution = Solution()
    assert solution.dailyTemperatures([100]) == [0]


if __name__ == "__main__":
    test_example()
    test_increasing()
    test_decreasing()
    test_same_temperature()
    test_single_day()

    print("All tests passed!")
