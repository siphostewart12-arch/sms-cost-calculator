#!/usr/bin/env python3
"""Estimate the monthly cost of an SMS program.

Given expected message volumes and per-segment rates, prints a line-item
breakdown: outbound messages, inbound messages, carrier pass-through
fees, and phone-number rental.

Rates are per segment. A short text is one segment; longer messages use
more. Use --segments-per-message to model that.

Usage:
    python sms_cost.py --outbound 800 --inbound 200
    python sms_cost.py --outbound 5000 --inbound 1200 \
        --segments-per-message 2 --numbers 3
"""

import argparse

# Example default rates (USD). Override them with your provider's rates.
DEFAULT_OUTBOUND_RATE = 0.0060   # per outbound segment
DEFAULT_INBOUND_RATE = 0.0060    # per inbound segment
DEFAULT_CARRIER_FEE = 0.0025     # per segment, both directions
DEFAULT_NUMBER_COST = 1.00       # per number, per month


def estimate(outbound, inbound, segments_per_message=1,
             outbound_rate=DEFAULT_OUTBOUND_RATE,
             inbound_rate=DEFAULT_INBOUND_RATE,
             carrier_fee=DEFAULT_CARRIER_FEE,
             numbers=1, number_cost=DEFAULT_NUMBER_COST):
    """Return (line_items, total) for one month.

    Each line item is (label, units, cost_usd).
    """
    outbound_segments = outbound * segments_per_message
    inbound_segments = inbound * segments_per_message
    total_segments = outbound_segments + inbound_segments
    items = [
        ("Outbound messages", outbound_segments,
         outbound_segments * outbound_rate),
        ("Inbound messages", inbound_segments,
         inbound_segments * inbound_rate),
        ("Carrier pass-through fees", total_segments,
         total_segments * carrier_fee),
        ("Phone numbers", numbers, numbers * number_cost),
    ]
    total = sum(cost for _, _, cost in items)
    return items, total


def format_report(items, total):
    lines = []
    for label, units, cost in items:
        lines.append(f"{label:<28} {units:>8}  ${cost:>8.2f}")
    lines.append("-" * 48)
    lines.append(f"{'Estimated monthly total':<28} {'':>8}  ${total:>8.2f}")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Estimate the monthly cost of an SMS program."
    )
    parser.add_argument("--outbound", type=int, required=True,
                        help="Outbound messages per month")
    parser.add_argument("--inbound", type=int, default=0,
                        help="Inbound messages per month (default: 0)")
    parser.add_argument("--segments-per-message", type=int, default=1,
                        help="Average segments per message (default: 1)")
    parser.add_argument("--outbound-rate", type=float,
                        default=DEFAULT_OUTBOUND_RATE,
                        help="Cost per outbound segment in USD")
    parser.add_argument("--inbound-rate", type=float,
                        default=DEFAULT_INBOUND_RATE,
                        help="Cost per inbound segment in USD")
    parser.add_argument("--carrier-fee", type=float,
                        default=DEFAULT_CARRIER_FEE,
                        help="Carrier pass-through fee per segment in USD")
    parser.add_argument("--numbers", type=int, default=1,
                        help="Number of sending phone numbers (default: 1)")
    parser.add_argument("--number-cost", type=float,
                        default=DEFAULT_NUMBER_COST,
                        help="Monthly rental per number in USD")
    args = parser.parse_args(argv)

    items, total = estimate(
        outbound=args.outbound,
        inbound=args.inbound,
        segments_per_message=args.segments_per_message,
        outbound_rate=args.outbound_rate,
        inbound_rate=args.inbound_rate,
        carrier_fee=args.carrier_fee,
        numbers=args.numbers,
        number_cost=args.number_cost,
    )
    print(format_report(items, total))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
