"""Battery charge/temperature simulation."""

from battery_sim.core import (
    initialize,
    get_cur_temp,
    get_cur_charge,
    get_cur_battery_health,
)
from battery_sim.charging import duration_fast_charge_possible, charge_time_needed
from battery_sim.activities import simulate_activity

__all__ = [
    "initialize",
    "simulate_activity",
    "duration_fast_charge_possible",
    "charge_time_needed",
    "get_cur_temp",
    "get_cur_charge",
    "get_cur_battery_health",
]
