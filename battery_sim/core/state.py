"""Shared simulation state and its getters.

Every other module reads/writes these variables as ``state.<name>`` so they all
see the same values (a plain ``from ... import cur_charge`` would copy the value).
"""

cur_temp = 20            # in degrees Celsius
cur_charge = 50          # in percentage points
cur_time = 0             # in minutes
good_battery_health = True
overcharge_check = []    # times at which charge crossed 90%


def initialize():
    '''Initializes the global variables needed for the simulation.
    Note: this function is incomplete, and you may want to modify it.
    '''
    global cur_temp, cur_charge, cur_time
    global good_battery_health, overcharge_check

    cur_time = 0
    good_battery_health = True
    cur_charge = 50
    cur_temp = 20
    overcharge_check = []


def get_cur_temp():
    return float(cur_temp)


def get_cur_charge():
    return float(cur_charge)


def get_cur_battery_health():
    return good_battery_health
