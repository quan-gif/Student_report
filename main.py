import pandas as pd
df = pd.read_csv('students.csv')
score_column = ['Reading','Writing','Listening','Speaking']
score_df = df[score_column]
print(f"The average across the class is: {(score_df.mean()).mean()}")
def pass_or_fail(df):
    df['student_average'] = score_df.mean(axis = 1)
    df['Result'] = ""
    for index, row in df.iterrows():
        if row['student_average'] > 50:
            df.loc[index,'Result'] = 'PASS'
        else:
           df.loc[index,'Result'] = 'FAIL'
    return df

report = pass_or_fail(df)
report.to_excel('class_report.xlsx', index = False)


