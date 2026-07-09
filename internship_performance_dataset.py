import pandas as pd

def generate_performance_report(file_path):
    # 1. Load data
    # date_format ko 'm/d/yyyy' set kiya hai kyunke aapki file mein dates isi format mein hain
    df = pd.read_csv(file_path)
    
    # 2. Date columns ko convert karna (format zaroori hai)
    df['StartDate'] = pd.to_datetime(df['StartDate'], format='%m/%d/%Y')
    df['EndDate'] = pd.to_datetime(df['EndDate'], format='%m/%d/%Y')
    
    # 3. Completion Time (Days mein)
    df['CompletionTime'] = (df['EndDate'] - df['StartDate']).dt.days
    
    # 4. Group by Intern and calculate metrics
    # QualityScore ka average aur Task ka count nikal rahe hain
    report = df.groupby('InternName').agg({
        'QualityScore': 'mean',
        'CompletionTime': 'mean',
        'TaskID': 'count'
    }).rename(columns={
        'QualityScore': 'AvgQualityScore',
        'CompletionTime': 'AvgCompletionDays',
        'TaskID': 'TotalTasksCompleted'
    })
    
    # 5. Rounding values for better readability
    report = report.round(2)
    
    # 6. Save to Excel
    output_file = "monthly_intern_report.xlsx"
    report.to_excel(output_file)
    print(f"Success! Report generated: {output_file}")
    print(report)

if __name__ == "__main__":
    # Yahan apni file ka path check kar lein
    generate_performance_report('intern_performance_data.csv')