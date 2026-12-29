# sms-cost-calculator

A small command-line tool that estimates the monthly cost of an SMS program before you commit to it. Give it your expected message volumes and your provider's per-segment rates; it prints a line-item breakdown — outbound, inbound, carrier pass-through fees, and number rental — plus the total.

## Requirements

- Python 3.9 or newer
- No third-party dependencies

## Usage

```bash
python sms_cost.py --outbound 800 --inbound 200
```

Output:

```
Outbound messages                 800  $    4.80
Inbound messages                  200  $    1.20
Carrier pass-through fees        1000  $    2.50
Phone numbers                       1  $    1.00
------------------------------------------------
Estimated monthly total                $    9.50
```

A longer program with two-segment messages and three sending numbers:

```bash
python sms_cost.py --outbound 5000 --inbound 1200 --segments-per-message 2 --numbers 3
```

### Options

| Option | Default | Meaning |
| --- | --- | --- |
| `--outbound` | *(required)* | Outbound messages per month |
| `--inbound` | `0` | Inbound messages per month |
| `--segments-per-message` | `1` | Average billable segments per message |
| `--outbound-rate` | `0.0060` | USD per outbound segment |
| `--inbound-rate` | `0.0060` | USD per inbound segment |
| `--carrier-fee` | `0.0025` | Carrier pass-through fee per segment, both directions |
| `--numbers` | `1` | Number of sending phone numbers |
| `--number-cost` | `1.00` | Monthly rental per number, USD |

The default rates are examples — plug in your own provider's pricing. Costs are estimates for planning, not invoices.

## Tests

```bash
python -m unittest test_sms_cost -v
```

## License

MIT — see [LICENSE](LICENSE).
