import re
def budget(query):
 m=re.search(r"(?:under|below)\s*(\d+)",query.lower());return int(m.group(1)) if m else None
