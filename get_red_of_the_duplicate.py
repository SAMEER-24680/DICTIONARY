student_data = {
    "id1": {"name": "Sara", "grade": "v", "Subject": "english, computer, math"},
    "id2": {"name": "David", "grade": "v", "Subject": "english, computer, math"},
    "id3": {"name": "Sara", "grade": "v", "Subject": "english, computer, math"},
    "id4": {"name": "Sameer", "grade": "ix", "Subject": "english, computer, math"}
}
result = {}
seen_keys = []
for student_id, details in student_data.items():    
    unique_keys = (details["name"], details["grade"], ["subject"])
    if unique_keys not in seen_keys :
        seen_keys.append(unique_keys)
        result[student_id] = details
for k, v in result.items():
    print(k, " : ", v)