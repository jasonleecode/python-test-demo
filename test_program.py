#!/usr/bin/env python3
"""
Python 测试程序示例
作者：贾维斯 (Jarvis)
"""

import unittest
import random
from datetime import datetime


class MathOperations:
    """简单的数学运算类"""

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def subtract(a, b):
        return a - b

    @staticmethod
    def multiply(a, b):
        return a * b

    @staticmethod
    def divide(a, b):
        if b == 0:
            raise ValueError("除数不能为零")
        return a / b


class TestMathOperations(unittest.TestCase):
    """数学运算测试类"""

    def setUp(self):
        """测试前准备"""
        self.math = MathOperations()

    def test_add(self):
        """测试加法"""
        self.assertEqual(self.math.add(2, 3), 5)
        self.assertEqual(self.math.add(-1, 1), 0)
        self.assertEqual(self.math.add(0, 0), 0)

    def test_subtract(self):
        """测试减法"""
        self.assertEqual(self.math.subtract(5, 3), 2)
        self.assertEqual(self.math.subtract(1, 1), 0)
        self.assertEqual(self.math.subtract(0, 5), -5)

    def test_multiply(self):
        """测试乘法"""
        self.assertEqual(self.math.multiply(3, 4), 12)
        self.assertEqual(self.math.multiply(-2, 3), -6)
        self.assertEqual(self.math.multiply(0, 100), 0)

    def test_divide(self):
        """测试除法"""
        self.assertEqual(self.math.divide(10, 2), 5)
        self.assertEqual(self.math.divide(7, 2), 3.5)
        with self.assertRaises(ValueError):
            self.math.divide(1, 0)


class TestRandom(unittest.TestCase):
    """随机数测试"""

    def test_random_range(self):
        """测试随机数范围"""
        for _ in range(100):
            num = random.randint(1, 100)
            self.assertGreaterEqual(num, 1)
            self.assertLessEqual(num, 100)


def print_header():
    """打印程序头部信息"""
    print("=" * 50)
    print("   Python 测试程序")
    print("   作者：贾维斯 (Jarvis)")
    print(f"   时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    print()


def run_demo():
    """运行演示"""
    print("【演示】数学运算示例：")
    math = MathOperations()
    print(f"  10 + 5 = {math.add(10, 5)}")
    print(f"  10 - 5 = {math.subtract(10, 5)}")
    print(f"  10 × 5 = {math.multiply(10, 5)}")
    print(f"  10 ÷ 5 = {math.divide(10, 5)}")
    print()


if __name__ == "__main__":
    print_header()
    run_demo()

    print("【运行单元测试】")
    print("-" * 50)
    unittest.main(verbosity=2, exit=False)
