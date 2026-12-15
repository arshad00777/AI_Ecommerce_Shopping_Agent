def fraud(totals, amount):
    from sklearn.ensemble import IsolationForest
    if len(totals)<10:return {'flag':False,'note':'Insufficient historical orders; not assessed'}
    m=IsolationForest(random_state=42,contamination=.1).fit([[x] for x in totals]); return {'flag':bool(m.predict([[amount]])[0]==-1),'note':'Anomaly only, not proof of fraud'}
