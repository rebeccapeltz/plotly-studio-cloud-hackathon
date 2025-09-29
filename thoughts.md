# Thoughts

Suppose you're examining the current US economy and hearing about inflation, tariffs, and slow job growth. In that case, you might be wondering if there have been previous economies that faltered and recovered; there's nothing like analyzing historic data to set your mind at ease.
 
I started experimenting with a dataset I found on Kaggle that contained US Stock data from 2006 through 2017. This covered the years of the US "Great Recession". This recession spread across the world. This was a period where many people lost their houses and jobs. 401(k) plans tanked in the stock market. 

The Kaggle data included stock ticker symbols, but not sectors. I created a small table containing ticker symbols, company names, and sectors. I then merged these two datasets to run analysis per company and sector. 

I created a plotly animated chart that shows the "Boom/Bust cycle" around the recession in a Jupyter notebook. Not only did we recover, but the Technology sector took off as the animation demonstrates. 

When I started working with Plotly App Studio, I wanted to replicate my sector animation chart. I created a prompt for the chart, and the first take wasn't exactly what I wanted. In my second prompt, I used the Plotly App Studio Remix feature. I made my prompt very explicit by describing what each step of code in my Jupyter notebook version did to build the chart. It worked! 

The App Studio creates a dashboard from a single data file. I made a single file by merging the Kaggle dataset with my own dataset with a few lines of Python code. Plotly App Studio built a whole set of charts into a dashboard. These charts enable users to delve deeper and gain a better understanding of what happened in the market during that period. 

I made one other tweak to the Plotly prompts. The original Theme prompt was this:

```
Professional financial theme with blue and green color scheme emphasizing trust and growth, clean typography with data-focused layouts, and subtle shadows for depth
```
This produced charts with shades of green that made it difficult to see - something of an accessibility issue.  My revised prompt asked for multiple colors for the sectors and stocks. I provided specific hex values to make charts more readable.

I also use the different colors in the charts to make it easy to see different companies.  My new prompt include colors: Blue, Orange, Green, Red, Cyan, Purple, Brown, Pink, and Yellow. 

```
Use the colors below for sectors in the Animated Sector Performance chart.  
Also use the different colors in the charts to make it easy to see different companies.
Blue, Orange, Green, Red, Cyan, Purple, Brown, Pink, and Yellow 
Shades of black and white can be used for structural elements of the layout. Use a clean typography and data-focused layouts, and shadows for depth.
```

The Plotly App Studio client is really nice to work with. You can modify the code directly or remix your prompt to change the code. You can view the results before deploying to the cloud. The studio client integrates very easily with the cloud, and log files are readily available.
