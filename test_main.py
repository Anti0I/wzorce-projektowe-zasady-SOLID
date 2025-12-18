import unittest
from io import StringIO
from contextlib import redirect_stdout
from main import (
    StatisticsLogger,
    ExecutionTimesBaseStatistics,
    WithMeanStatisticsLogger,
    WithSummaryStatisticsLogger,
    FunctionalStatisticsLogger,
)

class TestExecutionTimesBaseStatistics(unittest.TestCase):
    def test_get_execution_times(self):
        data = [1.0, 2.0, 3.0]
        logger = ExecutionTimesBaseStatistics(data)
        self.assertEqual(logger.get_execution_times(), data)

    def test_display_statistics_output(self):
        data = [1.0, 2.0]
        logger = ExecutionTimesBaseStatistics(data)
        buf = StringIO()
        with redirect_stdout(buf):
            logger.display_statistics()
        self.assertIn("Execution times: [1.0, 2.0]", buf.getvalue())


class TestObjectDecorators(unittest.TestCase):
    def test_with_mean_statistics_logger(self):
        data = [1.0, 2.0, 3.0]
        base = ExecutionTimesBaseStatistics(data)
        logger = WithMeanStatisticsLogger(base)
        buf = StringIO()
        with redirect_stdout(buf):
            logger.display_statistics()
        output = buf.getvalue()
        self.assertIn("Mean execution time: 2.00", output)
        self.assertIn("Execution times: [1.0, 2.0, 3.0]", output)

    def test_with_summary_statistics_logger(self):
        data = [1.0, 2.0, 3.0]
        base = ExecutionTimesBaseStatistics(data)
        logger = WithSummaryStatisticsLogger(base)
        buf = StringIO()
        with redirect_stdout(buf):
            logger.display_statistics()
        output = buf.getvalue()
        self.assertIn("Count: 3", output)
        self.assertIn("Sum: 6.00", output)
        self.assertIn("Min: 1.00", output)
        self.assertIn("Max: 3.00", output)


class TestFunctionalDecorators(unittest.TestCase):
    def test_functional_mean_and_summary(self):
        data = [2.0, 4.0]
        logger = FunctionalStatisticsLogger(data)
        buf = StringIO()
        with redirect_stdout(buf):
            logger.display_statistics()
        output = buf.getvalue()
        self.assertIn("[Func] Mean execution time: 3.00", output)
        self.assertIn("[Func] Summary -> Count: 2", output)
        self.assertIn("Execution times: [2.0, 4.0]", output)


if __name__ == "__main__":
    unittest.main()
