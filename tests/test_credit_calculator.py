import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "credit_calculator.py"


def run(*args):
    result = subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout.strip()


class CreditCalculatorTests(unittest.TestCase):
    def test_differentiated_payments(self):
        expected = "\n".join(
            [f"Month {month}: payment is {payment}" for month, payment in enumerate(
                [108334, 107500, 106667, 105834, 105000, 104167, 103334, 102500, 101667, 100834], 1
            )]
            + ["", "Overpayment = 45837"]
        )
        self.assertEqual(
            run("--type=diff", "--principal=1000000", "--periods=10", "--interest=10"),
            expected,
        )

    def test_annuity_payment(self):
        self.assertEqual(
            run("--type=annuity", "--principal=1000000", "--periods=60", "--interest=10"),
            "Your annuity payment = 21248!\nOverpayment = 274880",
        )

    def test_annuity_principal(self):
        self.assertEqual(
            run("--type=annuity", "--payment=8722", "--periods=120", "--interest=5.6"),
            "Your loan principal = 800018!\nOverpayment = 246622",
        )

    def test_annuity_periods(self):
        self.assertEqual(
            run("--type=annuity", "--principal=500000", "--payment=23000", "--interest=7.8"),
            "It will take 2 years to repay this loan!\nOverpayment = 52000",
        )

    def test_second_differentiated_example(self):
        first_lines = [
            "Month 1: payment is 65750",
            "Month 2: payment is 65344",
            "Month 3: payment is 64938",
            "Month 4: payment is 64532",
            "Month 5: payment is 64125",
        ]
        lines = run("--type=diff", "--principal=500000", "--periods=8", "--interest=7.8").splitlines()
        self.assertEqual(lines[:5], first_lines)
        self.assertEqual(lines[-1], "Overpayment = 14628")

    def test_invalid_parameters(self):
        cases = [
            [],
            ["--principal=1000000", "--periods=60", "--interest=10"],
            ["--type=diff", "--principal=1000000", "--interest=10", "--payment=100000"],
            ["--type=diff", "--principal=1000000", "--payment=104000"],
            ["--type=annuity", "--principal=100000", "--payment=10400", "--periods=8"],
            ["--type=annuity", "--principal=1000000", "--payment=104000"],
            ["--type=diff", "--principal=30000", "--periods=-14", "--interest=10"],
        ]
        for args in cases:
            with self.subTest(args=args):
                self.assertEqual(run(*args), "Incorrect parameters")


if __name__ == "__main__":
    unittest.main()
