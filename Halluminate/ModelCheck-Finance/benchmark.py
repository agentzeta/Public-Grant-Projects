"""Synthetic, integer-dollar workbook consistency example; no external dependencies."""
def expected(workbook):
    revenue=workbook["units"]*workbook["price"]
    operating=revenue-workbook["fixed_cost"]-workbook["units"]*workbook["variable_cost"]
    return {"revenue":revenue,"operating_profit":operating}
def audit(workbook):
    truth=expected(workbook)
    return {k:{"reported":workbook.get(k),"recomputed":v} for k,v in truth.items() if workbook.get(k)!=v}
if __name__=="__main__":
    import json
    fixture={"units":100,"price":20,"fixed_cost":200,"variable_cost":8,"revenue":2000,"operating_profit":1100}
    scenario={**fixture,"units":80}
    print(json.dumps({"fixture":fixture,"findings":audit(fixture),"scenario_expected":expected(scenario)},indent=2))
