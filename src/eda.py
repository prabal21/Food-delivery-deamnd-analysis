import pandas as pd
import matplotlib.pyplot as plt


def load_data(path):
    df=pd.read_csv(path)
    df['timestamp']=pd.to_datetime(df['timestamp'])

    df['hour']=df.timestamp.dt.hour
    df['day']=df.timestamp.dt.day_name()
    df['date']=df.timestamp.dt.date

    return df


def hourly_pattern(df):
    hourly=df.groupby('hour').size()
    hourly.plot(kind='line')
    plt.title('Orders by Hour')
    plt.savefig('outputs/hourly_orders.png')
    plt.close()


def city_pattern(df):
    city=df.groupby('city').size().sort_values()
    city.plot(kind='bar')
    plt.title('City Demand')
    plt.savefig('outputs/city_demand.png')
    plt.close()


def cuisine_pattern(df):
    c=df.groupby('cuisine').size().sort_values()
    c.plot(kind='bar')
    plt.title('Cuisine Demand')
    plt.savefig('outputs/cuisine_orders.png')
    plt.close()