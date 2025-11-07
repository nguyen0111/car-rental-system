import pytest
from datetime import datetime, timedelta
from project import validate_email, validate_name, calculate_age

# Test data
TODAY = datetime.today()
YESTERDAY = (TODAY - timedelta(days=1)).strftime('%d/%m/%Y')
TOMORROW = (TODAY + timedelta(days=1)).strftime('%d/%m/%Y')

# Test validate_email function
def test_validate_email():
    assert validate_email("test@example.com") == True
    assert validate_email("user@domain.co.uk") == True
    assert validate_email("invalid-email") == False
    assert validate_email("user@domain") == False
    assert validate_email("@domain.com") == False

# Test validate_name function
def test_validate_name():
    assert validate_name("John") == True
    assert validate_name("Doe") == True
    assert validate_name("john") == False  # lowercase first letter
    assert validate_name("John1") == False  # contains number
    assert validate_name("John Doe") == False  # contains space

# Test calculate_age function
def test_calculate_age():
    # Test with a birthdate that makes the person 25 years old today
    birthdate_25 = (TODAY.replace(year=TODAY.year-25)).strftime('%d/%m/%Y')
    assert calculate_age(birthdate_25) == 25
    
    # Test with a birthdate that makes the person 30 years old yesterday
    birthdate_30 = (TODAY.replace(year=TODAY.year-30) - timedelta(days=1)).strftime('%d/%m/%Y')
    assert calculate_age(birthdate_30) == 30
    
    # Test with a birthdate that makes the person 30 years old tomorrow
    birthdate_29 = (TODAY.replace(year=TODAY.year-30) + timedelta(days=1)).strftime('%d/%m/%Y')
    assert calculate_age(birthdate_29) == 29

# Note: For more comprehensive testing, we would need to mock file operations
# and test the main functions that interact with files.
