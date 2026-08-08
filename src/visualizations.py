import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

def plot_missing_before_after(before_df, after_df):
    before_missing = before_df['MissingCount']
    after_missing = after_df['MissingCount']
    cols = before_df['Column']
    
    fig = go.Figure(data=[
        go.Bar(name='Before Cleaning', x=cols, y=before_missing, marker_color='#EF553B'),
        go.Bar(name='After Cleaning', x=cols, y=after_missing, marker_color='#00CC96')
    ])
    fig.update_layout(barmode='group', title='Missing Values: Before vs After Cleaning',
                      xaxis_title='Column', yaxis_title='Number of Missing Values')
    return fig

def plot_sales_trend(df):
    if "OrderDate" in df.columns and "Sales" in df.columns:
        trend = df.groupby(df["OrderDate"].dt.to_period("M"))["Sales"].sum().reset_index()
        trend["OrderDate"] = trend["OrderDate"].dt.to_timestamp()
        
        fig = px.line(trend, x="OrderDate", y="Sales", title="Monthly Sales Trend", 
                      markers=True, line_shape="spline", color_discrete_sequence=['#636EFA'])
        fig.update_layout(xaxis_title='Month', yaxis_title='Total Sales ($)')
        return fig
    return go.Figure()

def plot_sales_by_category(df):
    if "ProductCategory" in df.columns and "Sales" in df.columns:
        cat_sales = df.groupby("ProductCategory")["Sales"].sum().reset_index()
        fig = px.pie(cat_sales, values='Sales', names='ProductCategory', title='Sales by Product Category', hole=0.4)
        return fig
    return go.Figure()

def plot_sales_by_region(df):
    if "Region" in df.columns and "Sales" in df.columns:
        reg_sales = df.groupby("Region")["Sales"].sum().reset_index().sort_values(by="Sales", ascending=False)
        fig = px.bar(reg_sales, x="Region", y="Sales", title="Total Sales by Region", text_auto='.2s', color="Sales", color_continuous_scale='Blues')
        return fig
    return go.Figure()

def plot_sales_by_customer_type(df):
    if "CustomerType" in df.columns and "Sales" in df.columns:
        cust_sales = df.groupby("CustomerType")["Sales"].sum().reset_index()
        fig = px.bar(cust_sales, x="CustomerType", y="Sales", title="Sales by Customer Type", color="CustomerType")
        return fig
    return go.Figure()

def plot_discount_vs_sales(df):
    if "Discount" in df.columns and "Sales" in df.columns:
        fig = px.scatter(df, x="Discount", y="Sales", color="ProductCategory", title="Discount vs Sales Correlation", opacity=0.7)
        return fig
    return go.Figure()
