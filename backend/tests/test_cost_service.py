import pytest
from app.services.cost_service import (
    calculate_labour_cost,
    calculate_tool_cost,
    calculate_cloud_cost,
    calculate_total_cost,
    calculate_remaining_hours,
    calculate_work_package_progress,
    cost_summary,
    LABOUR_RATE_PER_HOUR,
    TOOL_RATE_PER_HOUR,
    CLOUD_RATE_PER_HOUR,
)


class TestLabourCost:
    def test_zero_hours(self):
        assert calculate_labour_cost(0) == 0.0

    def test_positive_hours(self):
        assert calculate_labour_cost(10) == 10 * LABOUR_RATE_PER_HOUR

    def test_custom_rate(self):
        assert calculate_labour_cost(5, rate_per_hour=2000) == 10000.0

    def test_negative_hours_raises(self):
        with pytest.raises(ValueError):
            calculate_labour_cost(-1)


class TestToolCost:
    def test_zero_hours(self):
        assert calculate_tool_cost(0) == 0.0

    def test_positive_hours(self):
        assert calculate_tool_cost(8) == 8 * TOOL_RATE_PER_HOUR

    def test_negative_hours_raises(self):
        with pytest.raises(ValueError):
            calculate_tool_cost(-0.5)


class TestCloudCost:
    def test_zero_core_hours(self):
        assert calculate_cloud_cost(0) == 0.0

    def test_positive_core_hours(self):
        assert calculate_cloud_cost(100) == 100 * CLOUD_RATE_PER_HOUR

    def test_negative_core_hours_raises(self):
        with pytest.raises(ValueError):
            calculate_cloud_cost(-10)


class TestTotalCost:
    def test_sum_of_components(self):
        assert calculate_total_cost(1000, 500, 250) == 1750.0

    def test_zero_total(self):
        assert calculate_total_cost(0, 0, 0) == 0.0


class TestRemainingHours:
    def test_normal(self):
        assert calculate_remaining_hours(100, 60) == 40.0

    def test_over_actual(self):
        assert calculate_remaining_hours(100, 110) == 0.0

    def test_equal(self):
        assert calculate_remaining_hours(80, 80) == 0.0


class TestWorkPackageProgress:
    def test_zero_planned(self):
        assert calculate_work_package_progress(10, 0) == 0.0

    def test_half_done(self):
        assert calculate_work_package_progress(50, 100) == 50.0

    def test_over_100_capped(self):
        assert calculate_work_package_progress(120, 100) == 100.0

    def test_exact_100(self):
        assert calculate_work_package_progress(100, 100) == 100.0


class TestCostSummary:
    def test_full_summary(self):
        summary = cost_summary(planned_hours=100, actual_hours=60)
        assert summary["planned_hours"] == 100
        assert summary["actual_hours"] == 60
        assert summary["remaining_hours"] == 40.0
        assert summary["labour_cost"] == calculate_labour_cost(60)
        assert summary["tool_cost"] == calculate_tool_cost(60)
        assert summary["cloud_cost"] == calculate_cloud_cost(60)
        assert summary["total_cost"] == (
            summary["labour_cost"] + summary["tool_cost"] + summary["cloud_cost"]
        )

    def test_zero_summary(self):
        summary = cost_summary(planned_hours=0, actual_hours=0)
        assert summary["total_cost"] == 0.0
