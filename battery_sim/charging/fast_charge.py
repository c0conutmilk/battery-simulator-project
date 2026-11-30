"""How long fast charging is currently possible."""

from battery_sim.core import state


def duration_fast_charge_possible():

    state.get_cur_charge()

    if state.good_battery_health == True and state.cur_charge < 80 and 0 <= state.cur_temp <= 40: # if the battery health, charge, and temperature fit all
                                                                                                  # three standards, fast charging is possible and not 0

        fast_charge_charge_possible = (80 - state.cur_charge) / 3 # if only charge was taken into account (ignores temp)
        fast_charge_temp_possible = (40 - state.cur_temp) / 0.5 # if only temperature was taken into account (ignores charge)

        if fast_charge_charge_possible <= fast_charge_temp_possible: # shorter duration of above is the limiting factor
                                                                     # the equal sign technically doesn't matter since the result
                                                                     # would be the same either way

            time_fast_charge_possible = fast_charge_charge_possible # charge is the limiting factor

        else: # fast_charge_temp_possible < fast_charge_charge_possible

            time_fast_charge_possible = fast_charge_temp_possible # temp is the limiting factor

    else:

        time_fast_charge_possible = 0 # if the three requirements are not met, fast charge is impossible

    return time_fast_charge_possible
