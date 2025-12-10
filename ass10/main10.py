import pandas as pd
import requests

input_file = 'Employee_ID.xlsx'  
df = pd.read_excel(input_file)
employee_ids = df['ID'].tolist()

base_url = "http://127.0.0.1:8000/users/"
responses = []

for emp_id in employee_ids:
    try:
        url = f"{base_url}{emp_id}"  
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            data['ID'] = emp_id  
            responses.append(data)
        else:
            responses.append({"employee_id": emp_id, "error": f"Status code {response.status_code}"})
    except Exception as e:
        responses.append({"employee_id": emp_id, "error": str(e)})

output_df = pd.DataFrame(responses)
output_file = 'employee_api_responses.xlsx'
output_df.to_excel(output_file, index=False)

print(f"API responses saved to {output_file}")
