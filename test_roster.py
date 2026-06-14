import unittest
from main import calculate_actual_pay


class TestRosterManagement(unittest.TestCase):

    def test_calculate_actual_pay_active(self):
        """Test Case 1: Tuyển thủ Active -> Nhận đúng 100% lương."""
        active_player = {
            "player_id": "P01",
            "name": "Faker",
            "salary": 5000.0,
            "status": "Active"
        }
        result = calculate_actual_pay(active_player)
        self.assertEqual(result, 5000.0)

    def test_calculate_actual_pay_benched(self):
        """Test Case 2: Tuyển thủ Benched -> Chỉ nhận đúng 50% lương."""
        benched_player = {
            "player_id": "P03",
            "name": "Ruler",
            "salary": 6000.0,
            "status": "Benched"
        }
        result = calculate_actual_pay(benched_player)
        self.assertEqual(result, 3000.0)


if __name__ == "__main__":
    unittest.main()