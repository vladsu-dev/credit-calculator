import argparse
import math


class LoanArgumentParser(argparse.ArgumentParser):
    """Report bad command-line syntax as a calculation error."""

    def error(self, message):
        print("Incorrect parameters")
        raise SystemExit(1)


def format_duration(months):
    years, remaining_months = divmod(months, 12)
    parts = []

    if years:
        parts.append(f"{years} year" + ("" if years == 1 else "s"))
    if remaining_months:
        parts.append(
            f"{remaining_months} month" + ("" if remaining_months == 1 else "s")
        )

    return " and ".join(parts)


def ceil_money(value):
    return math.ceil(round(value, 9))


def main():
    parser = LoanArgumentParser(add_help=False)
    parser.add_argument("--payment", type=float)
    parser.add_argument("--principal", type=float)
    parser.add_argument("--periods", type=float)
    parser.add_argument("--interest", type=float)
    args = parser.parse_args()

    # One of these three parameters must be missing: it is what we calculate.
    missing = sum(
        value is None for value in (args.payment, args.principal, args.periods)
    )
    valid = (
        args.interest is not None
        and args.interest >= 0
        and missing == 1
        and all(
            value is None or value > 0
            for value in (args.payment, args.principal, args.periods)
        )
        and (args.periods is None or args.periods.is_integer())
    )

    if not valid:
        print("Incorrect parameters")
        return

    monthly_rate = args.interest / 12 / 100
    periods = int(args.periods) if args.periods is not None else None

    if args.payment is None:
        if monthly_rate == 0:
            payment = ceil_money(args.principal / periods)
        else:
            growth = (1 + monthly_rate) ** periods
            payment = ceil_money(
                args.principal * monthly_rate * growth / (growth - 1)
            )
        print(f"Your monthly payment = {payment}!")
    elif args.principal is None:
        if monthly_rate == 0:
            principal = math.floor(round(args.payment * periods, 9))
        else:
            growth = (1 + monthly_rate) ** periods
            principal = math.floor(
                round(
                    args.payment * (growth - 1) / (monthly_rate * growth), 9
                )
            )
        print(f"Your loan principal = {principal}!")
    else:
        if args.payment <= monthly_rate * args.principal:
            print("Incorrect parameters")
            return
        if monthly_rate == 0:
            months = ceil_money(args.principal / args.payment)
        else:
            months = ceil_money(
                math.log(
                    args.payment / (args.payment - monthly_rate * args.principal)
                )
                / math.log(1 + monthly_rate)
            )
        print(f"It will take {format_duration(months)} to repay this loan!")


if __name__ == "__main__":
    main()
