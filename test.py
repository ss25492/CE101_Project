import pandas
df = pandas.read_csv('Input\\heart_cleaned.csv')
g = df.groupby('age')

#min 29, max 77
def get_group(age):
    print(f'Age: {age}')
    try:
        return(g.get_group(age))
    
    except KeyError:
        return "No data for given age group."

print(get_group(int(input())))