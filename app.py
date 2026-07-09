from dash import Dash, dcc, html
import pandas as pd 
import plotly.express as px 


# Load stock csv data
stocks = pd.read_csv("/Users/jorge/Desktop/data-viz-chapter-1-main/stock-prices.csv")

# process data

#get the stocks with larest volume

num_stocks = 7 
largest_stocks = stocks.nlargest(num_stocks,"Volume")

#make volume column human readable 
largest_stocks["Volume"] = round(largest_stocks["Volume"]/1_000_000,1)

# instantiate dash server
app = Dash()


# Create Pie Chart Figure
pie_figure = px.pie(
	data_frame = largest_stocks,
	values = 'Volume',
	names = 'Company',
	title = 'Top 7 Stocks by Volume'
	)


# Create a bar plot 
bar_figure = px.bar(
	data_frame=stocks, 
	x='Company', 
	y='Volume', 
	title='Top 5 Stocks by Volume Horizontal Bar'
)

# Create a horiontal plot 
horizontal_bar_figure = px.bar(
	data_frame=stocks, 
	x='Volume', 
	y='Company', 
	orientation='h',
	title='Visualizing Stock Prices as a Bar Chart'
)

# adding a header to the website

app.layout = html.Div([
	html.H1('Visualizing Stock Prices'),
	html.P('By Jorge Abreu'), 
	dcc.Graph(figure=pie_figure),
	dcc.Graph(figure=bar_figure),
	dcc.Graph(figure=horizontal_bar_figure)
])

# run the server
app.run(debug=True, host='0.0.0.0', port=1000)

