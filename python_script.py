#EJIBU INNOCENT - 22/U/ESP/0888/GV




import math
import numpy as np
import matplotlib.pyplot as plt
import openpyxl

#________________________________________________________________
#Fetching Excel Data

wb = openpyxl.load_workbook('C:/Users/hp/Desktop/Course_work/bd.xlsx')
sheet = wb.active
BD = []

for row in sheet.iter_rows(values_only=True):
    BD.append(list(row))
#________________________________________________________________


Bd_list = BD[2:]    #list
Bd_array = np.array(BD[2:])   #Array
#__________________________________________________________________________________________________

#General main data variables

School_name = Bd_array[:,0]
Class = BD[0][1::2]
Male = []
Female = []

        #first for loop
for mini_list in Bd_list:
#---------------------------------------
  #Genender data extraction
  Female.append(mini_list[2::2])
  Male.append(mini_list[1::2])
#---------------------------------------

#DERIVED VARIABLES
#----------------------------------------------------------------
#General derived
Class_total_Schoolwise = np.array(Male) + np.array(Female)
Sum_male = sum(sum(np.array(Male)))
Sum_female = sum(sum(np.array(Female)))
Enrolment_gap = np.array(Male) - np.array(Female)
Class_totals_population = np.sum(Class_total_Schoolwise, axis = 0)
Schools_totals_population = np.sum(Class_total_Schoolwise, axis = 1)
General_sum = sum(Schools_totals_population)



      #SECTION B FOCUS ON SCHOOL FUNDING SOURCE

School_name_list = School_name.tolist() #Converting School name array to list to extract school name based on key words

#School funding source main variables
UMEA = []
UMEA_index = []
UMEA_male = []
UMEA_female = []

COU = []
COU_index = []
COU_male = []
COU_female = []

RC = []
RC_index = []
RC_male = []
RC_female = []

DEMO = []
DEMO_index = []
DEMO_male = []
DEMO_female = []

Community = []
community_index = []
Community_male = []
Community_female = []

Public = []
Public_index = []
Public_male = []
Public_female = []

Orphanage = []
Orphanage_index = []
Orphanage_male = []
Orphanage_female = []

Private = []
Private_index = []
Private_male = []
Private_female = []

Government = [UMEA, COU, RC, DEMO, Community, Public]
Government_index = [UMEA_index, COU_index, RC_index, DEMO_index, community_index, Public_index]
Government_male = [UMEA_male, COU_male, RC_male, DEMO_male, Community_male, Public_male]
Government_female = [UMEA_female, COU_female, RC_female, DEMO_female, Community_female, Public_female]


for School in School_name_list:
    if 'UMEA' in School:
        UMEA.append(School)
        UMEA_index.append(School_name_list.index(School))
        UMEA_male.append(sum(Male[School_name_list.index(School)]))
        UMEA_female.append(sum(Female[School_name_list.index(School)]))

    elif 'C.O.U' in School:
        COU.append(School)
        COU_index.append(School_name_list.index(School))
        COU_male.append(sum(Male[School_name_list.index(School)]))
        COU_female.append(sum(Female[School_name_list.index(School)]))
    elif 'R.C' in School:
        RC.append(School)
        RC_index.append(School_name_list.index(School))
        RC_male.append(sum(Male[School_name_list.index(School)]))
        RC_female.append(sum(Female[School_name_list.index(School)]))
    elif 'DEMONSTRATION' in School:
        DEMO.append(School)
        DEMO_index.append(School_name_list.index(School))
        DEMO_male.append(sum(Male[School_name_list.index(School)]))
        DEMO_female.append(sum(Female[School_name_list.index(School)]))
    elif 'COMMUNITY' in School:
        Community.append(School)
        community_index.append(School_name_list.index(School))
        Community_male.append(sum(Male[School_name_list.index(School)]))
        Community_female.append(sum(Female[School_name_list.index(School)]))

    elif 'ORPHANAGE' in School:
        Orphanage.append(School)
        Orphanage_index.append(School_name_list.index(School))
        Orphanage_male.append(sum(Male[School_name_list.index(School)]))
        Orphanage_female.append(sum(Female[School_name_list.index(School)]))

    elif 'PUBLIC' in School:
        Public.append(School)
        Public_index.append(School_name_list.index(School))
        Public_male.append(sum(Male[School_name_list.index(School)]))
        Public_female.append(sum(Female[School_name_list.index(School)]))
    else:
        Private.append(School)
        Private_index.append(School_name_list.index(School))
        Private_male.append(sum(Male[School_name_list.index(School)]))
        Private_female.append(sum(Female[School_name_list.index(School)]))


