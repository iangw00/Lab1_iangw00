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
                assignments.append({
                    'assignment': row['assignment'],
                    'group': row['group'],
                    'score': float(row['score']),
                    'weight': float(row['weight'])
                })
        
        # Check if file has data rows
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
    
    # Check score ranges
    for item in data:
        if item['score'] < 0 or item['score'] > 100:
            print(f"Error: Invalid score {item['score']} for '{item['assignment']}'. Must be between 0 and 100.")
            return

    # Validate weight distribution
    total_weight = sum(item['weight'] for item in data)
    summative_weight = sum(item['weight'] for item in data if item['group'].lower() == 'summative')
    formative_weight = sum(item['weight'] for item in data if item['group'].lower() == 'formative')

    if total_weight != 100 or summative_weight != 40 or formative_weight != 60:
        print(f"Error: Invalid weight distribution. Total: {total_weight}, Summative: {summative_weight}, Formative: {formative_weight}")
        return

    # Calculate final grade and GPA
    final_grade = sum((item['score'] * item['weight']) / 100 for item in data)
    gpa = (final_grade / 100) * 5.0

    print(f"Final Grade: {final_grade:.2f}%")
    print(f"GPA: {gpa:.2f}")

    # Pass/Fail evaluation
    summative_score = sum((item['score'] * item['weight']) for item in data if item['group'].lower() == 'summative') / summative_weight
    formative_score = sum((item['score'] * item['weight']) for item in data if item['group'].lower() == 'formative') / formative_weight

    passed = summative_score >= 50 and formative_score >= 50

    print(f"\nSummative Average: {summative_score:.2f}%")
    print(f"Formative Average: {formative_score:.2f}%")

    if passed:
        print("Status: PASSED")
    else:
        print("Status: FAILED")

        # Find eligible formative resubmissions
        failed_formatives = [item for item in data if item['group'].lower() == 'formative' and item['score'] < 50]

        if failed_formatives:
            max_weight = max(item['weight'] for item in failed_formatives)
            eligible_resubmissions = [item for item in failed_formatives if item['weight'] == max_weight]

            print("\nResubmission Recommendation:")
            for item in eligible_resubmissions:
                print(f"- Resubmit '{item['assignment']}' (Weight: {item['weight']}%, Score: {item['score']}%)")

if __name__ == "__main__":
    course_data = load_csv_data()
    evaluate_grades(course_data)
