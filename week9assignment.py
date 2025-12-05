def audit_access(entries, min_risk): 
    if min_risk == "LOW": 
        min_value = 1 
    elif min_risk == "MED": 
        min_value = 2 
    else: 
        min_value = 3 
    result = [] 
    for entry in entries: 
        if entry == "": 
            continue 
        if "[" not in entry: 
            continue 
        if "]" not in entry: 
            continue 
        left = entry.index("[") 
        right = entry.index("]") 
        risk = entry[left+1:right]         
        if risk == "LOW": 
            value = 1 
        elif risk == "MED": 
            value = 2 
        else: 
            value = 3             
        if value < min_value: 
            continue 
        rest = entry[right+1:].strip() 
        parts = rest.split("|") 
        if len(parts) != 3: 
            continue 
        time_part = parts[0].strip() 
        zone = parts[1].strip() 
        details = parts[2].strip() 
        hhmm = time_part[:5] 
        summary = risk + " (" + hhmm + "): " + zone + " - " + details 
        result.append(summary) 
    return result 
access_log = [ 
    "[LOW] 07:55:00 | Lobby | Employee badge scan.", 
    "[MED] 08:05:12 | Server Room | Door held open too long.", 
    "[LOW] 08:10:00 | Cafeteria | Vendor delivery.", 
    "", 
    "[HIGH] 19:30:45 | Executive Wing | Unidentified keycard used.", 
    "[HIGH] 19:35:00 | Vault | Motion sensor triggered.", 
    "[MED] 20:00:00 | Parking Garage | Gate malfunction." 
] 
medium_and_high = audit_access(access_log, "MED") 
print(medium_and_high) 
high_only = audit_access(access_log, "HIGH") 
print(high_only)