MANDATORY=["policy_number","policyholder_name","date","estimated_damage"]

def check_missing(data):
    return [f for f in MANDATORY if f not in data]
