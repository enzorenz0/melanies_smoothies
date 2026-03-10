# Import python packages
import streamlit as st
from snowflake.snowpark.context import get_active_session
from snowflake.snowpark.functions import col

# Write directly to the app
st.title(f"Pending Smoothie Order Form")

name_on_order = st.text_input('name:')
st.write('name: ', name_on_order)

session = get_active_session()
my_dataframe = session.table("smoothies.public.fruit_options").select(col('FRUIT_NAME'))
# st.dataframe(data=my_dataframe, use_container_width=True)

ingredients_list = st.multiselect(
    'Choose: ',
    my_dataframe,
    max_selections=5
)
if ingredients_list:

    ingredients_string = ''

    for fruit_chosen in ingredients_list:
        ingredients_string += fruit_chosen + ' '

    my_insert_stmt = f""" insert into smoothies.public.orders(ingredients,name_on_order)
                        values ('{ingredients_string}','{name_on_order}')"""

    
    if st.button('Mandar pedido'):
        session.sql(my_insert_stmt).collect()
        st.success(f'Your Smoothie is ordered!, {name_on_order}', icon="✅")