#Derived variables
UMEA_sum = sum(np.array(UMEA_male) + np.array(UMEA_female))
COU_sum = sum(np.array(COU_male) + np.array(COU_female))
RC_sum = sum(np.array(RC_male) + np.array(RC_female))
DEMO_sum = sum(np.array(DEMO_male) + np.array(DEMO_female))
Community_sum = sum(np.array(Community_male) + np.array(Community_female))
Public_sum = sum(np.array(Public_male) + np.array(Public_female))
Private_sum = sum(np.array(Private_male) + np.array(Private_female))
Government_sum = sum([UMEA_sum, COU_sum, RC_sum, DEMO_sum, Community_sum, Public_sum])
Government_male_sum = sum((sum(np.array(UMEA_male)), sum(np.array(COU_male)) , sum(np.array(RC_male)) , sum(np.array(DEMO_male)) , sum(np.array(Community_male)), sum(np.array(Public_male))))
Government_female_sum = sum((sum(np.array(UMEA_female)), sum(np.array(COU_female)) , sum(np.array(RC_female)) , sum(np.array(DEMO_female)) , sum(np.array(Community_female)), sum(np.array(Public_female))))
Orphanage_sum = sum(np.array(Orphanage_male) + np.array(Orphanage_female))


Population_fundingwise = [Private_sum, Government_sum, Orphanage_sum ]
Population_fundingwise_male = [sum(np.array(Private_male)), Government_male_sum, sum(np.array(Orphanage_male))]
Population_fundingwise_female = [sum(np.array(Private_female)), Government_female_sum, sum(np.array(Orphanage_female))]
Label_1 = ["Private", "Government", "Orphanage"]
Population_Religious_male = [UMEA_male, COU_male, RC_male]
Population_Religious_female = [UMEA_female, COU_female, RC_female]
Population_Religious_sum = [UMEA_sum, COU_sum, RC_sum]
Label_2 = ["UMEA", "Church of Uganda", "Roman Catholic"]


#Extra data from UBOS
Values_2024 = [ 61, 38, 1]
Values_2014 = [55,45,0]
Values_pre_covid = [58,41,1]
Values_post_covid = [52, 47, 1]

Private_time_view = [Values_2014[0], Values_pre_covid[0], Values_post_covid[0], Values_2024[0]]
Label_3 = ["2014", "Pre Covid ","Post Covid" , "2023"]
Government_time_view = [Values_2014[1], Values_pre_covid[1], Values_post_covid[1], Values_2024[1]]
Orphanage_time_view = [Values_2014[2], Values_pre_covid[2], Values_post_covid[2], Values_2024[2]]

Private_time_view = [Values_2014[0], Values_pre_covid[0], Values_post_covid[0], Values_2024[0]]
Government_time_view = [Values_2014[1], Values_pre_covid[1], Values_post_covid[1], Values_2024[1]]
Orphanage_time_view = [Values_2014[2], Values_pre_covid[2], Values_post_covid[2], Values_2024[2]]
Label_4 = ["2014", "Pre Covid ","Post Covid" , "2023"]

total_population = 300000
under_15_percentage = 45
over_15_percentage = 100 - under_15_percentage

