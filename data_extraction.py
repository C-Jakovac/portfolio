# imported pandas as pd and uploaded 2016 data

import pandas as pd
data_2016 = pd.read_csv("/Users/clairejakovac/Desktop/DSA_Projects/Get_It_Done_Requests_Filtering/get_it_done_requests_closed_2016_datasd.csv")

# taking a look at the data
print(data_2016.head())
print(data_2016.info())

# Dropping unnecessary columns.
data_2016 = data_2016.drop(['service_request_parent_id', 'sap_notification_number', 'case_age_days', 'case_record_type',
                             'service_name_detail', 'date_closed', 'status', 'council_district', 'comm_plan_code',
                             'case_origin', 'specify_the_issue', 'referred', 'iamfloc', 'floc','public_url', 'park_name'], axis=1)


# Defining a set of search_words(sw) to filter the dataset by.
sw_1 = "homeless"
sw_2 = "unhoused"
sw_3 = "vagrant"
sw_4 = "itinerant"
sw_5 = "hobo"
sw_6 = "encampment"
sw_7 = "tent"
sw_8 = "squatter"
sw_9 = "camping"


# Checking the dataframe to see how many occurrences there are of each search term, if at all
print(data_2016['public_description'].str.contains(sw_1, case=False, na=False).sum())
print(data_2016['public_description'].str.contains(sw_2, case=False, na=False).sum())
print(data_2016['public_description'].str.contains(sw_3, case=False, na=False).sum())
print(data_2016['public_description'].str.contains(sw_4, case=False, na=False).sum())
print(data_2016['public_description'].str.contains(sw_5, case=False, na=False).sum())
print(data_2016['public_description'].str.contains(sw_6, case=False, na=False).sum())
print(data_2016['public_description'].str.contains(sw_7, case=False, na=False).sum())
print(data_2016['public_description'].str.contains(sw_8, case=False, na=False).sum())
print(data_2016['public_description'].str.contains(sw_9, case=False, na=False).sum())

search_pattern = 'homeless|unhoused|vagrant|itinerant|hobo|encampment|tent|squatter|camping'
neg_search_pattern = 'termite|bug|infestation|motor'

# Filtered for the search terms, not case-sensitive, and excluding nulls
filtered_data_2016 = data_2016[data_2016['public_description'].str.contains(search_pattern, case=False, na=False)]

# Exluded negative search terms (tent could refer to a house tented for termites, etc.)
filtered_data_2016 = filtered_data_2016[~filtered_data_2016['public_description'].str.contains(neg_search_pattern, case=False, na=False)]

print(filtered_data_2016)
# This represents 1 filtered year. I filtered the other years using the same methodology, and then aggregated them.
###########################################################################################################################
# Data for 2017
data_2017 = pd.read_csv("/Users/clairejakovac/Desktop/DSA_Projects/Get_It_Done_Requests_Filtering/get_it_done_requests_closed_2017_datasd.csv")

data_2017 = data_2017.drop(['service_request_parent_id', 'sap_notification_number', 'case_age_days', 'case_record_type',
                             'service_name_detail', 'date_closed', 'status', 'council_district', 'comm_plan_code',
                             'case_origin', 'specify_the_issue', 'referred', 'iamfloc', 'floc','public_url', 'park_name'], axis=1)

# Taking a look at the data, and verifying it maintains the same formatting
#print(data_2017.head())
#print(data_2017.info())

# Filtering the data
filtered_data_2017 = data_2017[data_2017['public_description'].str.contains(search_pattern, case=False, na=False)]
filtered_data_2017 = filtered_data_2017[~filtered_data_2017['public_description'].str.contains(neg_search_pattern, case=False, na=False)]
print(filtered_data_2017)

###################################################################################################################
# Data for 2018
data_2018 = pd.read_csv("/Users/clairejakovac/Desktop/DSA_Projects/Get_It_Done_Requests_Filtering/get_it_done_requests_closed_2018_datasd.csv")
data_2018 = data_2018.drop(['service_request_parent_id', 'sap_notification_number', 'case_age_days', 'case_record_type',
                             'service_name_detail', 'date_closed', 'status', 'council_district', 'comm_plan_code',
                             'case_origin', 'specify_the_issue', 'referred', 'iamfloc', 'floc','public_url', 'park_name'], axis=1)

# Taking a look at the data, and verifying it maintains the same formatting
#print(data_2018.head())
#print(data_2018.info())

# Filtering the data
filtered_data_2018 = data_2018[data_2018['public_description'].str.contains(search_pattern, case=False, na=False)]
filtered_data_2018 = filtered_data_2018[~filtered_data_2018['public_description'].str.contains(neg_search_pattern, case=False, na=False)]
print(filtered_data_2018)

