import csv
import sys
import os

def load_csv_data():
    """
    Prompts the user for a filename, checks if it exists, 
    and extracts all fields into a list of dictionaries.
    """
    filename = input("Enter the name of the CSV file to process (e.g., grades.csv): ")
    
    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' was not found.")
        sys.exit(1)
        
    assignments = []
    
    try:
        with open(filename, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Convert numeric fields to floats for calculations
                assignments.append({
                    'assignment': row['assignment'],
                    'group': row['group'],
                    'score': float(row['score']),
                    'weight': float(row['weight'])
                })
        
        # --- FIX: Handle Empty CSV ---
        if not assignments:
            print(f"Error: The file '{filename}' is empty or contains no data rows.")
            sys.exit(1)
            
        return assignments
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        sys.exit(1)

def evaluate_grades(data):
    """
    Evaluates grades, checks weights, GPA, pass/fail status, and resubmission options.
    """
    print("\n--- Processing Grades ---")
    
    # a) Check if all scores are percentage based (0-100)
    for item in data:
        if item['score'] < 0 or item['score'] > 100:
            print(f"Error: Invalid score {item['score']} for '{item['assignment']}'. Must be between 0 and 100.")
            return

    # b) Validate total weights (Total=100, Summative=40, Formative=60)
    total_weight = sum(item['weight'] for item in data)
    summative_weight = sum(item['weight'] for item in data if item['group'].lower() == 'summative')
    formative_weight = sum(item['weight'] for item in data if item['group'].lower() == 'formative')

    if total_weight != 100 or summative_weight != 40 or formative_weight != 60:
        print(f"Error: Invalid weight distribution. Total: {total_weight}, Summative: {summative_weight}, Formative: {formative_weight}")
        return

    # c) Calculate Final Grade and GPA using standard GPA formula: (Total / 100) * 5.0
    final_grade = sum((item['score'] * item['weight']) / 100 for item in data)
    gpa = (final_grade / 100) * 5.0

    print(f"Final Grade: {final_grade:.2f}%")
    print(f"GPA: {gpa:.2f}")

    # d) Determine Pass/Fail status (>= 50% in BOTH categories)
    summative_score = sum((item['score'] * item['weight']) for item in data if item['group'].lower() == 'summative') / summative_weight
    formative_score = sum((item['score'] * item['weight']) for item in data if item['group'].lower() == 'formative') / formative_weight

    passed = summative_score >= 50 and formative_score >= 50

    print(f"\nSummative Average: {summative_score:.2f}%")
    print(f"Formative Average: {formative_score:.2f}%")

    if passed:
        print("Status: PASSED")
    else:
        print("Status: FAILED")

        # e) Check for failed formative assignments (< 50%) with highest weight
        failed_formatives = [item for item in data if item['group'].lower() == 'formative' and item['score'] < 50]

        if failed_formatives:
            # --- FIX: Handle Ties for Highest Weight ---
            max_weight = max(item['weight'] for item in failed_formatives)
            eligible_resubmissions = [item for item in failed_formatives if item['weight'] == max_weight]

            print("\nResubmission Recommendation:")
            for item in eligible_resubmissions:
                print(f"- Resubmit '{item['assignment']}' (Weight: {item['weight']}%, Score: {item['score']}%)")

if __name__ == "__main__":
    # 1. Load the data
    course_data = load_csv_data()
    
    # 2. Process the features
    evaluate_grades(course_data)