"""The "idle" activity (battery cools and slowly drains)."""

from battery_sim.core import state


def idle(duration):

    state.cur_temp = max(0, state.cur_temp - duration) # temp always goes down by 1, dead or alive. stops at 0
    state.cur_charge = max(0, state.cur_charge - 0.5 * duration) # charge stops going down at 0

    state.cur_time += duration