#################################################################################################################
# Data for 2019
data_2019 = pd.read_csv("/Users/clairejakovac/Desktop/DSA_Projects/Get_It_Done_Requests_Filtering/get_it_done_requests_closed_2019_datasd.csv")
data_2019 = data_2019.drop(['service_request_parent_id', 'sap_notification_number', 'case_age_days', 'case_record_type',
                             'service_name_detail', 'date_closed', 'status', 'council_district', 'comm_plan_code',
                             'case_origin', 'specify_the_issue', 'referred', 'iamfloc', 'floc','public_url', 'park_name'], axis=1)

# Taking a look at the data, and verifying it maintains the same formatting
#print(data_2019.head())
#print(data_2019.info())

# filering the data
filtered_data_2019 = data_2019[data_2019['public_description'].str.contains(search_pattern, case=False, na=False)]
filtered_data_2019 = filtered_data_2019[~filtered_data_2019['public_description'].str.contains(neg_search_pattern, case=False, na=False)]
print(filtered_data_2019)

#################################################################################################################
# Data for 2020
data_2020 = pd.read_csv("/Users/clairejakovac/Desktop/DSA_Projects/Get_It_Done_Requests_Filtering/get_it_done_requests_closed_2020_datasd.csv")
data_2020 = data_2020.drop(['service_request_parent_id', 'sap_notification_number', 'case_age_days', 'case_record_type',
                             'service_name_detail', 'date_closed', 'status', 'council_district', 'comm_plan_code',
                             'case_origin', 'specify_the_issue', 'referred', 'iamfloc', 'floc','public_url', 'park_name'], axis=1)

# Taking a look at the data, and verifying it maintains the same formatting
#print(data_2020.head())
#print(data_2020.info())

# filering the data
filtered_data_2020 = data_2020[data_2020['public_description'].str.contains(search_pattern, case=False, na=False)]
filtered_data_2020 = filtered_data_2020[~filtered_data_2020['public_description'].str.contains(neg_search_pattern, case=False, na=False)]
print(filtered_data_2020)
filtered_data_2020['zipcode'] = filtered_data_2020['zipcode'].astype(float)
print(filtered_data_2020.info())

#################################################################################################################
# Data for 2021
data_2021 = pd.read_csv("/Users/clairejakovac/Desktop/DSA_Projects/Get_It_Done_Requests_Filtering/get_it_done_requests_closed_2021_datasd.csv")
data_2021 = data_2021.drop(['service_request_parent_id', 'sap_notification_number', 'case_age_days', 'case_record_type',
                             'service_name_detail', 'date_closed', 'status', 'council_district', 'comm_plan_code',
                             'case_origin', 'referred', 'iamfloc', 'floc', 'park_name'], axis=1)

# Taking a look at the data, and verifying it maintains the same formatting
#print(data_2021.head())
#print(data_2021.info())

# filering the data
filtered_data_2021 = data_2021[data_2021['public_description'].str.contains(search_pattern, case=False, na=False)]
filtered_data_2021 = filtered_data_2021[~filtered_data_2021['public_description'].str.contains(neg_search_pattern, case=False, na=False)]
print(filtered_data_2021)
filtered_data_2021['zipcode'] = filtered_data_2021['zipcode'].astype(float)
print(filtered_data_2021.info())
#################################################################################################################
# Data for 2022
data_2022 = pd.read_csv("/Users/clairejakovac/Desktop/DSA_Projects/Get_It_Done_Requests_Filtering/get_it_done_requests_closed_2022_datasd.csv")
data_2022 = data_2022.drop(['service_request_parent_id', 'sap_notification_number', 'case_age_days', 'case_record_type',
                             'service_name_detail', 'date_closed', 'status', 'council_district', 'comm_plan_code',
                             'case_origin', 'referred', 'iamfloc', 'floc', 'park_name'], axis=1)

# Taking a look at the data, and verifying it maintains the same formatting
#print(data_2022.head())
#print(data_2022.info())
#print(data_2022.info())
#print(data_2022

# filering the data
filtered_data_2022 = data_2022[data_2022['public_description'].str.contains(search_pattern, case=False, na=False)]
filtered_data_2022 = filtered_data_2022[~filtered_data_2022['public_description'].str.contains(neg_search_pattern, case=False, na=False)]
print(filtered_data_2022)

#################################################################################################################
# Data for 2023
data_2023 = pd.read_csv("/Users/clairejakovac/Desktop/DSA_Projects/Get_It_Done_Requests_Filtering/get_it_done_requests_closed_2023_datasd.csv")
data_2023 = data_2023.drop(['service_request_parent_id', 'sap_notification_number', 'case_age_days', 'case_record_type',
                             'service_name_detail', 'date_closed', 'status', 'council_district', 'comm_plan_code',
                             'case_origin', 'referred', 'iamfloc', 'floc', 'park_name'], axis=1)

