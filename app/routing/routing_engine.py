def route(data,missing):
    
    if missing:
        return "Manual Review","Mandatory fields missing"

    if "fraud" in data.get("description","").lower():
        return "Investigation","Fraud keyword detected"

    if data.get("claim_type","").lower()=="injury":
        return "Specialist Queue","Injury claim"

    if data["estimated_damage"]<25000:
        return "Fast Track","Low value claim"

    return "Standard Processing","Normal claim"
