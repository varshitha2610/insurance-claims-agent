import json
from app.extractor.field_extractor import extract_fields
from app.validator.validator import check_missing
from app.routing.routing_engine import route

file = "data/demo_claim.txt"

fields = extract_fields(file)
missing = check_missing(fields)
r, reason = route(fields, missing)

output = {
    "extractedFields": fields,
    "missingFields": missing,
    "recommendedRoute": r,
    "reasoning": reason
}

# Print to terminal
print(json.dumps(output, indent=4))

# Save to output.json
with open("output.json", "w") as f:
    json.dump(output, f, indent=4)

print("\nOutput saved to output.json")

