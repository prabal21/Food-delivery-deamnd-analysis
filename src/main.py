from eda import *
from forecast import *
from recommendations import *

path='datasets/case3_food_delivery_orders.csv'

print('Loading data...')
df=load_data(path)

print(df.head())

hourly_pattern(df)
city_pattern(df)
cuisine_pattern(df)

forecast_city(df,'Delhi')

generate_recommendations(df)