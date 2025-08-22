#!/usr/bin/env python
# coding: utf-8

# In[46]:


import pandas as pd
import numpy as np
from scipy.stats import zscore
import logging
import mlflow


# In[9]:


# Read the cleaned data we created in script1 in part B
df = pd.read_csv('cleaned_data_initial.csv')


# In[13]:


# Selecting only rows in the data frame in which the origin airport is LAX (LAX is the chosen airport)
# Thus, we filter data to only departures from the chosen airport
LAX_df = df[df['ORG_AIRPORT'] == 'LAX']


# In[43]:


print(LAX_df)


# In[16]:


# First of two data cleaning steps
# We drop any rows that are duplicates of another
LAX_df = LAX_df.drop_duplicates()


# In[42]:


# Second of two data cleaning steps
# We drop any rows that contain any null or NaN values
LAX_df = LAX_df.dropna()


# In[44]:


# Export the data frame we created to a .csv file, creating cleaned_data.csv (as required in part C)
LAX_df.to_csv('cleaned_data.csv')


# In[47]:


# Configure logging to the file
logging.basicConfig(
    filename="clean_data.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

logging.info("import_data logging started successfully")
logging.info("import_data logging completed successfully")


# In[ ]:




