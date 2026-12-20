# Architecture

Layered: models/validation -> domain subsystems (forecasting, alerts, wind, solar, AQI, precipitation, climatology, quality) -> storage -> api -> cli/reporting. No third-party dependencies.
