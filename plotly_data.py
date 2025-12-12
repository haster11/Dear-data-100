# Dear data project - I used number of steps from my samsung health app to collect my 100 pieces of data.
#pandas to read my csv data 
import pandas as pd
#import plotly for my interactive bar chart 
import plotly.express as px

df = pd.read_csv('100_days_step_count.csv')
df.columns = df.columns.str.strip()
#Converting date to datetime
df['date'] = pd.to_datetime(df['date'])
df['date_str'] = df['date'].dt.strftime('%Y-%m-%d')

#decided on the y adn x axis
fig = px.bar(
    df,
    x='day_index',
    y='count',
    hover_data={'date_str': True, 'count': True},
    labels={'day_index': 'Day', 'count': 'Steps', 'date_str': 'Date'},
    #title of my chart
    title='Daily Steps for 100 Days'
)
# xis names , provides a clean white background 
fig.update_layout(
    xaxis_title='Day (1-100)',
    yaxis_title='Steps',
    template='plotly_white',
    title={'x':0.5, 'xanchor':'center'},
    #sets the max y axis to 40k steps
    yaxis=dict(range=[0, 40000])
)
#displays chart
fig.show()