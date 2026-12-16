import argparse
import math


class LoanArgumentParser(argparse.ArgumentParser):
    """Report malformed command-line arguments as a calculation error."""

    def error(self, message):
        print("Incorrect parameters")
        raise SystemExit(1)


def format_duration(months):
    """Convert a number of months to readable years and months."""
    years, remaining_months = divmod(months, 12)
    parts = []

    if years:
        parts.append(f"{years} year" + ("" if years == 1 else "s"))
    if remaining_months:
        parts.append(
            f"{remaining_months} month"
            + ("" if remaining_months == 1 else "s")
        )

    return " and ".join(parts)


def ceil_money(value):
    """Round a monetary value up, ignoring insignificant float noise."""
    return math.ceil(round(value, 9))


def floor_money(value):
    """Round a monetary value down, ignoring insignificant float noise."""
    return math.floor(round(value, 9))


def print_invalid():
    print("Incorrect parameters")


def calculate_annuity(args, monthly_rate):
    provided = (
        args.principal,
        args.payment,
        args.periods,
    )

    # Exactly one of principal, payment, and periods is unknown.
    if sum(value is not None for value in provided) != 2:
        print_invalid()
        return

    if args.payment is None:
        if monthly_rate == 0:
            payment = ceil_money(args.principal / int(args.periods))
        else:
            growth = (1 + monthly_rate) ** int(args.periods)
            payment = ceil_money(
                args.principal * monthly_rate * growth / (growth - 1)
            )

        print(f"Your annuity payment = {payment}!")
        overpayment = round(payment * int(args.periods) - args.principal)
        print(f"Overpayment = {overpayment}")

    elif args.principal is None:
        if monthly_rate == 0:
            principal = round(args.payment * int(args.periods))
        else:
            growth = (1 + monthly_rate) ** int(args.periods)
            principal = floor_money(
                args.payment * (growth - 1) / (monthly_rate * growth)
            )

        print(f"Your loan principal = {principal}!")
        overpayment = round(args.payment * int(args.periods) - principal)
        print(f"Overpayment = {overpayment}")

    else:
        if args.payment <= monthly_rate * args.principal:
            print_invalid()
            return

        if monthly_rate == 0:
            months = ceil_money(args.principal / args.payment)
        else:
            months = ceil_money(
                math.log(
                    args.payment
                    / (args.payment - monthly_rate * args.principal)
                )
                / math.log(1 + monthly_rate)
            )

        print(f"It will take {format_duration(months)} to repay this loan!")
        overpayment = round(args.payment * months - args.principal)
        print(f"Overpayment = {overpayment}")


def calculate_differentiated(args, monthly_rate):
    # A differentiated payment cannot be combined with an unknown payment,
    # periods, or principal, and --payment itself is not accepted.
    if (
        args.principal is None
        or args.periods is None
        or args.payment is not None
    ):
        print_invalid()
        return

    periods = int(args.periods)
    total_paid = 0

    for month in range(1, periods + 1):
        payment = ceil_money(
            args.principal / periods
            + monthly_rate
            * (args.principal - args.principal * (month - 1) / periods)
        )
        total_paid += payment
        print(f"Month {month}: payment is {payment}")

    print()
    print(f"Overpayment = {round(total_paid - args.principal)}")


def main():
    parser = LoanArgumentParser(add_help=False)
    parser.add_argument("--type", type=str)
    parser.add_argument("--principal", type=float)
    parser.add_argument("--payment", type=float)
    parser.add_argument("--periods", type=float)
    parser.add_argument("--interest", type=float)
    args = parser.parse_args()

    numeric = (args.principal, args.payment, args.periods)

    valid = (
        args.type in ("annuity", "diff")
        and args.interest is not None
        and args.interest >= 0
        and all(value is None or value > 0 for value in numeric)
        and (args.periods is None or args.periods.is_integer())
    )

    if not valid:
        print_invalid()
        return

    monthly_rate = args.interest / 12 / 100

    if args.type == "annuity":
        calculate_annuity(args, monthly_rate)
    else:
        calculate_differentiated(args, monthly_rate)


if __name__ == "__main__":
    main()
