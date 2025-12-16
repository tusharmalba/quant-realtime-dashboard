import numpy as np
from statsmodels.tsa.stattools import adfuller
import statsmodels.api as sm

def z_score(series):
    return (series - series.mean()) / series.std()

def rolling_corr(a, b, window):
    return a.rolling(window).corr(b)

def ols(x, y):
    x = sm.add_constant(x)
    model = sm.OLS(y, x).fit()
    return model.params

def adf_test(series):
    result = adfuller(series.dropna())
    return result[1]  # p-value
