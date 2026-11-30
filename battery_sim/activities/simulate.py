"""Dispatcher: runs one activity for a given number of minutes."""

from battery_sim.charging.fast_charge import duration_fast_charge_possible
from battery_sim.activities.charge import charge
from battery_sim.activities.use import use
from battery_sim.activities.idle import idle


def simulate_activity(activity, duration):
    fast_charge_time = duration_fast_charge_possible() #check if fast charge is possible, and possible time

    if activity == "charge":
        charge(duration, fast_charge_time)

    elif activity == "use":
        use(duration)

    elif activity == "idle":
        idle(duration)

    else:
        return