#Current Stat
economic_constraints = 35  
early_marriage = 28        
cultural_norms = 23        
lack_of_sanitary_facilities = 18  
distance_to_schools = 13   

#2014
economic_constraints_2014 = 25 
early_marriage_2014 = 32       
cultural_norms_2014 = 12       
lack_of_sanitary_facilities_2014 = 11 
distance_to_schools_2014 = 20   

#Pre_covid
economic_constraints_pre_covid = 32 
early_marriage_pre_covid = 27       
cultural_norms_pre_covid = 22       
lack_of_sanitary_facilities_pre_covid = 15 
distance_to_schools_pre_covid = 14   

# List of dropout percentages
drop_out_rate = [35, 31, 36, 34, 20, 12]

# Corresponding years at regular 3-year intervals
Year = [2014, 2017, 2020, 2023, 2026, 2029]




female_percentage = 51
male_percentage = 49

christian_percentage = 85
non_christian_percentage = 100 - christian_percentage

buikwe_schools = [130, 408, 110]

Pop1 = [int(under_15_percentage), int(over_15_percentage)]
lab1 = ["Under 15", "Over 15"]
Pop2 = [int(female_percentage), int(male_percentage)]
lab2 = ["Female", "Male"]
Pop3 = [int(christian_percentage), int(non_christian_percentage)]
lab3 = ["Christian", "Muslims"]
color1 = ['yellow', 'blue']
color2 = ['red', 'yellow']
color3 = ['yellow', 'green']
Pop4_Schools = [130,408,110]
lab4 = ['Nursary','Primary','Secondary']
color4 = ['red', 'yellow', 'green']
Pop5_studied_schools = [50, 385]
lab5 = ['In Study', 'Not in study']
color5 = ['white', 'green']
Pop6_pupils_involvement = [int(General_sum), int(80000-General_sum)]
lab6 = ['Involved', 'Not Involved']
color6 = ['green', 'black']
Pop7_economic_constraints = [int(economic_constraints), int(early_marriage), int(cultural_norms), int(lack_of_sanitary_facilities), int(distance_to_schools)]
lab7 = ['Economic', 'Early marriages', 'Cultural norms', 'Sanitary facility inadquacy', 'Distance to schools']
color7 = ['red', 'yellow', 'green', 'blue', 'black']
Pop8 = [int(economic_constraints_2014), int(early_marriage_2014), int(cultural_norms_2014), int(lack_of_sanitary_facilities_2014), int(distance_to_schools_2014)]
lab8 = ['Economic', 'Early marriages', 'Cultural norms', 'Sanitary facility inadquacy', 'Distance to schools']
color8 = ['red', 'yellow', 'green', 'blue', 'black']
Pop9 = [int(economic_constraints_pre_covid), int(early_marriage_pre_covid), int(cultural_norms_pre_covid), int(lack_of_sanitary_facilities_pre_covid), int(distance_to_schools_pre_covid)]
lab9 = ['Economic', 'Early marriages', 'Cultural norms', 'Sanitary facility inadquacy', 'Distance to schools']
color9 = ['red', 'yellow', 'green', 'blue', 'black']









#OUTPUT SECTION

option = int(input("Please enter the option of the statistic you are interested in viewing\n 1. School basses statistics \n 2. Source of funding \n 3. General data \n"))

if option == 1:




