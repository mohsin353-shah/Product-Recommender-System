
import streamlit as st
import pandas as pd

# Load the recommendations CSV
df = pd.read_csv('user_recommendations.csv')

st.title("🛍️ Product Recommendation System")

# Drop missing or invalid CustomerID rows
df = df.dropna(subset=['CustomerID'])
df['CustomerID'] = df['CustomerID'].astype(str)

# Dropdown to select customer
selected_user = st.selectbox("Select a Customer ID", df['CustomerID'].unique())

# Filter recommendations for the selected customer
user_data = df[df['CustomerID'] == selected_user]

# Display recommendations
st.subheader("Top Recommendations:")
if not user_data.empty:
    if all(col in user_data.columns for col in ['Recommendations_1', 'Recommendations_2', 'Recommendations_3']):
        st.write(user_data[['Recommendations_1', 'Recommendations_2', 'Recommendations_3']])
    elif 'Recommendations' in user_data.columns:
        recommended_products = user_data['Recommendations'].values[0]
        recommended_list = recommended_products.split(', ')
        for idx, product in enumerate(recommended_list, start=1):
            st.markdown(f"**{idx}.** {product}")
    else:
        st.warning("No proper recommendation columns found in the dataset.")
else:
    st.warning("No recommendations found for this Customer ID.")

# Sample data preview
st.subheader("📋 Sample Recommendations for Multiple Users")
st.dataframe(df.sample(min(5, len(df))))

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Python + Streamlit")
