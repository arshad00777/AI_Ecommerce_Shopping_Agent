def summarize(reviews):
 return {"positive":sum(r["rating"]>=4 for r in reviews),"negative":sum(r["rating"]<=2 for r in reviews)}
