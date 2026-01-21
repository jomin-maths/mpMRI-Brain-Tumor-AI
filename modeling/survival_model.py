from lifelines import CoxPHFitter

def train_survival(df):
    cph = CoxPHFitter()
    cph.fit(df, duration_col="OS_days", event_col="event")
    return cph

