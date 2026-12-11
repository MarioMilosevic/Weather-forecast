import re

CITY_PATTERN = re.compile(r"^[^\W\d_]+(?:[ -][^\W\d_]+)*$")