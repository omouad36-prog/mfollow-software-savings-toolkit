"""Calculate a first-year subscription budget using user-entered prices."""
from decimal import Decimal, ROUND_HALF_UP
import argparse


def estimate(monthly, seats=1, discount=0, eligible_months=12, fees=0):
    monthly, discount, fees = map(lambda x: Decimal(str(x)), (monthly, discount, fees))
    if not all(x.is_finite() for x in (monthly, discount, fees)) or monthly < 0 or fees < 0 or not 0 <= discount <= 100 or not isinstance(seats, int) or seats < 1 or not isinstance(eligible_months, int) or not 0 <= eligible_months <= 12:
        raise ValueError('Use nonnegative prices, positive whole seats, 0–100% discount and 0–12 whole eligible months.')
    base = monthly * seats * 12
    saving = monthly * seats * eligible_months * discount / 100
    q = lambda n: n.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    return {'regular_year': q(base), 'estimated_savings': q(saving), 'first_year': q(base-saving+fees), 'renewal_year_excluding_fees': q(base)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('monthly', help='Monthly equivalent price per seat or site, in one consistent currency')
    parser.add_argument('--seats', type=int, default=1)
    parser.add_argument('--discount', default=0, help='Verified percentage, or 0 if unknown')
    parser.add_argument('--eligible-months', type=int, default=12)
    parser.add_argument('--fees', default=0, help='Other first-year costs, including any estimated tax')
    args = parser.parse_args()
    try:
        for key, value in estimate(**vars(args)).items():
            print(f'{key}: {value:.2f}')
    except (ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
