"""Cost calculation service for engineering service requests."""

LABOUR_RATE_PER_HOUR = 4000.0
TOOL_RATE_PER_HOUR = 500.0
CLOUD_RATE_PER_HOUR = 150.0


def calculate_labour_cost(hours: float, rate_per_hour: float = LABOUR_RATE_PER_HOUR) -> float:
    """Return labour cost for given hours at the given rate."""
    if hours < 0:
        raise ValueError("Hours cannot be negative")
    return round(hours * rate_per_hour, 2)


def calculate_tool_cost(hours: float, rate_per_hour: float = TOOL_RATE_PER_HOUR) -> float:
    """Return tool licensing cost for given hours at the given rate."""
    if hours < 0:
        raise ValueError("Hours cannot be negative")
    return round(hours * rate_per_hour, 2)


def calculate_cloud_cost(core_hours: float, rate_per_core_hour: float = CLOUD_RATE_PER_HOUR) -> float:
    """Return cloud HPC cost for given core-hours at the given rate."""
    if core_hours < 0:
        raise ValueError("Core-hours cannot be negative")
    return round(core_hours * rate_per_core_hour, 2)


def calculate_total_cost(labour_cost: float, tool_cost: float, cloud_cost: float) -> float:
    """Return total cost from components."""
    return round(labour_cost + tool_cost + cloud_cost, 2)


def calculate_remaining_hours(planned: float, actual: float) -> float:
    """Return remaining hours, floored at zero."""
    return max(0.0, planned - actual)


def calculate_work_package_progress(actual_hours: float, planned_hours: float) -> float:
    """Return progress percentage (0-100) for a work package."""
    if planned_hours <= 0:
        return 0.0
    return min(100.0, round((actual_hours / planned_hours) * 100, 1))


def cost_summary(
    planned_hours: float,
    actual_hours: float,
    labour_rate: float = LABOUR_RATE_PER_HOUR,
    tool_rate: float = TOOL_RATE_PER_HOUR,
    cloud_rate: float = CLOUD_RATE_PER_HOUR,
    cloud_parallelism: float = 1.0,
) -> dict:
    """Return a full cost summary dict for a service request."""
    labour = calculate_labour_cost(actual_hours, labour_rate)
    tool = calculate_tool_cost(actual_hours, tool_rate)
    cloud = calculate_cloud_cost(actual_hours * cloud_parallelism, cloud_rate)
    return {
        "planned_hours": planned_hours,
        "actual_hours": actual_hours,
        "remaining_hours": calculate_remaining_hours(planned_hours, actual_hours),
        "labour_cost": labour,
        "tool_cost": tool,
        "cloud_cost": cloud,
        "total_cost": calculate_total_cost(labour, tool, cloud),
    }