#        SECTION A
#FOCUS ON INDIVIDUAL SCHOOL DATA ANALYSIS

 for School_index in range(len(School_name)):


    print(f"School: {School_name[School_index]}")
    print(f"Male pupils: {sum(Male[School_index])}")
    print(f"Female pupils: {sum(Female[School_index])}")
    print(f"Total population: {sum((Class_total_Schoolwise[School_index]))}")
    print(f"Largest class  population: {max((Class_total_Schoolwise[School_index]))}")
    print(f"Class average population: {int(sum((Class_total_Schoolwise[School_index]))/7)}")
    print(f"Smallest class  population: {min((Class_total_Schoolwise[School_index]))}")
    print(f"Net enrolment gap in favor of male pupils: {sum(Enrolment_gap[School_index])}\n \n")



    fig, axes = plt.subplots(2, 3, figsize=(18, 10))

    #Classwise distribution of male students
    axes[0,0].bar(Class[0:], Male[School_index], color = 'red')
    axes[0,0].set_xlabel('Class')
    axes[0,0].set_ylabel('Males')
    axes[0,0].set_title(f"Distribution of Males pupils at {School_name[School_index]}")


    #Classwise distribution of female students
    axes[0,1].bar(Class, Female[School_index], color = 'green')
    axes[0,1].set_xlabel('Class')
    axes[0,1].set_ylabel('Females')
    axes[0,1].set_title(f"Distribution of females pupils at {School_name[School_index]}")


    #Classwise distribution of total students
    axes[0,2].bar(Class, Class_total_Schoolwise[School_index])
    axes[0,2].set_xlabel('Class')
    axes[0,2].set_ylabel('Total')
    axes[0,2].set_title(f"Distribution of pupils at {School_name[School_index]}")


    #Classwise distribution of students enrollment gap
    axes[1,0].bar(Class, Enrolment_gap[School_index], color = 'black')
    axes[1,0].set_xlabel('Class')
    axes[1,0].set_ylabel('Enrolment difference')
    axes[1,0].set_title(f"Enrolment gap with male positive in favour of males and negative for female {School_name[School_index]}")
    axes[1,0].grid(True)


    #Female and male students share of population
    axes[1,2].pie([(sum(np.array(Male[School_index]))),(sum(np.array(Female[School_index])))], labels= ['Male','Female'], autopct='%d%%')
    axes[1,2].set_title(f"Gender enrolment gap {School_name[School_index]}")

    fig.delaxes(axes[1, 1])
    plt.tight_layout()
    plt.show()





elif option == 2:

#Sample stat
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    axes[0,0].bar(Label_1,Population_fundingwise, color= 'green')
    axes[0,0].set_title("School type total Population Distribution")
    axes[0,0].set_ylabel('Population')
    
    axes[0,1].bar(Label_1,Population_fundingwise_female, color= 'orange')
    axes[0,1].set_title("School type Female Population Distribution")
    axes[0,1].set_ylabel('Population')

    axes[1,0].bar(Label_1,Population_fundingwise_male , color= 'red')
    axes[1,0].set_title("School type Male Population Distribution")
    axes[1,0].set_ylabel('Population')

    axes[1,1].bar(Label_2, Population_Religious_sum, color= 'purple')
    axes[1,1].set_title("Religious School type Population Distribution")
    axes[1,1].set_ylabel('Population')

#UBOS Stat
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    axes[0,0].bar(Label_1, Values_2024, color= 'green')
    axes[0,0].set_title("Distribution in 2024")
    axes[0,0].set_ylabel('Population')

    axes[0,1].bar(Label_1, Values_2014, color= 'orange')
    axes[0,1].set_title("Distribution in 2014")
    axes[0,1].set_ylabel('Population')

    axes[1,0].bar(Label_1, Values_pre_covid, color= 'red')
    axes[1,0].set_title("Distribution in Pre Covid")
    axes[1,0].set_ylabel('Population')

    axes[1,1].bar(Label_1, Values_post_covid, color= 'purple')
    axes[1,1].set_title("Distribution in Post Covid")
    axes[1,1].set_ylabel('Population')

    plt.tight_layout()
    plt.show()



    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    axes[0,0].bar(Label_4, Private_time_view, color= 'green')
    axes[0,0].set_title("Private School Population Distribution")
    axes[0,0].set_ylabel('Population')

    axes[0,1].bar(Label_4, Government_time_view, color= 'orange')
    axes[0,1].set_title("Government School Population Distribution")
    axes[0,1].set_ylabel('Population')

    axes[1,0].bar(Label_4, Orphanage_time_view, color= 'red')
    axes[1,0].set_title("Orphanage School Population Distribution")
    axes[1,0].set_ylabel('Population')

    fig.delaxes(axes[1, 1])
    plt.tight_layout()
    plt.show()


