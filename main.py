"""Demo: runs the original scenario and prints the results."""

from battery_sim import (
    initialize,
    simulate_activity,
    duration_fast_charge_possible,
    charge_time_needed,
    get_cur_charge,
    get_cur_temp,
    get_cur_battery_health,
)
from battery_sim.core import state


if __name__ == '__main__':
    initialize()

    print(duration_fast_charge_possible()) # 10
    print(charge_time_needed(50)) # 30

    simulate_activity("charge",30)
    print(get_cur_charge()) # 100
    print(get_cur_temp()) # 30

    simulate_activity("use",50)
    print(get_cur_charge()) # 0
    print(get_cur_temp()) # 80

    simulate_activity("use",10)
    print(get_cur_charge()) # 0
    print(get_cur_temp()) # 70

    simulate_activity("charge",100)
    print(get_cur_charge()) # 100
    print(get_cur_temp()) # 95

    simulate_activity("idle",100)
    print(get_cur_charge()) # 50
    print(get_cur_temp()) # 0
    print(get_cur_battery_health()) # True
    print(duration_fast_charge_possible()) # 10

    simulate_activity("charge",80)
    print(get_cur_charge()) # 90
    print(get_cur_temp()) # 22.5
    print(get_cur_battery_health()) # False

    simulate_activity("use",40)
    print(get_cur_charge()) # 10
    print(get_cur_temp()) # 62.5

    simulate_activity("charge",80)
    print(get_cur_charge()) # 80
    print(get_cur_temp()) # 82.5

    initialize()
    state.cur_charge = 78
    simulate_activity("charge", 1)
    print(get_cur_charge())
    print(get_cur_temp())

    initialize()
    state.overcharge_check.append(10)
    state.overcharge_check.append(60)
    state.cur_time = 300
    state.cur_charge = 85
    print(charge_time_needed(50))
