"""Service request domain helpers."""
from .cost_service import cost_summary, calculate_work_package_progress


def build_service_request_snapshot(service_request: dict, work_packages: list[dict] | None = None) -> dict:
    """Build a derived snapshot for API/UI level summaries."""
    packages = []
    for work_package in work_packages or []:
        wp = dict(work_package)
        if not wp.get("progress_percent") and wp.get("planned_hours", 0) > 0:
            wp["progress_percent"] = calculate_work_package_progress(
                wp.get("actual_hours", 0.0),
                wp.get("planned_hours", 0.0),
            )
        packages.append(wp)

    summary = cost_summary(
        planned_hours=service_request.get("planned_hours", 0.0),
        actual_hours=service_request.get("actual_hours", 0.0),
    )
    summary.update({
        "title": service_request.get("title", ""),
        "delivery_status": service_request.get("delivery_status", "PLANNED"),
        "work_packages": packages,
        "work_package_count": len(packages),
    })
    return summary
