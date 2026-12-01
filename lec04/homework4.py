def next_birthday(date, birthdays):
    for birthday in sorted(birthdays):
        if birthday > date:
            return birthday, birthdays[birthday]

    if birthdays:
        birthday = min(birthdays)
        return birthday, birthdays[birthday]

    return None, []
    
