def summarize_values(values):    
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values) if values else 0
    result["maximum"] = max(values) if values else 0
    result["spread"] = result["maximum"] - result["minimum"]
    result["positives"] = len([v for v in values if v > 0])
    result["negatives"] = len([v for v in values if v < 0])
    result["zeros"] = len([v for v in values if v == 0])
    result["rounded_total"] = round(result["total"], 2)
    result["rounded_average"] = round(result["average"], 2)
    return result


def summarize_values(values):    
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values) if values else 0
    result["maximum"] = max(values) if values else 0
    result["spread"] = result["maximum"] - result["minimum"]
    result["positives"] = len([v for v in values if v > 0])
    result["negatives"] = len([v for v in values if v < 0])
    result["zeros"] = len([v for v in values if v == 0])
    result["rounded_total"] = round(result["total"], 2)
    result["rounded_average"] = round(result["average"], 2)
    return result