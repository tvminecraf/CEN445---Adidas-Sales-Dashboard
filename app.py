import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --- Page Configuration ---
st.set_page_config(
    page_title="CEN445 - Adidas Sales Dashboard",
    page_icon="👟",
    layout="wide"
)

# --- Data Loading and Preprocessing ---
@st.cache_data
def load_data(file_path):
    df = pd.read_csv(file_path)
    
    df['Invoice Date'] = pd.to_datetime(df['Invoice Date'])
    df['Year'] = df['Invoice Date'].dt.year
    df['Month_Num'] = df['Invoice Date'].dt.month
    df['Month_Name'] = df['Invoice Date'].dt.strftime('%B')

    df['State'] = df['State'].astype(str).str.strip().str.title()

    state_mapping = {
        'Alabama': 'AL', 'Alaska': 'AK', 'Arizona': 'AZ', 'Arkansas': 'AR', 
        'California': 'CA', 'Colorado': 'CO', 'Connecticut': 'CT', 'Delaware': 'DE', 
        'Florida': 'FL', 'Georgia': 'GA', 'Hawaii': 'HI', 'Idaho': 'ID', 
        'Illinois': 'IL', 'Indiana': 'IN', 'Iowa': 'IA', 'Kansas': 'KS', 
        'Kentucky': 'KY', 'Louisiana': 'LA', 'Maine': 'ME', 'Maryland': 'MD', 
        'Massachusetts': 'MA', 'Michigan': 'MI', 'Minnesota': 'MN', 'Mississippi': 'MS', 
        'Missouri': 'MO', 'Montana': 'MT', 'Nebraska': 'NE', 'Nevada': 'NV', 
        'New Hampshire': 'NH', 'New Jersey': 'NJ', 'New Mexico': 'NM', 'New York': 'NY', 
        'North Carolina': 'NC', 'North Dakota': 'ND', 'Ohio': 'OH', 'Oklahoma': 'OK', 
        'Oregon': 'OR', 'Pennsylvania': 'PA', 'Rhode Island': 'RI', 'South Carolina': 'SC', 
        'South Dakota': 'SD', 'Tennessee': 'TN', 'Texas': 'TX', 'Utah': 'UT', 
        'Vermont': 'VT', 'Virginia': 'VA', 'Washington': 'WA', 'West Virginia': 'WV', 
        'Wisconsin': 'WI', 'Wyoming': 'WY'
    }
    
    df['State_Code'] = df['State'].map(state_mapping)
    
    return df

file_name = "cleaned_data.csv"

try:
    df = load_data(file_name)
except FileNotFoundError:
    st.error(f"Error: The file '{file_name}' was not found.")
    st.stop()

if df.empty:
    st.stop()

# --- Main Filters (Sidebar) ---
st.sidebar.header("Main Filters")

with st.sidebar.expander("Region Selection", expanded=True):
    all_regions = df['Region'].unique()
    region = []
    select_all_regions = st.checkbox("All Regions", value=True, key="all_regions")
    
    if select_all_regions:
        region = all_regions.tolist()
    else:
        for r in all_regions:
            if st.checkbox(r, value=False, key=f"reg_{r}"):
                region.append(r)

with st.sidebar.expander("Retailer Selection", expanded=False):
    all_retailers = df['Retailer'].unique()
    retailer = []
    select_all_retailers = st.checkbox("All Retailers", value=True, key="all_retailers")
    
    if select_all_retailers:
        retailer = all_retailers.tolist()
    else:
        for ret in all_retailers:
            if st.checkbox(ret, value=False, key=f"ret_{ret}"):
                retailer.append(ret)

min_date = df['Invoice Date'].min()
max_date = df['Invoice Date'].max()

