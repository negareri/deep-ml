def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    salaries.sort()

    if len(salaries) % 2 == 0:
        mode = len(salaries) // 2
        mode2 = mode - 1
        avr = (salaries[mode] + salaries[mode2]) / 2
        return avr
    else:
        mode = len(salaries) // 2
        return salaries[mode]
