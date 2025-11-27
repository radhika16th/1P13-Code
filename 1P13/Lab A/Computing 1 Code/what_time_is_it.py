"""Computes the current time using // and % operators.

Uses the time function from the time module. This
function returns the number of seconds (floating point)
since the "Unix Epoch", which was Midnight on January 1,
1970.

The time reported in the output might not be padded
nicely, but you can use str(int_var).zfill(n) to pad the
left of int_var with zeros until it's at least n digits
long.

Sam Scott, McMaster University, 2024
"""
import time

# get time, cut off fractional seconds
raw_time = int( time.time() )

# How many days since the UNIX Epoch?
# Note that there are 24*60*60 seconds in a day
days = raw_time // (24*60*60)

# Compute seconds left over (today's GMT in seconds)
raw_time = raw_time % (24*60*60)

# Compute the hour, minute, second of the day (GMT)
hours = raw_time // 3600
raw_time = raw_time % 3600
minutes = raw_time // 60
seconds = raw_time % 60

# Output
print("It's ",hours,":",minutes,":",seconds," GMT", sep="")
print("It's been about",days,"days since the UNIX epoch")
print("It's been about",days/365.25,"years since the UNIX epoch")