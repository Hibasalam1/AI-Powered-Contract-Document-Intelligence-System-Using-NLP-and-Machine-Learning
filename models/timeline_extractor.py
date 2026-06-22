import re

def extract_timeline(text):

    timeline = {}

    # Start Date
    start_match = re.search(
        r'begin on ([0-9]{1,2}\s+\w+\s+\d{4})',
        text,
        re.IGNORECASE
    )

    if start_match:
        timeline["Start Date"] = start_match.group(1)

    # Project Duration
    duration_match = re.search(
        r'within (\d+)\s+(calendar\s+)?days',
        text,
        re.IGNORECASE
    )

    if duration_match:
        timeline["Duration"] = duration_match.group(1) + " Days"

    return timeline