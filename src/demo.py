"""Small dependency-free validator for records entering an ML service."""
SCHEMA={"age":(int,0,120),"income":(int,0,10_000_000),"region":(str,None,None)}
def validate(row):
    errors=[]
    for key,(kind,lo,hi) in SCHEMA.items():
        value=row.get(key)
        if value is None: errors.append(f"{key}: missing")
        elif not isinstance(value,kind) or isinstance(value,bool): errors.append(f"{key}: expected {kind.__name__}")
        elif lo is not None and not lo<=value<=hi: errors.append(f"{key}: outside [{lo},{hi}]")
    return {"valid":not errors,"errors":errors}
if __name__=="__main__":
    for r in [{"age":31,"income":45000,"region":"north"},{"age":-3,"income":"unknown","region":"south"}]: print(validate(r))
