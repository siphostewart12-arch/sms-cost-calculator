import unittest

from sms_cost import estimate


class EstimateTests(unittest.TestCase):
    def test_simple_month(self):
        items, total = estimate(outbound=100, inbound=0)
        costs = {label: cost for label, _, cost in items}
        self.assertAlmostEqual(costs["Outbound messages"], 0.60)
        self.assertAlmostEqual(costs["Inbound messages"], 0.00)
        self.assertAlmostEqual(costs["Carrier pass-through fees"], 0.25)
        self.assertAlmostEqual(costs["Phone numbers"], 1.00)
        self.assertAlmostEqual(total, 1.85)

    def test_segments_scale_message_costs(self):
        _, total_one = estimate(outbound=100, inbound=100,
                                segments_per_message=1)
        _, total_two = estimate(outbound=100, inbound=100,
                                segments_per_message=2)
        # Doubling segments doubles message + carrier costs; the number
        # rental stays flat.
        self.assertAlmostEqual(total_two, (total_one - 1.00) * 2 + 1.00)

    def test_multiple_numbers(self):
        items, _ = estimate(outbound=0, inbound=0, numbers=4)
        costs = {label: cost for label, _, cost in items}
        self.assertAlmostEqual(costs["Phone numbers"], 4.00)


if __name__ == "__main__":
    unittest.main()
