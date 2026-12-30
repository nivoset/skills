"""Conservative population bound for identical, concurrent emitters. Python 3."""
import argparse
import json
from fractions import Fraction
from math import ceil


def estimate(rate, lifetime, burst=0, interval=None, sources=1, cap=None):
    """Assume uniform rate, periodic or single bursts and a half-open live interval."""
    rate, lifetime = Fraction(str(rate)), Fraction(str(lifetime))
    if interval is not None:
        interval = Fraction(str(interval))
        if interval <= 0:
            raise ValueError("burst interval must be positive")
    if rate < 0 or lifetime <= 0:
        raise ValueError("rate must be nonnegative and maximum lifetime positive")
    if not isinstance(sources, int) or sources < 1 or not isinstance(burst, int) or burst < 0:
        raise ValueError("use positive integer sources and nonnegative integer burst")
    if cap is not None and (not isinstance(cap, int) or cap < 0):
        raise ValueError("pool cap must be a nonnegative integer")
    steady = ceil(rate * lifetime)
    bursts = (ceil(lifetime / interval) if interval else 1) if burst else 0
    peak = sources * (steady + bursts * burst)
    return dict(steady_per_source=steady, overlapping_bursts_per_source=bursts,
                peak_bound=peak, pool_cap=cap,
                possible_shortfall=None if cap is None else max(0, peak-cap))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rate", required=True, help="uniform particles per second per source")
    parser.add_argument("--lifetime", required=True, help="maximum lifetime in seconds")
    parser.add_argument("--burst", type=int, default=0, help="particles per burst")
    parser.add_argument("--interval", help="minimum seconds between bursts, omit for a single burst")
    parser.add_argument("--sources", type=int, default=1, help="maximum simultaneous sources")
    parser.add_argument("--cap", type=int, help="shared pool capacity")
    args = parser.parse_args()
    try:
        print(json.dumps(estimate(**vars(args)), indent=2))
    except (ValueError, ZeroDivisionError) as err:
        parser.error(str(err))
