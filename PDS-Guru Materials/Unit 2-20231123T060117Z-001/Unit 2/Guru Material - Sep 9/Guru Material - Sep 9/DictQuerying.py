#*************** DO NOT MODIFY SECTION START ***********************
#Crop database statistics in India 2021 stored as a dictionary
#group - foodgrain/oil/cashcrops/cereals
#frequency - reporting frequency
#lead_states - Top 3 producing states
#Seasons - seasons in which the crop is grown - Kharif/Rabi/Zaid
#Area - Million Hectares
#Production - Million Tonnes
#Yield - Kg./Hectare
master_grain = {'Rice':{'group':'foodgrain','frequency':['quarterly','annual'],'lead_states':['WB','UP','PN'],\
                        'seasons' : ['Kharif','Rabi'],'area':43.82,'production':112.44,'yield':2566},\
                'Jowar':{'group':'foodgrain','frequency':['quarterly'],'lead_states':['WB','UP','PN'],\
                        'seasons' : ['Kharif','Rabi'],'area':5.13,'production':4.37,'yield':852},\
                'Cotton':{'group':'cashcrops','frequency':['quarterly'],'lead_states':['MH','KN','AP'],\
                        'seasons' : ['Kharif'],'area':12.36,'production':31.90,'yield':439},\
                'Sunflower':{'group':'oil','frequency':['half-yearly'],'lead_states':['KN','OD','HR'],\
                        'seasons' : ['Kharif','Rabi','Zaid'],'area':0.33,'production':0.24,'yield':730},\
                'TurGram':{'group':'cereals','frequency':['quarterly','annual'],'lead_states':['UP','MP','GJ'],\
                        'seasons' : ['Kharif'],'area':4.56,'production':3.79,'yield':829}}
#*************** DO NOT MODIFY SECTION END ***********************
#Q1 - What are the crops having less than 5 million hectares production?
#Q2 - List the Rabi season crops having quarterly reporting frequency
#Q3* - List the frequency of states appearing (number of times each state occurs) in leading producers
#Q4* - What is the crop produced over large area in UP?
#Q5 - List the crops having yield less than 800kg/hectare 