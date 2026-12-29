import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
import sqlite3
from pathlib import Path
ROOT=Path(__file__).parent

def dataset(seed=42):
    rng=np.random.default_rng(seed)
    dates=pd.date_range('2025-01-01', periods=240)
    rows=[]
    for name,scale in [('Cafe',1),('Retail',1.6),('Studio',0.8)]:
        for i,d in enumerate(dates):
            income=max(0,scale*(6500+1800*(d.dayofweek>=5)+i*8+rng.normal(0,1300)))
            expense=max(0,scale*(3000+rng.normal(0,600)))
            rows.append((name,d,income,expense))
    return pd.DataFrame(rows,columns=['business','date','income','operating_expense'])

def initialize():
    df=dataset(); path=ROOT/'customers.db'
    with sqlite3.connect(path) as c:
        df.assign(date=df.date.astype(str)).to_sql('transactions',c,if_exists='replace',index=False)
    return df

def forecast(business, balance, salary, gst, vendor, rent, purchase=0, stress=0, reserve=20000, history_days=240):
    df=dataset().query('business == @business').copy().tail(history_days)
    if len(df)<60: return pd.DataFrame(), dict(decision='INSUFFICIENT DATA',reason='At least 60 historical days required.')
    def features(d):
        return np.column_stack([d.dayofweek,d.day,d.month])
    X=features(pd.DatetimeIndex(df.date)); future=pd.date_range(df.date.max()+pd.Timedelta(days=1),periods=30)
    preds={}; metrics={}
    for col in ['income','operating_expense']:
        y=df[col].to_numpy(); m=RandomForestRegressor(n_estimators=80,min_samples_leaf=5,random_state=42)
        m.fit(X[:-30],y[:-30]); metrics[col+'_mae']=float(mean_absolute_error(y[-30:],m.predict(X[-30:])))
        metrics[col+'_baseline_mae']=float(mean_absolute_error(y[-30:],np.repeat(y[:-30].mean(),30)))
        m.fit(X,y); preds[col]=m.predict(features(future))
    inflow=preds['income']*(1-stress/100)
    outflow=preds['operating_expense'].copy()
    events=['']*30
    for day,amount,label in [(0,purchase,'Purchase'),(4,vendor,'Vendor'),(9,salary,'Salary'),(14,gst,'GST'),(24,rent,'Rent')]:
        outflow[day]+=amount
        if amount: events[day]=f'{label}: INR {amount:,.0f}'
    cash=balance+np.cumsum(inflow-outflow)
    worst=balance+np.cumsum(inflow*.7-outflow)
    table=pd.DataFrame({'date':future,'income':inflow,'outflow':outflow,'cash':cash,'stress_cash':worst,'event':events})
    low=float(min(balance,cash.min())); worst_low=float(min(balance,worst.min()))
    committed=salary+gst+vendor+rent+purchase
    safe=max(0,balance-committed)
    if low<0: reason='Projected cash becomes negative.'
    elif low<reserve: reason='Projected cash breaches minimum buffer.'
    elif worst_low<reserve: reason='Additional 30% sales decline breaches minimum buffer.'
    else: reason='Both scenarios retain the buffer; repayment capacity still requires human review.'
    decision='WITHHOLD' if min(low,worst_low)<reserve else 'HUMAN REVIEW'
    return table,dict(minimum_cash=round(low,2),worst_minimum_cash=round(worst_low,2),ending_cash=round(float(cash[-1]),2),safe_to_spend=round(safe,2),after_buffer=round(max(0,safe-reserve),2),opening_cash=balance,committed=committed,reserve=reserve,decision=decision,reason=reason,shortfall_days=int((cash<0).sum()),**metrics)
