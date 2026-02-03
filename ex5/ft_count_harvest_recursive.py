def ft_count_harvest_recursive():
        print("Days until harvest:")
        days = int(input())
        count_days(1, days)

def count_days(current, max_days):
    if current <= max_days:
        print("Day", current)
        count_days(current + 1, max_days)
    else:
        print("Harvest time!")