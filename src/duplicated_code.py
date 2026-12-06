def summarize_sales(sales):
    result = {}
    result["count"] = len(sales)
    result["total"] = sum(sales)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(sales) if sales else 0
    result["maximum"] = max(sales) if sales else 0
    result["spread"] = result["maximum"] - result["minimum"]
    result["positives"] = len([v for v in sales if v > 0])
    result["negatives"] = len([v for v in sales if v < 0])
    result["zeros"] = len([v for v in sales if v == 0])
    result["rounded_total"] = round(result["total"], 2)
    result["rounded_average"] = round(result["average"], 2)
    return result


def summarize_purchases(purchases):
    result = {}
    result["count"] = len(purchases)
    result["total"] = sum(purchases)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(purchases) if purchases else 0
    result["maximum"] = max(purchases) if purchases else 0
    result["spread"] = result["maximum"] - result["minimum"]
    result["positives"] = len([v for v in purchases if v > 0])
    result["negatives"] = len([v for v in purchases if v < 0])
    result["zeros"] = len([v for v in purchases if v == 0])
    result["rounded_total"] = round(result["total"], 2)
    result["rounded_average"] = round(result["average"], 2)
    return result