# Prompts Used in Plotly Studio

## Prompts for Animated Sector Performance Chart
### First Prompt For Animated Sector Performance Chart
For one of the charts, use the data to create an animated bar chart. 
Here’s some sample code for the animated bar chart: 

```python
# create new DataFrame: group values by year, stock, sector, company and get averages 
df_yearly = df_merged.groupby(['year','stock','sector','company'])[['Close', 'Volume','Open','High','Low']].mean().reset_index()

# rename numeric data to note that they are averages per year now
df_yearly.rename(columns={'Close': 'avg_close', 'Volume':'avg_volume', 'Open': 'avg_open','High': 'avg_high','Low':'avg_low'}, inplace=True)

# print(df_yearly['avg_close'].min(), df_yearly['avg_close'].max())
# for i in range(5):
#     print(df_yearly['year'][i],df_yearly['stock'][i],df_yearly['sector'][i],df_yearly['company'][i])
          
# create plotly figure using Express
fig = px.bar(df_yearly, 
             x='sector', 
             y='avg_close', 
             color='sector',
             animation_frame="year", 
             animation_group="stock", 
             range_y=[0,2500],
             hover_data=['stock','company'])

fig.update_layout(
            hoverlabel=
            dict(
             font_color="white"
            ) 
)

# provide animation duration and figure height
fig.update_layout(transition = {'duration': 2000}, height=450)

fig.show()
``` 

I shared code in the prompt, but I don't think it had much effect. 

### Remix Prompt For Animated Sector Performance Chart

Create a graph that doesn’t use a filter.  After reading in the data, group by year, stock, sector and company and then get the mean for Close, Volume, Open, High and Low for the grouped data.   Create a stacked bar chart using the grouped data.  The x axis plots sector and the y axis plots Close. The color of each bar is assigned by sector. The animation_frame is year. The animation_group is stock.  Each stock in the stacked bar will show average sector, year, close price, company name, and stock.  The y range is 0-2500 and the hover_data is stock and company.  The x axis title is Sector and the y axis title is “Average Close Price”. The x axis_tickangle is -45.  The hover lables have a white font color and a font size of 16 with a black background color.  The figure update_layout also has a transition duration of 2000. Create the legend as a list the sectors showing the color scheme to the right of the chart.  The figure will need to take up extra width to show the legend. 

This prompt worked!


## Theme prompt:
### Prompt Produced by Plotly App Studio 
Professional financial theme with blue and green color scheme emphasizing trust and growth, clean typography with data-focused layouts, and subtle shadows for depth

### Theme Remix to get more colors
Use the colors below for sectors in the Animated Sector Performance chart.  Also use the different colors in the charts to make it easy to see different companies.
Blue: #4e79a7
Orange: #f28e2c
Green: #59a14f
Red: #e15759
Cyan: #76b7b2
Purple: #b07aa1
Brown: #9c755f
Pink: #ff9da7
Yellow: #bab0ab
Shades of black and white can be used for structural elements of the layout.
Use a clean typography and data-focused layouts, and shadows for depth.

Animated Sector Performance (stacked bar animated/interactive)
Create a graph that doesn’t use a filter.  After reading in the data, group by year, stock, sector and company and then get the mean for Close, Volume, Open, High and Low for the grouped data.   Create a stacked bar chart using the grouped data.  The x axis plots sector and the y axis plots Close. The color of each bar is assigned by sector. The animation_frame is year. The animation_group is stock.  Each stock in the stacked bar will show average sector, year, close price, company name, and stock.  The y range is 0-2500 and the hover_data is stock and company.  The x axis title is Sector and the y axis title is “Average Close Price”. The x axis_tickangle is -45.  The hover lables have a white font color and a font size of 16 with a black background color.  The figure update_layout also has a transition duration of 2000. Create the legend as a list the sectors showing the color scheme to the right of the chart.  The figure will need to take up extra width to show the legend.

## Title Updata

### Prompt Remix for Layout

Title: US Stock Market Data Analysis 2006 thru 2017
Description: This historical data gives us a look at the boom/bust nature of the “Great Recession” of 2007-2009 with a comprehensive analysis of stock market performance across multiple companies, sectors, and time periods from 2006-2017, featuring price movements, trading volumes, and sector comparisons.
Logo URL: "https://dash.plotly.com/assets/images/plotly_logo_dark.png"
Data Last Updated: 2025-09-27
User Name: Plotly Studio

Create a Dash app layout with the following elements and widths:
- Header Hero (100%)
- Global Filters (100%)
- Data Cards (100%)
- Animated Sector Performance (50%)
- Stock Price Trends (50%)
- Volume Vs Price (50%)
- Sector Comparison (50%)
- Daily Price Range (50%)
- Market Heatmap (50%)
- Data Table (100%)

