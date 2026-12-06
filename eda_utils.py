def missing_report(df):
    return df.isna().sum().to_frame('count').assign(percent=lambda x: x['count']/len(df)*100)

def iqr_bounds(s):
    q1,q3=s.quantile([.25,.75]); return q1-1.5*(q3-q1),q3+1.5*(q3-q1)
