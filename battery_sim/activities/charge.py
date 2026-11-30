"""The "charge" activity (fast + slow charging, 90% overcharge tracking)."""

from battery_sim.core import state
from battery_sim.health.overcharge import third_overcharge


def charge(duration, fast_charge_time):

    if fast_charge_time > 0:

        if fast_charge_time >= duration:

            state.cur_charge += 3 * duration
            state.cur_temp += 0.5 * duration

        else:
            state.cur_charge += 3 * fast_charge_time
            state.cur_temp += 0.5 * fast_charge_time

            save_charge = state.cur_charge

            slow_charge_time = duration - fast_charge_time

            state.cur_charge = min(100, state.cur_charge + 1 * slow_charge_time)
            state.cur_temp += 0.25 * slow_charge_time

            if state.cur_charge >= 90:
                calculate_duration = fast_charge_time + (90 - save_charge) #checks the time charge goes past 90
                state.overcharge_check.append(state.cur_time + calculate_duration)
                third_overcharge()

                if not state.good_battery_health:
                    state.cur_charge = 90 # always starts below 90, so if bad battery health, change back to 90

        state.cur_time += duration

    else: #no fast charge available
        save_charge = state.cur_charge
        state.cur_charge = min(100, state.cur_charge + 1 * duration)
        state.cur_temp += 0.25 * duration

        if state.cur_charge >= 90 and state.good_battery_health:
            calculate_duration = max(0, 90 - save_charge) #checks the time charge goes past 90, if charging starts above 90, duration is just 0
            state.overcharge_check.append(state.cur_time + calculate_duration)
            third_overcharge()

            if not state.good_battery_health:
                state.cur_charge = save_charge + 1 * calculate_duration # set to 90 or make it the same

        elif save_charge >= 80 and not state.good_battery_health:
            state.cur_charge = save_charge

        elif not state.good_battery_health and save_charge < 80:
            state.cur_charge = min(80, state.cur_charge) #if it starting charging below 80, and it hits bad battery health, change back to 80

        state.cur_time += duration