# Taking a look at the data, and verifying it maintains the same formatting
#print(data_2023.head())
#print(data_2023.info())

# filering the data
filtered_data_2023 = data_2023[data_2023['public_description'].str.contains(search_pattern, case=False, na=False)]
filtered_data_2023 = filtered_data_2023[~filtered_data_2023['public_description'].str.contains(neg_search_pattern, case=False, na=False)]
print(filtered_data_2023)

#################################################################################################################
# Data for 2024
data_2024 = pd.read_csv("/Users/clairejakovac/Desktop/DSA_Projects/Get_It_Done_Requests_Filtering/get_it_done_requests_closed_2024_datasd.csv")
data_2024 = data_2024.drop(['service_request_parent_id', 'sap_notification_number', 'case_age_days', 'case_record_type',
                             'service_name_detail', 'date_closed', 'status', 'council_district', 'comm_plan_code',
                             'case_origin', 'referred', 'iamfloc', 'floc', 'park_name'], axis=1)

# Taking a look at the data, and verifying it maintains the same formatting
#print(data_2024.head())
#print(data_2024.info())

# filering the data
filtered_data_2024 = data_2024[data_2024['public_description'].str.contains(search_pattern, case=False, na=False)]
filtered_data_2024 = filtered_data_2024[~filtered_data_2024['public_description'].str.contains(neg_search_pattern, case=False, na=False)]
print(filtered_data_2024)

#################################################################################################################
# Data for 2025
data_2025 = pd.read_csv("/Users/clairejakovac/Desktop/DSA_Projects/Get_It_Done_Requests_Filtering/get_it_done_requests_closed_2025_datasd.csv")
data_2025 = data_2025.drop(['service_request_parent_id', 'sap_notification_number', 'case_age_days', 'case_record_type',
                             'service_name_detail', 'date_closed', 'status', 'council_district', 'comm_plan_code',
                             'case_origin', 'referred', 'iamfloc', 'floc', 'park_name'], axis=1)

# Taking a look at the data, and verifying it maintains the same formatting
#print(data_2025.head())
#print(data_2025.info())

# filering the data
filtered_data_2025 = data_2025[data_2025['public_description'].str.contains(search_pattern, case=False, na=False)]
filtered_data_2025 = filtered_data_2025[~filtered_data_2025['public_description'].str.contains(neg_search_pattern, case=False, na=False)]
print(filtered_data_2025)

#################################################################################################################
# Data for incomplete or "open" requests
open_requests_data = pd.read_csv("/Users/clairejakovac/Desktop/DSA_Projects/Get_It_Done_Requests_Filtering/get_it_done_requests_open_datasd.csv")
open_requests_data = open_requests_data.drop(['service_request_parent_id', 'sap_notification_number', 'case_age_days', 
                            'case_record_type', 'service_name_detail', 'date_closed', 'status', 'council_district',
                            'comm_plan_code', 'case_origin', 'referred', 'iamfloc', 'floc', 'park_name'], axis=1)

# Taking a look at the data, and verifying it maintains the same formatting
#print(open_requests_data.head())
#print(open_requests_data.info())


# filering the data
filtered_open_requests_data = open_requests_data[open_requests_data['public_description'].str.contains(search_pattern, case=False, na=False)]
filtered_open_requests_data = filtered_open_requests_data[~filtered_open_requests_data['public_description'].str.contains(neg_search_pattern, case=False, na=False)]
print(filtered_open_requests_data)

#################################################################################################################
# Aggregating all dataframes

print(filtered_data_2016.info())
print(filtered_data_2020.info())

common = ['service_request_id', 'date_requested', 'service_name', 'street_address', 'zipcode', 'lat', 'lng', 'comm_plan_name', 'public_description']
merged_data = pd.merge(filtered_data_2016, filtered_data_2017, on=common, how='outer')
merged_data = pd.merge(merged_data, filtered_data_2018, on=common, how='outer')
merged_data = pd.merge(merged_data, filtered_data_2019, on=common, how='outer')
merged_data = pd.merge(merged_data, filtered_data_2020, on=common, how='outer')
merged_data = pd.merge(merged_data, filtered_data_2021, on=common, how='outer')
merged_data = pd.merge(merged_data, filtered_data_2022, on=common, how='outer')
merged_data = pd.merge(merged_data, filtered_data_2023, on=common, how='outer')
merged_data = pd.merge(merged_data, filtered_data_2024, on=common, how='outer')
merged_data = pd.merge(merged_data, filtered_data_2025, on=common, how='outer')
merged_data = pd.merge(merged_data, filtered_open_requests_data, on=common, how='outer')

print(merged_data.info())

# Examining the nulls
null_values = merged_data.isnull()
null_values.to_csv('null_values_merged_data_03.csv')

merged_data.to_csv('merged_data_nulls_included_more_search_words.csv')

