from app.services.service_request_service import build_service_request_snapshot


def test_build_service_request_snapshot_derives_values():
    snapshot = build_service_request_snapshot(
        {
            "title": "ODB",
            "delivery_status": "IN_PROGRESS",
            "planned_hours": 100.0,
            "actual_hours": 25.0,
        },
        [
            {"name": "Prep", "planned_hours": 10.0, "actual_hours": 10.0, "progress_percent": 100.0},
            {"name": "Run", "planned_hours": 20.0, "actual_hours": 5.0, "progress_percent": 0.0},
        ],
    )

    assert snapshot["title"] == "ODB"
    assert snapshot["remaining_hours"] == 75.0
    assert snapshot["total_cost"] > 0
    assert snapshot["work_package_count"] == 2
    assert snapshot["work_packages"][1]["progress_percent"] == 25.0
