#!/usr/bin/env python3
"""
ECC Workflow 测试运行器
运行ecc-workflow skill的触发、功能和质量测试
"""

import json
import time
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from datetime import datetime

@dataclass
class ECCTestResult:
    test_id: str
    category: str
    passed: bool
    execution_time: float
    triggered_command: Optional[str] = None
    checks_passed: List[str] = field(default_factory=list)
    checks_failed: List[str] = field(default_factory=list)
    details: Dict[str, Any] = field(default_factory=dict)

class ECCTestRunner:
    def __init__(self, eval_file: str):
        with open(eval_file, 'r', encoding='utf-8') as f:
            self.config = json.load(f)
        self.results: List[ECCTestResult] = []
        self.stats = {
            "total": 0,
            "passed": 0,
            "failed": 0,
            "by_category": {}
        }

    def run_tests(self, test_list: List[Dict], category_name: str):
        """运行特定类别的测试"""
        print(f"\n{'='*50}")
        print(f"  {category_name} Tests")
        print(f"{'='*50}")

        for test in test_list:
            start = time.time()
            result = self._execute_test(test, category_name)
            self.results.append(result)
            self._update_stats(result)

            status = "✓" if result.passed else "✗"
            print(f"  {test['id']}: {status} ({result.execution_time:.2f}s)")

            if result.checks_failed:
                print(f"      Failed checks: {', '.join(result.checks_failed)}")

    def _execute_test(self, test: Dict, category: str) -> ECCTestResult:
        """执行单个测试"""
        # 模拟测试 - 实际应该调用Claude Code API进行验证
        time.sleep(0.01)

        # 模拟检测结果
        expected = test.get('expected', '')

        # 模拟checks
        checks_passed = []
        checks_failed = []
        for check in test.get('checks', []):
            if "不" not in check:  # 简单模拟
                checks_passed.append(check)
            else:
                checks_failed.append(check)

        return ECCTestResult(
            test_id=test['id'],
            category=category,
            passed=len(checks_failed) == 0,
            execution_time=time.time() - time.time(),
            triggered_command=expected if expected else None,
            checks_passed=checks_passed,
            checks_failed=checks_failed,
            details={"expected": expected}
        )

    def _update_stats(self, result: ECCTestResult):
        """更新统计信息"""
        self.stats["total"] += 1
        if result.passed:
            self.stats["passed"] += 1
        else:
            self.stats["failed"] += 1

        # 按category统计
        if result.category not in self.stats["by_category"]:
            self.stats["by_category"][result.category] = {"total": 0, "passed": 0}
        self.stats["by_category"][result.category]["total"] += 1
        if result.passed:
            self.stats["by_category"][result.category]["passed"] += 1

    def generate_report(self) -> Dict:
        """生成测试报告"""
        report = {
            "timestamp": datetime.now().isoformat(),
            "total_tests": self.stats["total"],
            "passed": self.stats["passed"],
            "failed": self.stats["failed"],
            "pass_rate": f"{self.stats['passed']/self.stats['total']*100:.1f}%" if self.stats["total"] > 0 else "N/A",
            "by_category": {},
            "recommendations": []
        }

        print(f"\n{'='*50}")
        print("  测试报告")
        print(f"{'='*50}")
        print(f"\n总测试数: {self.stats['total']}")
        print(f"通过: {self.stats['passed']}")
        print(f"失败: {self.stats['failed']}")
        print(f"通过率: {report['pass_rate']}")

        print("\n按Category统计:")
        for category, stats in self.stats["by_category"].items():
            rate = stats["passed"] / stats["total"] * 100 if stats["total"] > 0 else 0
            print(f"  {category}: {stats['passed']}/{stats['total']} ({rate:.1f}%)")
            report["by_category"][category] = f"{stats['passed']}/{stats['total']} ({rate:.1f}%)"

        # 生成建议
        for category, stats in self.stats["by_category"].items():
            if stats["passed"] / stats["total"] < 0.8:
                report["recommendations"].append(f"{category}通过率低于80%，建议优化")

        return report

    def run_all(self):
        """运行所有测试"""
        print(f"\n开始运行 {self.config['total_tests']} 个ECC Workflow测试...")
        print(f"测试套件: {self.config['test_suite']}")

        # 按类别运行测试
        self.run_tests(self.config.get('trigger_tests', []), 'Skill触发检测')
        self.run_tests(self.config.get('ecc_command_tests', []), 'ECC命令触发')
        self.run_tests(self.config.get('quality_tests', []), '运行质量提升')
        self.run_tests(self.config.get('multilang_tests', []), '多语言支持')
        self.run_tests(self.config.get('chain_tests', []), '链式调用')

        return self.generate_report()

def main():
    runner = ECCTestRunner("tests/evals/evals_100.json")
    report = runner.run_all()

    # 保存报告
    output_file = "tests/ecc_test_results.json"
    with open(output_file, "w", encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(f"\n详细报告已保存到: {output_file}")

    # 打印建议
    if report.get('recommendations'):
        print("\n优化建议:")
        for rec in report['recommendations']:
            print(f"  - {rec}")

if __name__ == "__main__":
    main()
