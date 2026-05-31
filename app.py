from flask import Flask, render_template
import pandas as pd

from utils.analysis import (
    get_basic_metrics,
    category_sales_analysis,
    region_profit_analysis,
    monthly_sales_analysis,
    top_products_analysis,
    generate_charts
)

app = Flask(__name__)

DATASET_PATH = 'data/superstore.csv'


@app.route('/')
def index():

    # Read dataset
    df = pd.read_csv(DATASET_PATH, encoding='latin1')

    # Convert date
    df['Order Date'] = pd.to_datetime(df['Order Date'])

    # Metrics
    metrics = get_basic_metrics(df)

    # Analysis
    category_sales = category_sales_analysis(df)
    region_profit = region_profit_analysis(df)
    monthly_sales = monthly_sales_analysis(df)
    top_products = top_products_analysis(df)

    # Generate charts
    generate_charts(
        category_sales,
        region_profit,
        monthly_sales
    )

    return render_template(
        'dashboard.html',
        metrics=metrics,
        top_products=top_products.to_dict(),
        category_sales=category_sales.to_dict(),
        region_profit=region_profit.to_dict(),
        monthly_sales=monthly_sales.to_dict()
    )


if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)