else:
    fig, axs = plt.subplots(2, 3, figsize=(15, 10))
    axs[0,0].pie(Pop1,labels = lab1, autopct='%d%%', colors = color1)
    axs[0,0].set_title("Age distribution")

    axs[0,1].pie(Pop2,labels = lab2, autopct='%d%%', colors = color2 )
    axs[0,1].set_title("Gender distribution")

    axs[1,1].pie(Pop3,labels = lab3, autopct='%d%%', colors = color3 )
    axs[1,1].set_title("Religion distribution")

    axs[1,0].pie(Pop4_Schools,labels = lab4, autopct='%d%%', colors = color4 )
    axs[1,0].set_title("School distribution")

    axs[0,2].pie(Pop5_studied_schools,labels = lab5, autopct='%d%%', colors = color5 )
    axs[0,2].set_title("School distribution")

    axs[1,2].pie(Pop6_pupils_involvement,labels = lab6, autopct='%d%%', colors = color6 )
    axs[1,2].set_title("Pupil distribution")

    plt.tight_layout()
    plt.show()


    fig, axs = plt.subplots(2, 2, figsize=(15, 10))
    axs[0,0].pie(Pop7_economic_constraints,labels = lab7, autopct='%d%%', colors = color7 )
    axs[0,0].set_title("Factors contributing to the girl low enrollments Currently")

    axs[0,1].pie(Pop8,labels = lab8, autopct='%d%%', colors = color8 )
    axs[0,1].set_title("Factors contributing to the girl low enrollments as per 2014 Census")

    axs[1,0].pie(Pop9,labels = lab9, autopct='%d%%', colors = color9 )
    axs[1,0].set_title("Factors contributing to the girl low enrollments as per Pre_Covid Stats")

    axs[1,1].plot(Year, drop_out_rate, marker='o')
    axs[1,1].set_xlabel('Year')
    axs[1,1].set_ylabel('Dropout Rate')
    axs[1,1].set_title('Dropout Rate Over Time')
    plt.tight_layout()
    plt.show()


    plt.bar([1], [female_percentage + male_percentage], color='Red', label='Total')
    plt.bar([2], [female_percentage + male_percentage], color='green', label='Male')
    plt.bar([2], [female_percentage], color='yellow', label='Female')
    plt.xlabel(' ')
    plt.ylabel('Percentage')
    plt.title("GENDER POPULATION DISTRIBUTION COMPARED TO \n GENERAL POPULATION OF CHILDREN UNDER 15")
    plt.legend()
    plt.xticks([])
    plt.show()


    plt.bar([1], [General_sum], color='Red', label='Total')
    plt.bar([2], [General_sum], color='green', label='Males')
    plt.bar([2], [Sum_female], color='yellow', label='Females')
    plt.xlabel('Gender')
    plt.ylabel('Population')
    plt.title("STUDIED SAMPLE GENDER POPULATION DISTRIBUTION COMPARED \n TO SAMPLE POPULATION")
    plt.legend()
    plt.xticks([])
    plt.show()




    plt.bar([1], [int(General_sum/50)], color='black', label='General Average')
    plt.bar([2], [int(Sum_male/50)], color='yellow', label='Males mean')
    plt.bar([3], [int(Sum_female/50)], color='red', label='Females mean')
    plt.xlabel('Gender')
    plt.ylabel('Population')
    plt.title("GENDER MEAN DISTRIBUTION COMPARED TO GENERAL POPULATION MEAN")
    plt.legend()
    plt.xticks([])
    plt.show()


#_____________________________________________________________________________________
