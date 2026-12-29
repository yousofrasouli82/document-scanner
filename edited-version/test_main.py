import unittest

import main as m


class Example(unittest.TestCase):
    def test_contract(self):
        import numpy as np

        a = np.array([[50, 40], [10, 10], [10, 40], [50, 10]])
        np.testing.assert_equal(
            m.order_points(a), [[10, 10], [50, 10], [50, 40], [10, 40]]
        )
        self.assertIsNone(m.get_document_corners([], None))
