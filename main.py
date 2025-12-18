from abc import ABC, abstractmethod
from typing import List, Any, Callable
import functools
import statistics

class StatisticsLogger(ABC):
    @abstractmethod
    def display_statistics(self) -> None:
        pass

    @abstractmethod
    def get_execution_times(self) -> List[float]:
        pass


class ExecutionTimesBaseStatistics(StatisticsLogger):
    def __init__(self, execution_times: List[float]) -> None:
        self._execution_times: List[float] = execution_times

    def display_statistics(self) -> None:
        print(f"Execution times: {self._execution_times}")

    def get_execution_times(self) -> List[float]:
        return self._execution_times

class BaseStatisticsDecorator(StatisticsLogger):
    def __init__(self, wrapped: StatisticsLogger) -> None:
        self._wrapped = wrapped

    def get_execution_times(self) -> List[float]:
        return self._wrapped.get_execution_times()

    def display_statistics(self) -> None:
        self._wrapped.display_statistics()


class WithMeanStatisticsLogger(BaseStatisticsDecorator):
    def display_statistics(self) -> None:
        data = self.get_execution_times()
        if data:
            mean_val = statistics.mean(data)
            print(f"Mean execution time: {mean_val:.2f}")
        else:
            print("Mean execution time: N/A (empty list)")
        
        super().display_statistics()


class WithSummaryStatisticsLogger(BaseStatisticsDecorator):
    def display_statistics(self) -> None:
        data = self.get_execution_times()
        if data:
            count = len(data)
            total_sum = sum(data)
            min_val = min(data)
            max_val = max(data)
            
            print("--- Summary Statistics ---")
            print(f"Count: {count}")
            print(f"Sum: {total_sum:.2f}")
            print(f"Min: {min_val:.2f}")
            print(f"Max: {max_val:.2f}")
            print("--------------------------")
        else:
            print("Summary: No data available.")

        super().display_statistics()

def with_mean_statistics(func: Callable[..., None]) -> Callable[..., None]:
    @functools.wraps(func)
    def wrapper(self: StatisticsLogger, *args: Any, **kwargs: Any) -> None:
        data = self.get_execution_times()
        if data:
            mean_val = statistics.mean(data)
            print(f"[Func] Mean execution time: {mean_val:.2f}")
        else:
            print("[Func] Mean: N/A")
        return func(self, *args, **kwargs)
    return wrapper


def with_summary_statistics(func: Callable[..., None]) -> Callable[..., None]:
    @functools.wraps(func)
    def wrapper(self: StatisticsLogger, *args: Any, **kwargs: Any) -> None:
        data = self.get_execution_times()
        if data:
            print(f"[Func] Summary -> Count: {len(data)}, Sum: {sum(data):.2f}, "
                  f"Min: {min(data):.2f}, Max: {max(data):.2f}")
        else:
            print("[Func] Summary: No data")
        return func(self, *args, **kwargs)
    return wrapper

class FunctionalStatisticsLogger(ExecutionTimesBaseStatistics):
    
    @with_summary_statistics
    @with_mean_statistics
    def display_statistics(self) -> None:
        super().display_statistics()
def main():
    data = [1.5, 2.0, 3.5, 4.0, 1.0]

    print("=== 1. Czysty Obiekt ===")
    base_logger = ExecutionTimesBaseStatistics(data)
    base_logger.display_statistics()
    print("\n")

    print("=== 2. Dekoratory Obiektowe (Wzorzec Decorator) ===")
    mean_logger = WithMeanStatisticsLogger(base_logger)
    full_logger = WithSummaryStatisticsLogger(mean_logger)
    
    full_logger.display_statistics()
    print("\n")

    print("=== 3. Dekoratory Funkcyjne (Python Syntax) ===")
    func_logger = FunctionalStatisticsLogger(data)
    func_logger.display_statistics()

