from datetime import datetime,timedelta
age = int(input("Enter Your Age: "))
def life_in_weeks(age):
    
    # Current local date and time
    now = datetime.now() 
    # My Birth date
    birth_date = datetime.now() - timedelta(days=age * 365.25)
    
    expected_lifespan_years = 90  # Average life expectancy in years
    
    # Calculate the expected death date
    weeks_remaining = expected_lifespan_years - (now.isocalendar()[1] - birth_date.isocalendar()[1])
    expected_death_date = birth_date + timedelta(days=weeks_remaining * 365.25)

    #count weeks remaining
    weeks_remaining = (expected_death_date - datetime.now()).days // 7
    return weeks_remaining

