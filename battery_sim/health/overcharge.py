"""Battery-health rule: three crossings of 90% within 360 minutes => bad health."""

from battery_sim.core import state


def third_overcharge():
    if len(state.overcharge_check) == 3:

        if state.overcharge_check[2] - state.overcharge_check[0] < 360:
            state.good_battery_health = False

        else:
            del state.overcharge_check[0]
