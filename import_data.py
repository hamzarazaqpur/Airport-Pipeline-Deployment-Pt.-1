#!/usr/bin/env python
# coding: utf-8

# In[57]:


import pandas as pd
import numpy as np
import logging
import mlflow


# In[46]:


df = pd.read_csv('T_ONTIME_REPORTING.csv')


# In[16]:


print(df)


# In[8]:


# We want: 
# YEAR MONTH DAY DAY_OF_WEEK ORG_AIRPORT DEST_AIRPORT SCHEDULED_DEPARTURE DEPARTURE_TIME DEPARTURE_DELAY SCHEDULED_ARRIVAL ARRIVAL_TIME ARRIVAL_DELAY
# INT INT    INT INT         STR         STR          INT                 INT            INT             INT               INT          INT
# Resulting df is called cleaned_data.csv


# In[47]:


# Rename columns to match what model script asks for
df = df.rename(columns={'DAY_OF_MONTH': 'DAY', 'ORIGIN': 'ORG_AIRPORT', 'DEST': 'DEST_AIRPORT', 'CRS_DEP_TIME': 'SCHEDULED_DEPARTURE', 'DEP_TIME':'DEPARTURE_TIME',
                       'DEP_DELAY': 'DEPARTURE_DELAY', 'CRS_ARR_TIME': 'SCHEDULED_ARRIVAL', 'ARR_TIME': 'ARRIVAL_TIME', 'ARR_DELAY': 'ARRIVAL_DELAY'})


# In[48]:


cleaned_data = df[['YEAR', 'MONTH', 'DAY', 'DAY_OF_WEEK', 'ORG_AIRPORT', 'DEST_AIRPORT', 'SCHEDULED_DEPARTURE', 'DEPARTURE_TIME',
                  'DEPARTURE_DELAY', 'SCHEDULED_ARRIVAL', 'ARRIVAL_TIME', 'ARRIVAL_DELAY']]


# In[51]:


# Drop null and NaN values in order to properly typecast columns
cleaned_data = cleaned_data.dropna()


# In[52]:


# Typecast columns to match what model script asks for
cleaned_data['YEAR'] = cleaned_data['YEAR'].astype(int)
cleaned_data['MONTH'] = cleaned_data['MONTH'].astype(int)
cleaned_data['DAY'] = cleaned_data['DAY'].astype(int)
cleaned_data['DAY_OF_WEEK'] = cleaned_data['DAY_OF_WEEK'].astype(int)
cleaned_data['ORG_AIRPORT'] = cleaned_data['ORG_AIRPORT'].astype(str)
cleaned_data['DEST_AIRPORT'] = cleaned_data['DEST_AIRPORT'].astype(str)
cleaned_data['SCHEDULED_DEPARTURE'] = cleaned_data['SCHEDULED_DEPARTURE'].astype(int)
cleaned_data['DEPARTURE_TIME'] = cleaned_data['DEPARTURE_TIME'].astype(int)
cleaned_data['DEPARTURE_DELAY'] = cleaned_data['DEPARTURE_DELAY'].astype(int)
cleaned_data['SCHEDULED_ARRIVAL'] = cleaned_data['SCHEDULED_ARRIVAL'].astype(int)
cleaned_data['ARRIVAL_TIME'] = cleaned_data['ARRIVAL_TIME'].astype(int)
cleaned_data['ARRIVAL_DELAY'] = cleaned_data['ARRIVAL_DELAY'].astype(int)


# In[53]:


print(cleaned_data)


# In[56]:


# Export the data frame we created to a .csv file, creating cleaned_data_initial.csv (as required in part B)
cleaned_data.to_csv('cleaned_data_initial.csv')


# In[59]:


# Configure logging to the file
logging.basicConfig(
    filename="import_data.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

logging.info("import_data logging started successfully")
logging.info("import_data logging completed successfully")


# In[ ]:




