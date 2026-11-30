"""How many minutes of charging are needed to power a given number of minutes of use."""

from battery_sim.core import state
from battery_sim.charging.fast_charge import duration_fast_charge_possible


def charge_time_needed(minutes):

    if state.cur_charge >= 2 * minutes: # check if the battery is enough already; this also accounts for bad battery health when it already is above 80

        charge_time_needed = 0

    else:

        if not state.good_battery_health:

            if minutes > 40: # can't charge past 80%
                charge_time_needed = None

            else:
                charge_time_needed = 2 * minutes - state.cur_charge  # slow charging only, so the needed charge - cur_charge is the time

        else:

            if minutes > 50: # no battery can charge past 100
                charge_time_needed = None

            else: # minutes <= 50 aka valid

                fast_charge_time = duration_fast_charge_possible() # accounting for temperature exceeding 40

                if minutes > 45 and len(state.overcharge_check) == 2: # if battery health turns bad, it is not possible to charge to over 90%

                    if (state.cur_time + max(0, (90 - state.cur_charge) - (2 * fast_charge_time)) - state.overcharge_check[0]) < 360:
                        charge_time_needed = None
                        # slow charge time = 90 - cur_charge - 3 * fast time charge
                        # duration added = slow charge time + fast charge time
                    else:
                        slow_charge_time = (2 * minutes - state.cur_charge) - (3 * fast_charge_time)
                        charge_time_needed = slow_charge_time + fast_charge_time
                        # no piece accounting for if fast charge is enough because when minutes > 45, fast charge is never enough (max 80%)

                else: # calculate regularly no need to check for bad battery health

                    if (2 * minutes - state.cur_charge) / 3 > fast_charge_time: # slow charge + fast charge
                        slow_charge_time = (2 * minutes - state.cur_charge) - (3 * fast_charge_time)
                        charge_time_needed = slow_charge_time + fast_charge_time

                    else: # only fast charge needed
                        charge_time_needed = (2 * minutes - state.cur_charge) / 3

    return charge_time_needed
