import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt


def forecast_city(df,city='Delhi'):

    city_df=df[df.city==city]

    daily=(city_df.groupby('date')
           .size()
           .reset_index())

    daily.columns=['ds','y']

    model=Prophet()
    model.fit(daily)

    future=model.make_future_dataframe(periods=7)

    pred=model.predict(future)

    fig=model.plot(pred)
    plt.savefig('outputs/forecast.png')

    print(pred[['ds','yhat']].tail(7))