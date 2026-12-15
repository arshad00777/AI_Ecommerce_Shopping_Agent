def forecast(values):
    from sklearn.linear_model import LinearRegression
    if len(values)<3: return {'prediction':None,'reason':'Need at least three price observations'}
    m=LinearRegression().fit([[i] for i in range(len(values))],values)
    return {'prediction':max(0,round(float(m.predict([[len(values)]])[0]))),'observations':len(values),'note':'Experimental next observation estimate'}

