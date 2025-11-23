# Given the string s = 'hello', perform the following operations:

s = 'hello'
print(f"Original string: {s}")

# Convert the string to uppercase
uppercase_s = s.upper()
print(f"1. Convert to uppercase: {uppercase_s}")

# Replace 'e' with 'a'
replaced_s = s.replace('e', 'a')
print(f"2. Replace 'e' with 'a': {replaced_s}")

# Check if the string starts with 'he'
starts_with_he = s.startswith('he')
print(f"3. Starts with 'he': {starts_with_he}")

# Check if the string ends with 'lo'
ends_with_lo = s.endswith('lo')
print(f"4. Ends with 'lo': {ends_with_lo}")

