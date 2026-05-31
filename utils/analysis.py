import matplotlib

matplotlib.use('Agg')
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# =========================
# BASIC METRICS
# =========================

def get_basic_metrics(df):

    total_sales = round(df['Sales'].sum(), 2)

    total_profit = round(df['Profit'].sum(), 2)

    average_sales = round(df['Sales'].mean(), 2)

    total_orders = len(df)

    return {
        'total_sales': total_sales,
        'total_profit': total_profit,
        'average_sales': average_sales,
        'total_orders': total_orders
    }


# =========================
# CATEGORY SALES
# =========================

def category_sales_analysis(df):

    category_sales = df.groupby(
        'Category'
    )['Sales'].sum()

    return category_sales


# =========================
# REGION PROFIT
# =========================

def region_profit_analysis(df):

    region_profit = df.groupby(
        'Region'
    )['Profit'].sum()

    return region_profit


# =========================
# MONTHLY SALES
# =========================

def monthly_sales_analysis(df):

    df['Month'] = df['Order Date'].dt.month

    monthly_sales = df.groupby(
        'Month'
    )['Sales'].sum()

    return monthly_sales


# =========================
# TOP PRODUCTS
# =========================

def top_products_analysis(df):

    top_products = df.groupby(
        'Product Name'
    )['Sales'].sum()

    top_products = top_products.sort_values(
        ascending=False
    ).head(10)

    return top_products


# =========================
# NUMPY EXAMPLES
# =========================

def numpy_statistics(df):

    sales_array = np.array(df['Sales'])

    return {
        'mean_sales': np.mean(sales_array),
        'max_sales': np.max(sales_array),
        'min_sales': np.min(sales_array),
        'std_sales': np.std(sales_array)
    }


# =========================
# CHART GENERATION
# =========================

def generate_charts(
    category_sales,
    region_profit,
    monthly_sales
):

    # Category Sales Chart
    plt.figure(figsize=(8, 5))

    sns.barplot(
        x=category_sales.index,
        y=category_sales.values
    )

    plt.title('Sales By Category')

    plt.savefig(
        'static/charts/category_sales.png'
    )

    plt.close()

    # Region Profit Chart
    plt.figure(figsize=(7, 7))

    plt.pie(
        region_profit.values,
        labels=region_profit.index,
        autopct='%1.1f%%'
    )

    plt.title('Region Wise Profit')

    plt.savefig(
        'static/charts/region_profit.png'
    )

    plt.close()

    # Monthly Sales Trend
    plt.figure(figsize=(10, 5))

    plt.plot(
        monthly_sales.index,
        monthly_sales.values
    )

    plt.title('Monthly Sales Trend')

    plt.xlabel('Month')
    plt.ylabel('Sales')

    plt.savefig(
        'static/charts/monthly_sales.png'
    )

    plt.close()