st.sidebar.subheader("Date Range")
date_selection = st.sidebar.date_input(
    "Select Range:",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

if len(date_selection) == 2:
    start_date, end_date = date_selection
else:
    start_date, end_date = min_date, max_date

# --- Filtering Process ---
df_filtered = df.query(
    "Region == @region & Retailer == @retailer & `Invoice Date` >= @start_date & `Invoice Date` <= @end_date"
)

if df_filtered.empty:
    st.warning("No data found matching your filters.")
    st.stop()

# --- Main Dashboard ---
st.title("👟 CEN445 - Adidas US Sales Analysis Dashboard")
st.markdown("---")

total_sales = df_filtered['Total Sales'].sum()
total_profit = df_filtered['Operating Profit'].sum()
avg_margin = df_filtered['Operating Margin'].mean()
total_units = df_filtered['Units Sold'].sum()

kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric("Total Sales", f"${total_sales:,.0f}")
kpi2.metric("Total Profit", f"${total_profit:,.0f}")
kpi3.metric("Total Units Sold", f"{total_units:,.0f}")
kpi4.metric("Avg. Operating Margin", f"{avg_margin:.1%}")

st.markdown("---")

# --- Tabs ---
tab1, tab2, tab3, tab4 = st.tabs([
    "📍 Geographic & Performance", 
    "📦 Product & Category", 
    "📈 Time & Flow", 
    "🔍 Relational Analysis"
])

# --- TAB 1: Geographic & Performance ---
with tab1:
    st.subheader("Sales Distribution by State")
    
    state_retailer_group = df_filtered.groupby(['State_Code', 'State', 'Retailer'])['Total Sales'].sum().reset_index()
    state_retailer_group['Retailer_Info'] = state_retailer_group.apply(
        lambda x: f"<b>{x['Retailer']}:</b> ${x['Total Sales']:,.0f}", axis=1
    )
    map_data = state_retailer_group.groupby(['State_Code', 'State']).agg({
        'Total Sales': 'sum',
        'Retailer_Info': lambda x: '<br>'.join(x)
    }).reset_index()

    fig_map = px.choropleth(
        map_data,
        locations='State_Code',
        locationmode="USA-states",
        color='Total Sales',
        scope="usa",
        hover_name='State',
        color_continuous_scale='Viridis',
        labels={'Total Sales': 'Sales ($)'},
        custom_data=['Retailer_Info'] 
    )
    
    fig_map.add_scattergeo(
        locations=map_data['State_Code'],
        locationmode="USA-states",
        text=map_data['State_Code'],
        mode='text',
        textfont=dict(color='black', size=10),
    )

    fig_map.update_traces(
        hovertemplate="<b>%{hovertext}</b><br><br>" +
                      "Total Sales: $%{z:,.0f}<br>" +
                      "-----------------------<br>" +
                      "%{customdata[0]}<extra></extra>"
    )
    fig_map.update_layout(height=600, margin={"r":0,"t":0,"l":0,"b":0})
    st.plotly_chart(fig_map, use_container_width=True)

    st.markdown("---")

    st.subheader("Total Sales by Retailer")
    df_bar = df_filtered.groupby('Retailer')['Total Sales'].sum().sort_values().reset_index()
    
    fig_bar = px.bar(
        df_bar, x='Total Sales', y='Retailer',
        orientation='h', text='Total Sales'
    )
    fig_bar.update_traces(texttemplate='%{text:,.2s}', textposition='outside', marker_color='#1f77b4')
    fig_bar.update_layout(height=400, margin={"r":0,"t":30,"l":0,"b":0}, xaxis_title="Total Sales ($)")
    st.plotly_chart(fig_bar, use_container_width=True)

# --- TAB 2: Product & Category ---
with tab2:
    st.header("Product Hierarchy and Positioning")
    
    if 'Margin_Group' not in df_filtered.columns:
        df_filtered['Margin_Group'] = pd.cut(
            df_filtered['Operating Margin'], 
            bins=[-1, 0.30, 0.45, 1.0], 
            labels=['Low Margin', 'Medium Margin', 'High Margin']
        )

    fig_icicle = px.icicle(
        df_filtered,
        path=[px.Constant("Total Market"), 'Region', 'State', 'Retailer', 'Margin_Group', 'Product'], 
        values='Total Sales',           
        color='Operating Margin',       
        color_continuous_scale='RdYlGn',
        maxdepth=3 
    )
    fig_icicle.update_traces(root_color="lightgrey", textinfo="label+percent entry")
    fig_icicle.update_layout(height=600, margin=dict(t=30, l=0, r=0, b=0))
    st.plotly_chart(fig_icicle, use_container_width=True)
    
    st.markdown("---")
    
    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("Strategic Positioning of Products")
        
        df_bubble = df_filtered.groupby('Product').agg({
            'Units Sold': 'sum',
            'Operating Margin': 'mean',
            'Total Sales': 'sum'
        }).reset_index()
        
        fig_bubble = px.scatter(
            df_bubble, 
            x='Units Sold', 
            y='Operating Margin',
            size='Total Sales', 
            color='Total Sales',
            hover_name='Product',
            text='Product',
            size_max=80, 
            color_continuous_scale='Viridis',
            labels={'Total Sales': 'Revenue ($)'}
        )
        
        fig_bubble.update_traces(
            textposition='middle center',
            textfont=dict(size=11, color='white')
        )
        
        fig_bubble.update_layout(height=450, margin=dict(t=30))
        st.plotly_chart(fig_bubble, use_container_width=True)

    with col_right:
        st.subheader("Product Price Distribution")
        fig_box = px.box(
            df_filtered, x='Product', y='Price per Unit', color='Product'
        )
        fig_box.update_layout(height=450, margin=dict(t=30), showlegend=False)
        st.plotly_chart(fig_box, use_container_width=True)

# --- TAB 3: Time & Flow ---
with tab3:
    st.header("Time Series and Flow Diagram")
    
    df_time = df_filtered.set_index('Invoice Date').resample('M').agg({
        'Total Sales': 'sum',
        'Operating Profit': 'sum'
    }).reset_index()
    
    fig_line = px.line(
        df_time, x='Invoice Date', y=['Total Sales', 'Operating Profit'],
        labels={'value': 'Amount ($)', 'variable': 'Metric'}
    )
    fig_line.update_xaxes(rangeslider_visible=True)
    st.plotly_chart(fig_line, use_container_width=True)

    st.markdown("---")

    st.subheader("Sales Flow: Region -> Retailer -> Method")
    
    flow_1 = df_filtered.groupby(['Region', 'Retailer'])['Total Sales'].sum().reset_index()
    flow_1.columns = ['Source', 'Target', 'Value']
    flow_2 = df_filtered.groupby(['Retailer', 'Sales Method'])['Total Sales'].sum().reset_index()
    flow_2.columns = ['Source', 'Target', 'Value']

    flow_1['Source'] = flow_1['Source'] + " (Region)"
    flow_1['Target'] = flow_1['Target'] + " (Retailer)"
    flow_2['Source'] = flow_2['Source'] + " (Retailer)"
    flow_2['Target'] = flow_2['Target'] + " (Method)"

    links = pd.concat([flow_1, flow_2], axis=0)
    unique_nodes = list(pd.concat([links['Source'], links['Target']]).unique())
    node_indices = {name: i for i, name in enumerate(unique_nodes)}
    
    links['Source_ID'] = links['Source'].map(node_indices)
    links['Target_ID'] = links['Target'].map(node_indices)

    fig_sankey = go.Figure(data=[go.Sankey(
        node=dict(
            pad=15, thickness=20, line=dict(color="black", width=0.5),
            label=unique_nodes, color="blue"
        ),
        link=dict(
            source=links['Source_ID'], target=links['Target_ID'], value=links['Value'],
            color='rgba(100, 100, 100, 0.2)'
        )
    )])
    fig_sankey.update_layout(height=600, font_size=12)
    st.plotly_chart(fig_sankey, use_container_width=True)

# --- TAB 4: Relational Analysis ---
with tab4:
    st.header("Detailed Relationship Analysis")

    st.subheader("Monthly Sales vs Profit Comparison")
    df_monthly = df_filtered.groupby(['Year', 'Month_Name', 'Month_Num']).agg({
        'Total Sales': 'sum', 'Operating Profit': 'sum'
    }).reset_index().sort_values(['Year', 'Month_Num'])
    
    df_monthly['Period'] = df_monthly['Year'].astype(str) + " - " + df_monthly['Month_Name']

    fig_combo = go.Figure()
    fig_combo.add_trace(go.Bar(
        x=df_monthly['Period'], y=df_monthly['Total Sales'],
        name='Total Sales', marker_color='rgb(55, 83, 109)'
    ))
    fig_combo.add_trace(go.Scatter(
        x=df_monthly['Period'], y=df_monthly['Operating Profit'],
        name='Total Profit', mode='lines+markers', yaxis='y2',
        line=dict(color='orange', width=3)
    ))
    
    fig_combo.update_layout(
        height=500, 
        hovermode="x unified",
        yaxis=dict(
            title="Sales ($)",
            showgrid=True,
            gridcolor='rgba(255, 255, 255, 0.1)',
        ),
        yaxis2=dict(
            title="Profit ($)", 
            overlaying="y", 
            side="right",
            showgrid=False,
            gridcolor='rgba(255, 165, 0, 0.2)'
        ),
        legend=dict(x=0, y=1.1, orientation='h'),
        plot_bgcolor='rgba(0,0,0,0)', 
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color="white")
    )
    st.plotly_chart(fig_combo, use_container_width=True)
    
    st.markdown("---")
    
    col7, col8 = st.columns(2)

    with col7:
        st.subheader("Regional Sales Method Distribution")
        df_stacked = df_filtered.groupby(['Region', 'Sales Method'])['Total Sales'].sum().reset_index()
        fig_stacked = px.bar(
            df_stacked, x='Region', y='Total Sales', color='Sales Method',
            barmode='stack', text_auto='.2s'
        )
        fig_stacked.update_layout(height=500, legend=dict(orientation="h", y=1.1))
        st.plotly_chart(fig_stacked, use_container_width=True)

    with col8:
        st.subheader("Correlation Matrix")
        numeric_cols = ['Price per Unit', 'Units Sold', 'Total Sales', 'Operating Profit', 'Operating Margin']
        corr_matrix = df_filtered[numeric_cols].corr()
        fig_heatmap = px.imshow(
            corr_matrix, text_auto='.2f', color_continuous_scale='RdBu_r', range_color=[-1, 1], aspect="auto"
        )
        fig_heatmap.update_layout(height=500)
        st.plotly_chart(fig_heatmap, use_container_width=True)

# --- Data Preview ---
st.markdown("---")
with st.expander("View Filtered Raw Data"):
    st.dataframe(df_filtered)