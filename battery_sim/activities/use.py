"""The "use" activity (battery drains and heats up)."""

from battery_sim.core import state


def use(duration):

    if state.cur_charge >= 2 * duration:

        state.cur_charge -= 2 * duration
        state.cur_temp += 1 * duration

    else: #if battery dies while using

        state.cur_temp += state.cur_charge / 2
        state.cur_temp -= duration - (state.cur_charge / 2) #once battery dies, decrease temp
        state.cur_temp = max(0, state.cur_temp)
        state.cur_charge = 0 # no calculation needed; we know battery dies

    state.cur_time += duration
