def signal_time(vehicle_count):
    if vehicle_count > 50:
        return 90
    elif vehicle_count > 20:
        return 60
    return 30
