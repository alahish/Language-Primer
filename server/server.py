from flask import Flask, jsonify, request, abort
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Example data
students = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"},
    {"id": 3, "name": "Charlie"},
    {"id": 4, "name": "David"},
    {"id": 5, "name": "Eve"},
]

groups = [
    {"id": 1, "groupName": "Group 1", "members": [1, 2, 3]},
    {"id": 2, "groupName": "Group 2", "members": [4, 5]},
]

next_student_id = 6
next_group_id = 3

@app.route('/api/groups', methods=['GET'])
def get_groups():
    """
    Route to get all groups
    return: Array of group objects
    """
    return jsonify(groups)

@app.route('/api/students', methods=['GET'])
def get_students():
    """
    Route to get all students
    return: Array of student objects
    """
    return jsonify(students)

@app.route('/api/groups', methods=['POST'])
def create_group():
    """
    Route to add a new group
    param groupName: The name of the group (from request body)
    param members: Array of member names (from request body)
    return: The created group object
    """

    global next_student_id, next_group_id

    # Getting the request body (DO NOT MODIFY)
    group_data = request.json
    group_name = group_data.get("groupName")
    group_members = group_data.get("members")

    member_ids = []
    for member_name in group_members:
        existing = next((s for s in students if s["name"] == member_name), None)
        if existing:
            member_ids.append(existing["id"])
        else:
            new_student = {"id": next_student_id, "name": member_name}
            students.append(new_student)
            member_ids.append(new_student["id"])
            next_student_id += 1

    new_group = {
        "id": next_group_id,
        "groupName": group_name,
        "members": member_ids,
    }
    groups.append(new_group)
    next_group_id += 1

    return jsonify(new_group), 201

@app.route('/api/groups/<int:group_id>', methods=['DELETE'])
def delete_group(group_id):
    """
    Route to delete a group by ID
    param group_id: The ID of the group to delete
    return: Empty response with status code 204
    """
    global groups
    groups = [g for g in groups if g["id"] != group_id]
    return '', 204  # Return 204 (do not modify this line)

@app.route('/api/groups/<int:group_id>', methods=['GET'])
def get_group(group_id):
    """
    Route to get a group by ID (for fetching group members)
    param group_id: The ID of the group to retrieve
    return: The group object with member details
    """
    group = next((g for g in groups if g["id"] == group_id), None)
    if group is None:
        abort(404, "Group not found")

    member_details = [s for s in students if s["id"] in group["members"]]

    return jsonify({
        "id": group["id"],
        "groupName": group["groupName"],
        "members": member_details,
    })

@app.route('/api/groups/<int:group_id>/add', methods=['PUT'])
def add_student_to_group(group_id):
    """
    Route to add an existing student to a group
    param studentId: The ID of the student to add (from request body)
    return: The updated group object
    """
    data = request.json
    student_id = data.get("studentId")

    group = next((g for g in groups if g["id"] == group_id), None)
    if group is None:
        abort(404, "Group not found")

    student = next((s for s in students if s["id"] == student_id), None)
    if student is None:
        abort(404, "Student not found")

    if student_id in group["members"]:
        abort(400, "Student is already in this group")

    group["members"].append(student_id)

    return jsonify(group)

if __name__ == '__main__':
    app.run(port=3902, debug=True)
